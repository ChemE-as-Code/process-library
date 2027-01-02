---
stage: design-brief/v1
issue: 1126
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: industrial-gases
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: absent
  target: absent
acceptance:
  brief:
    document: 1126-helium-recovery.md
    issue: 1126
    author: codex
  sha256: 4c3b857022e35c70ccde860abf9c2494c9cbc896f15787542c12ebc8d741bbe7
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and operations sets 1,000 kg contained helium at storage inlet. The Darwin nameplate
          of 860 L/h is evidence of scale; no design capacity is set.
      feeds:
        state: present
        evidence: Feed alternatives selects the nitrogen-rich off-gas of Darwin LNG at about 3 mol% He.
          Screening balance assumes 96% N2 and 1% CH4 and needs 9,252 kmol per functional unit.
      product_grade_state:
        state: present
        evidence: Product and operations gives saturated liquid helium at 99.999 mol%, with 1 atm absolute
          proposed as reference state; the actual transfer pressure is OPEN.
      route:
        state: present
        evidence: 'Product and operations follows the Darwin sequence: cold nitrogen condensation to 25%
          He, catalytic hydrogen oxidation and drying, a second cold stage to 99%, adsorption and modified
          Brayton liquefaction.'
      boundary:
        state: present
        evidence: Product and operations includes pipeline, metering, compression and the nitrogen cold
          box. Extraction, LNG production, downstream storage losses, filling and distribution are outside.
      assumptions:
        state: present
        evidence: 'Marked: feed N2 and CH4, 90% helium recovery, cryogenic adsorption, routing of rejects
          to site fuel, and 298 K for the minimum work.'
      comparison:
        state: absent
        evidence: Read the whole file. Odolanów appears only as an alternative feed with an OPEN percentage
          basis and a yearly output; no reference value is set beside the recovery, balance or work of
          this case.
      target:
        state: absent
        evidence: 'Evidence needed lists plant records to gather and balances to validate in two tiers,
          without choosing one as the next output. Close call: the second tier mentions closing recycle,
          exchanger and expander balances.'
    consistency:
      confirmed: true
      evidence: 'The items present agree. Recomputed: 249.813 kmol product helium, 9,252.32 kmol feed,
        all three table rows, reject helium fraction 0.00308325 and 728.44 kWh minimum work. The nameplate
        of 860 L/h is about 2.6 t/d at a liquid density near 0.125 kg/L, in line with the 2.5 t/d the
        plant report also gives. lng-terminal-1 D-004 removes helium in the trains and natural-gas-processing-1
        reports no helium, as stated.'
    sources:
      confirmed: true
      evidence: 'Every source with a claim was read. Confirmed: the Darwin plant report gives about 3
        mol% He, 860 L/h at 99.999%, 25% and 99% enrichment at liquid nitrogen temperature, catalytic
        oxidation with air, drying, adsorption, a modified Brayton cycle, commissioning and the first
        shipment. ORLEN gives 0.3 to 0.4% He in the original gas and recovery with nitrogen removal at
        Odolanów. The Wrocław slides give 446 t/year on PDF p. 67. Nippon Helium gives 4.25 K and 4.003
        kg/kmol. Brown EHS covers cryogenic contact, brittle piping, high pressure and asphyxiation. The
        two library designs match. No mismatch found.'
    open: []
    deferred:
    - Overall recovery and electricity of a running plant; the 90% recovery is ASSUMED.
    - 'Methane in the feed needs an assay: the plant report mentions a methane limit for safety at the
      first nitrogen stage, and the 1% here is ASSUMED.'
    - Helium solubility, freeze-out, adsorber cycle and the allocation with the LNG host.
---
# Helium recovery and purification · discovery brief for #1126

[Issue #1126](https://github.com/ChemE-as-Code/process-library/issues/1126) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3 ·
unreviewed · calculation maturity not assessed · no process ID reserved.

**Start at the nitrogen-rich waste gas take-off from Darwin LNG and include helium liquefaction.**
The plant report connects an approximate feed concentration to successive enrichment targets
and a saleable liquid grade. It documents commissioning and shipment, but leaves overall yield
and utility demand OPEN.

## Feed alternatives

- **LNG nitrogen off-gas (selected).** Darwin LNG supplies about 3 mol% He. The BOC facility
  has a nameplate rate of 860 L/h of liquid helium at 99.999 mol% He
  ([Darwin facility report](https://www.laohamutuk.org/Oil/tax/LindeDarwinHeliumMay2010s.pdf),
  pp. 2–3, The Process Concept and Project Execution Challenges). The precise upstream flash or vent
  connection is OPEN. Applying this assay to tank boil-off would change the feed basis.
- **Natural gas through nitrogen rejection.** At Odolanów, nitrogen rejection
  recovers pipeline gas alongside helium. [ORLEN](https://www.orlen.pl/en/about-the-company/what-we-do/onshore-assets-in-poland/orlen-upstream-polska-division/upstream-polska-zielona-gora-branch)
  (Odolanów history) reports 0.3–0.4% He in the original Polish gas discoveries
  (percentage basis and current inlet assay OPEN).
  [Wrocław University of Technology](https://akademiainzynierska.pl/wp-content/uploads/2024/04/Kriogenika_seminarium-2024-04-11.pdf)
  (PDF p. 67, PGNiG Odolanow plant slide) reports 446 t/year He.
  This boundary would also require the methane sales specification and helium losses
  into the methane-rich liquid.

Neither library case supplies the inlet. In `processes/lng-terminal-1/DESIGN.md` (D-004, derived from S-06),
the trains remove He before terminal storage. In `processes/natural-gas-processing-1/DESIGN.md`
(feed analysis and assumptions), helium is unreported and modelled as absent. Obtain a
separate upstream analysis before linking either case.

## Product and operations

ASSUMED functional unit is 1,000 kg contained He in the Darwin liquid grade at storage inlet.
Use saturated liquid at 1 atm absolute as the proposed reference state
([Nippon Helium](https://nippon-helium.co.jp/en/helium/), physical properties, normal
boiling point 4.25 K and molecular weight 4.003 kg/kmol). Actual Darwin transfer pressure
is OPEN. Exclude extraction, gas treating, LNG production, downstream storage losses,
container filling and distribution.

Include the connecting pipeline, metering and compression. Following the Darwin report
(The Process Concept), condense bulk nitrogen at liquid nitrogen temperature to obtain
25 mol% He crude. Oxidise trace H₂ catalytically with air and dry the gas. A second cold
separation at liquid nitrogen temperature raises He to 99 mol%. Liquefy recovered nitrogen
in its own cold box for separation duty and precooling. Adsorb remaining nitrogen and
other traces before modified Brayton liquefaction. ASSUMED cryogenic adsorption for
screening. Bed temperature, regeneration cycle, stage pressures, crude impurity breakdown
and actual adsorption method are OPEN.

## Screening balance

ASSUMED dry feed contains 96 mol% N₂ and 1 mol% CH₄ alongside the nominal Darwin He.
Neglect trace H₂ and associated air and water throughout this calculation. A measured
H₂ assay must reinstate the oxidiser and dryer balances. ASSUMED overall He recovery
is 90%. For bookkeeping assign the entire permitted product impurity to N₂ equivalent
on vaporisation. This allowance needs a freeze-out check before liquefier design.

Calculated kmol per functional unit, rounded independently. Combine all non-product
exits to avoid inventing individual vent analyses.

| Stream | He | N₂ | CH₄ |
|---|---:|---:|---:|
| Feed | 277.56960 | 8882.22722 | 92.52320 |
| Liquid product | 249.81264 | 0.00250 | 0 |
| Combined rejects | 27.75696 | 8882.22472 | 92.52320 |

Calculated product He P = 1000 / 4.003. Feed total F = P / (0.90 × 0.03).
Multiply F by each feed fraction. Product total D = P / 0.99999, with D − P
as impurity. Each reject equals feed minus product. Internal nitrogen circulation
cancels. Recovery includes He lost with condensate, purges and regeneration gas.

ASSUMED routing sends methane-bearing condensate back to site fuel after vaporisation
and adsorption tail gas to feed compression with a purge to the site fuel system.
Confirm fuel acceptance given nitrogen dilution. Vent surplus warmed nitrogen only
after checking methane slip. Measure vent, purge and fugitive methane separately
and distinguish fuel combustion from direct emissions. The combined reject row
cannot establish a methane emission factor.

**Trace hydrogen correction (calculated, assay OPEN).** Let q kmol H₂ replace q kmol
of feed N₂ at fixed F. ASSUMED all H₂ reaches the catalyst and reacts completely
according to 2 H₂ + O₂ → 2 H₂O. For stoichiometric dry air approximated as O₂
and N₂ with oxygen mole fraction y (ASSUMED model), add q/(2y) kmol air.
The dryer removes q kmol water, leaving zero H₂ in product and rejects.
Change combined reject N₂ by −q + q(1 − y)/(2y) kmol. He and CH₄ are unchanged.
The table and work estimate use the limiting case q = 0.

## Minimum work and utilities

Compression power, nitrogen refrigeration power and helium liquefier power are each
OPEN. For an ideal gas lower bound on separation alone, lump all non-He species
together and return both outlets to the feed pressure and ASSUMED 298 K.
Ignore reaction, cooling, liquefaction and any upstream pressure credit.

Calculated from the change in ideal Gibbs energy of mixing, with natural logarithms,
h(x) = x ln(x) + (1 − x) ln(1 − x). Reject He fraction
r = (0.03 F − P) / (F − D) = 0.00308325. Using rounded gas constant
R = 8.314 kJ/(kmol K) (ASSUMED precision), F = 9252.32002 and D = 249.81514 kmol,

**Wmin = 8.314 × 298 × [D h(0.99999) + (F − D) h(r) − F h(0.03)] / 3600
= 728.44 kWh per functional unit** (3600 kJ per kWh by definition).
Separating methane from nitrogen adds another duty. This bound cannot size a compressor.

## Shared burdens and hazards

Helium is a minor co-product of LNG or sales gas. Under the
[system model](../system-model.md) §2, subdivide dedicated recovery and liquefaction
first. For shared separation test exergy if outlet states differ. Fuel LHV cannot
weight inert helium. Otherwise compare prices per kg, excluding outputs below
1% of mass from the comparison. A highest-to-lowest ratio above 5 selects economic
allocation, otherwise use mass, including when only one qualifying product remains.
Check for a published sector override. The CO₂ exception does not establish a helium
cut-off. Host burdens and any exported nitrogen remain OPEN.

Review oxygen displacement around He and N₂ vents, ventilation and oxygen monitoring,
cold burns and brittle fracture, and high-pressure jet releases. Check trapped-liquid
relief and isolate air injection from combustible gas excursions
([Brown EHS](https://ehs.brown.edu/laboratory-safety/compressed-gas-cylinder-safety),
Common hazards, cryogenic liquids, high pressure and asphyxiation).

## Evidence needed

- **Tier 1.** Obtain a matched operating period with full inlet and outlet assays,
  sale pressure, net recovery, metered electricity by service, purchased utilities,
  methane emissions and host co-product quantities and prices.
- **Tier 2.** Validate He solubility in liquid nitrogen and methane, flash splits,
  freeze-out limits, adsorber breakthrough and regeneration losses. Close recycle,
  exchanger and expander balances against measured pressures, temperatures and power.

The Ullmann chapter named in the issue was unread. No LCI database supplied design data.
