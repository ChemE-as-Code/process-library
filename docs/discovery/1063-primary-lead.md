---
stage: design-brief/v1
issue: 1063
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: nonferrous metallurgy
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
    document: 1063-primary-lead.md
    issue: 1063
    author: codex
  sha256: 5cb67413b0d6789fb2484733d029bf4a01d9bd6343b3c6bfeb7361639a4f667e
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: The opening section sets the functional unit at one tonne of cast primary lead pigs
          at the refinery gate. Annual capacity is deliberately not chosen because Trail totals include
          secondary feeds.
      feeds:
        state: present
        evidence: Screening balance gives 1,850 kg of dry galena concentrate at 54.6% Pb and 20% S, ASSUMED.
          Gate and stream accounting adds flux, carbon, coke and oxygen with quantities left OPEN.
      product_grade_state:
        state: present
        evidence: The opening section gives cast pigs at 99.99 wt% Pb, the grade marketed by Teck, without
          alloying.
      route:
        state: present
        evidence: The opening section and Commercial evidence select direct flash smelting of the KIVCET
          type, then drossing, oxygen softening and electrorefining. Sinter and blast furnace, lance and
          Imperial Smelting routes are comparisons.
      boundary:
        state: present
        evidence: Gate and stream accounting runs from receipt of dewatered concentrate to cast pigs,
          with the acid plant, slimes and silver and gold recovery inside. Mining, flotation, slag fuming,
          external residue processing and acid use are outside.
      assumptions:
        state: present
        evidence: Screening balance marks as ASSUMED the joint feed assay, the 1,850 kg charge, concentrate
          as sole source of Pb and S, and 95% sulfur capture to acid.
      comparison:
        state: present
        evidence: Commercial evidence sets Trail output of 81,400 and 56,400 t/year against capacities
          of 120,000 t/year at Herculaneum and 50,000 and 35,000 t/year at Chanderiya. This compares scale
          only. No reference is given for the required 98.99% lead recovery.
      target:
        state: present
        evidence: Next deliverable names a dated smelter campaign worksheet reconciling feed assays, feed
          shares, utilities, control measurements and payable products.
    consistency:
      confirmed: true
      evidence: 'Product, feed, route, boundary and balance agree. Recomputed: 1,010.1 kg Pb in, 999.9
        kg out, 10.2 kg residual and 98.99% recovery, 370 kg S in, 351.5 kg to acid, 18.5 kg residual
        and 1,076.47 kg pure acid, and 469.9 kg other constituents. The allocation steps follow docs/system-model.md,
        and the 3 to 6% Bi dross agrees with the bismuth brief.'
    sources:
      confirmed: false
      evidence: 'Confirmed: E1 US sinter and blast furnace route and carbon sources. U capacity of about
        120,000 t/year and closure in 2013. H 50,000 and 35,000 t Pb and 105,000 t Zn per year. T1 99.99%
        lead and indium from the zinc circuit. T2 81,400 and 56,400 t. T3 mixed feeds, electrorefining
        and the boiler completed in 2024. T4 furnace, softening, electrorefining and bismuth in slimes.
        Unreachable: E2, whose EPA archive address returned only a viewer title without the document.
        Small mismatch: T4 describes copper leaving drossing as matte, where the brief says copper dross.'
    open:
    - 'Source E2 (EPA industry profile, viewer page without text) could not be read. It carries the 45
      to 60 wt% Pb and 10 to 30 wt% S ranges that bound the assumed concentrate. Needed: a readable copy
      of table 8, p. 18, or another source for the concentrate assay.'
    deferred:
    - Coke, fuel, oxygen, flux, electricity, water and electrolyte use per tonne, and gross mass and energy
      closure, belong to the detailed balance.
    - Prices for allocation between lead, acid and precious metals, and measured CO2, SO2 and lead releases,
      belong to the inventory phase.
    - Minor metal splits for silver, bismuth, antimony, thallium, germanium and indium await plant assays.
---
# Primary lead from sulfide concentrate (#1063)

**P3 discovery recommendation.** Study direct flash smelting followed by electrorefining.
The functional unit is one metric tonne of cast primary lead pigs at the refinery gate,
99.99 wt% Pb (Teck grade, T1 below). Use the stated purity as the calculation point.
Exclude alloying, oxides (#1064) and [battery recycling](../processes/1608-secondary-lead.md).
No process ID or dataset is proposed at this stage.

## Commercial evidence before selection

| Route and site | Demonstrated status and scale | Implication |
| --- | --- | --- |
| Sinter strand and coke blast furnace, Herculaneum, Missouri | Commercial, reduced to about 120,000 t refined lead/year capacity before closure in 2013 (E1, U) | Historical US baseline with separate roasting and reduction |
| Direct top-submerged lance, Chanderiya, India | Commercial Ausmelt line listed at 50,000 t Pb/year capacity in FY 2018–19 (H) | Bath smelting alternative |
| Imperial Smelting shaft furnace, Chanderiya | Commercial in the same report, 35,000 t Pb/year alongside 105,000 t Zn/year capacity (H) | Requires a joint zinc and lead model |
| Direct KIVCET flash smelting, Trail, Canada | The site produced 81,400 t refined Pb in 2021 and 56,400 t in 2022, when the furnace shut down (T2). Boiler work completed in 2024 (T3) | Actual site output includes secondary and zinc-circuit feeds |

Choose the Trail sequence because the operator links bullion production to electrolytic
refining and silver and gold recovery, and markets a defined primary grade. The site total
cannot establish throughput or yield for concentrate alone. The following **proposed**
standalone boundary removes batteries and imported residues. Its feed comes from E2,
not a Trail assay. The other plants supply comparisons only.

## Gate and stream accounting

Follow the furnace and gas train described in T4. Receive dewatered galena concentrate after flotation. Dry and blend with flux and carbon,
flash oxidise with oxygen, reduce lead oxide with coke and settle bullion separately
from slag in the electric section. Include heat recovery, gas cleaning, dust return
with a controlled impurity bleed, and conversion of cleaned SO₂ to sulfuric acid through
absorption. Export acid at tank outlet (sale strength OPEN). Keep zinc-bearing slag
at the transfer to fuming and record any final discard separately. Count each parcel once.

Dross bullion, then soften it with oxygen to remove excess As and Sb (T4, PDF p. 25).
Cast anodes, electrorefine, remelt cathodes and cast pigs. Return anode
scrap and recoverable lead dross internally. Track the softening product, exported copper
dross, refinery residues, gas-cleaning purge, wastewater solids and releases to air. Include slime
processing through recovered silver and gold, with remaining minor-metal concentrates
at handoff. Mining, flotation, external residue processing and acid use lie outside.

## Screening balance per functional unit

E2 reports western flotation concentrates with 45–60 wt% Pb and 10–30 wt% S.
ASSUMED dry design assay within those ranges is 54.6% Pb and 20% S together.
ASSUMED charge is 1,850 kg dry. The remainder is 1,850 − 1,010.1 − 370 =
469.9 kg other constituents. Product impurities are 1,000 − 999.9 = 0.1 kg.
ASSUMED only concentrate supplies Pb and S, with steady inventories and negligible
product S. Recycles cancel. This tests elemental requirements before sizing equipment.

| Element (kg) | Fresh input | Accounted export | Unresolved residual (input minus export) |
| --- | ---: | ---: | ---: |
| Pb | 1,850 × 0.546 = 1,010.1 | 1,000 × 0.9999 = 999.9 in pigs | 10.2 |
| S | 1,850 × 0.20 = 370 | 370 × 0.95 = 351.5 in acid | 18.5 |

The acid capture fraction of 95% is ASSUMED. Using ASSUMED rounded formula masses
of 98 for H₂SO₄ and 32 for S gives 351.5 × 98 / 32 = 1,076.47 kg pure acid
equivalent, including oxygen and hydrogen from outside the concentrate. Required Pb
recovery is 999.9 / 1,010.1 = 98.99% rounded. Neither residual is a measured emission.
Close Pb across slag, dross, the softening product, slime products, bleed and releases, and S across sulfides,
sulfates and uncaptured gas. Gross mass and energy closure remain OPEN.

- **OPEN per tonne** — coke and dryer fuel by type, oxygen purity and quantity,
  air, electricity by furnace and refinery, flux composition and dose, water,
  electrolyte makeup, dust circulation and net residue masses.
- **OPEN direct emissions** — kg process CO₂ from oxidised reductant and carbonate
  flux (separate combustion and purchased power), kg elemental Pb in stack and
  fugitive releases, and kg SO₂ after acid recovery including bypass. Obtain
  matched annual flows and assays with corresponding cast output. E1's furnace
  accounting cannot supply a Trail emission factor.

## Joint products and interfaces

Under the [system model](../system-model.md#2-multi-functionality), subdivide dedicated acid
conversion, lead finishing and precious-metal recovery first. For shared smelting,
the outputs are neither fuel products nor streams differentiated by thermodynamic
state alone. Propose economic allocation pending same-period gate prices and sale
masses for pigs, acid at actual strength and payable metals. Apply the system model's
WBCSD rule (step 3). Exclude products below 1% by mass from the price test.
If the highest/lowest price per kg exceeds 5, use each product's share of total
mass times unit price, including priced minor metals. Otherwise use mass shares,
also if only one product qualifies. Prices and weights remain OPEN. Give no
avoided-production credit or second allocation to an internal intermediate.

For each host study report dry stream mass per functional unit, moisture, target and
Pb assays, recovery, recycle fraction, destination and burden at transfer. Test these
candidate sampling points before claiming production.

| Study | Additional information needed |
| --- | --- |
| Silver #798 | Anode slime Ag and Au split and payable silver after separation |
| Bismuth #771 | Electrorefining sends Bi to anode slimes (T4, PDF p. 25). Without Ca/Mg debismuthising, this route cannot supply the Kroll–Betterton dross (3–6 mass % Bi) specified in #771. That study needs either a pyrometallurgical refining variant of this host or a slimes-based feed with a verified Bi assay and recovery. |
| Antimony #852 | Oxygen softening removes some Sb with As, and anode slimes retain some Sb during electrorefining (T4, PDF p. 25). The destination, assay and amount of the softening product (As/Sb-bearing oxide or slag) remain OPEN. Measure the Sb split among the softening product, anode slimes and recycled solids before #852 can use the softening product as feed. |
| Thallium #1690 | Tl enrichment and net withdrawal in dust or scrubber purge |
| Germanium #790 | Ge in slag and fume crossing to zinc recovery |
| Indium #793 | In transferred to zinc processing versus incoming zinc residues, to prevent double counting (T1) |

The open activity `lead` in `lci/open/consumables-w7.yaml` screens a global
primary/secondary cradle-to-gate mix. A future primary component needs upstream
concentrate and utilities, conversion to kilograms and documented market weights
before rebuilding that mix. Keep `lead-secondary` in `lci/open/metals-alloys.yaml`
as the separate scrap comparator. Neither screening result supplies direct emissions.

**Next deliverable** — a dated smelter campaign worksheet reconciling simultaneous
feed assays, mixed-feed shares, utilities, control measurements and payable products.
Keep P3 until it demonstrates concentrate-specific recovery and resolves both residuals.

## Source register and reuse

- E1 — US EPA [Lead production TSD](https://www.epa.gov/sites/default/files/2015-02/documents/subpartr-tsd.pdf#page=3),
  PDF pp. 3–4, US process and carbon sources. Federal public-domain narrative.
- E2 — EPA [Primary lead industry profile](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=30000EIE.TXT),
  concentration, table 8, p. 18. Only factual ranges used. Underlying cited
  material has no assumed reuse licence.
- U — USGS [Scientific Investigations Report 2015–5114](https://pubs.usgs.gov/sir/2015/5114/sir20155114.pdf#page=9),
  domestic refinery capacity discussion, Herculaneum paragraph. Federal public domain.
- H — Hindustan Zinc [annual report 2018–19](https://www.hzlindia.com/uploads/Annual_Report_FY_2019_c5ccc92e93.pdf#page=40),
  PDF p. 40, smelting capacity by technology, Chanderiya rows. Operator copyright, isolated capacity facts only.
- T1 — Teck [Other Metals](https://www.teck.com/products/other-metals), Refined Lead and Indium.
  Operator copyright, product facts only.
- T2 — Teck [2022 management discussion](https://www.teck.com/media/2023-Managements-Discussion-and-Analysis.pdf#page=15),
  PDF p. 15, Trail production comparison. Operator copyright, output figures only.
- T3 — Teck [annual information form](https://www.teck.com/media/AIF-2025.pdf#page=22),
  Trail Operations, lead smelting and maintenance paragraphs. Operator copyright,
  process and maintenance facts only.
- T4 — [BC Property File PF888919](https://propertyfile.gov.bc.ca/reports/PF888919.pdf#page=23),
  KIVCET Furnace section from PDF p. 23, bullion softening and Lead Refinery on PDF p. 25.
  Rights retained by the original author, engineering facts only.

For copyrighted sources the reuse basis is individual facts expressed independently.
No rights to reproduce source text, illustrations or compilations are assumed.
