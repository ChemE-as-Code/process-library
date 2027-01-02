---
stage: design-brief/v1
issue: 1056
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: iron-steel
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
    document: 1056-high-purity-iron.md
    issue: 1056
    author: codex
  sha256: 509dc21afb7490e23e7fc60d116ef777dfb2403c5691807accd1772640c7a165
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets one dry tonne of electrolytic iron flake at the plant gate. Site capacity
          is OPEN.
      feeds:
        state: present
        evidence: Plant boundary names raw metallic iron as soluble anodes, with iron-ammonium sulfate
          makeup and pH reagents. 1,019.9 kg fresh Fe is needed. Anode grade and bath composition are
          OPEN.
      product_grade_state:
        state: present
        evidence: Product is MAIRON SHG-1 dry flake, at least 99.95% pure, with oxygen at most 150 ppm
          and carbon at most 30 ppm.
      route:
        state: present
        evidence: Route evidence selects electrorefining of raw iron over carbonyl decomposition and arc
          reduction.
      boundary:
        state: present
        evidence: Plant boundary runs from anode preparation to packed flake. Ironmaking, powder milling,
          external waste treatment and alloy melting are outside.
      assumptions:
        state: present
        evidence: Screening assumes 98% iron recovery, 1.2 V cell voltage, 90% current efficiency and
          ferrous chemistry.
      comparison:
        state: present
        evidence: Calculated DC electricity of 1,279 kWh/t is set against 1,000 to 1,600 kWh/t in [F],
          with a warning that this does not validate the inputs.
      target:
        state: absent
        evidence: No next work output is named. Recommendation only lists data to obtain before the priority
          is raised.
    consistency:
      confirmed: true
      evidence: Recomputed fresh iron (1,019.898 kg), iron loss (20.398 kg), 17,897.75 mol and 1,279 kWh/t.
        All agree. The magnet brief confirms electrolytic iron as a feed and excludes crude steel. Product,
        route and boundary describe the same flake plant.
    sources:
      confirmed: false
      evidence: 'Confirmed by reading: A (99.95% purity, every SHG-1 limit quoted, magnets as a use),
        B history and questions page (electrolytic refining since 1967, electrolysis of raw iron), C (carbonyl
        powder since 1924), D (about 1 t/day pilot on natural gas, 10,000 t/yr in 2027, 500,000 t/yr in
        2030, October 2026 groundbreaking headline), F (iron-ammonium sulfate, 1,000–1,600 kWh per tonne),
        G (55.845) and H (Faraday constant). The production diagram of B opens without readable content,
        so the crushing, grinding and packing sequence is unchecked. Unreachable: E (empty page) and I
        (HTTP 403). The magnet brief does name electrolytic iron as a feed.'
    open:
    - Set an anode iron grade with its impurities, measured or ASSUMED. The purification duty and the
      bleed cannot be defined without it.
    - 'Sources not reached: the production diagram of B (no readable content; carries the finishing sequence
      of the flake branch and the absence of an anneal, so it shapes the boundary), E (empty page; carries
      the 2028 first output and the 300,000–500,000 tons/year goal) and I (HTTP 403; carries the commissioning
      dates). Needed: view the diagram first. E and I concern a route that was not selected.'
    deferred:
    - Cell design, bath composition, current density and measured recovery.
    - Need for a hydrogen anneal after drying.
    - Rectifier, heating and finishing energy, and bleed treatment.
---
# High-purity iron

Proposed, unreviewed discovery brief for [#1056](https://github.com/ChemE-as-Code/process-library/issues/1056) and [coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174). It reserves no process ID and claims no maturity.

## Product and customer

Use **one metric tonne of dry MAIRON SHG-1 electrolytic iron flake**, inspected and packed at the plant gate, excluding packaging mass. Toho Zinc specifies at least 99.95% purity for the flake family. For SHG-1, maximum concentrations in ppm include oxygen 150, carbon 30, phosphorus and sulfur 20 each, nitrogen 15 and hydrogen 10 [A]. Whether Fe is determined by difference or on a metals basis is OPEN.

Toho lists rare-earth magnets as an application [A]. This supports screening the flake as a melt charge for [rare-earth magnets](1636-rare-earth-magnets.md). The buyer's minimum Fe and allowable impurities remain OPEN. As that brief notes, `iron-steel-1` delivers crude steel. Direct substitution would bypass purification and leave carbon and residual metals uncontrolled against the flake specification. Even use as an anode requires an assay and evidence of impurity rejection.

## Route evidence

| Route | Demonstrated scale and date | Capacity and plans |
| --- | --- | --- |
| Electrorefining of raw iron | Toho Zinc began refining at Fujioka, Japan, in 1967 [B]. Commercial flake is listed [A]. | Site capacity and annual SHG-1 output OPEN. |
| Carbonyl decomposition | BASF records industrial powder production at Ludwigshafen, Germany, from 1924 [C]. | Current capacity and grade split OPEN. |
| Electric arc reduction of ore with natural gas | Hertha Metals reports a continuous Texas pilot at roughly 1 t/day on natural gas only and shipments of samples. Hydrogen is a future option [D]. Pilot start year and dedicated high-purity throughput OPEN. | Chalyx construction began in October 2026 [D, I]. Hertha targets 2027 for 10,000 t/yr of high-purity iron (announced, not operating) [D]. The July interview projects first output in early 2028 [E]. Mining Weekly reports planned commissioning in late 2027 and commercial production in early 2028 [I]. The company’s 300,000–500,000 tons/year goal by end 2030 [E] (ton basis OPEN) is not high-purity iron capacity. Hertha targets 500,000 t/yr in 2030 at a separate commercial iron and steel mill [D]. |

Select **electrorefining** because a producer documents the feed class, finishing sequence and saleable impurity limits. The detailed cell design below remains unverified for Fujioka. Leave sponge carbonylation, CO recycle and decomposition through powder collection to [iron pentacarbonyl](1598-iron-pentacarbonyl.md). Stop at flake before powder milling or classification. Other powder routes and powder performance belong to [iron and steel powder](1672-iron-and-steel-powder.md).

## Plant boundary

Toho describes raw iron electrolysis and shows cathode crushing, grinding, inspection and packaging on the flake branch [B]. The following operating details are ASSUMED for screening.

- Receive raw metallic iron, prepare soluble anodes and supply electricity, water, iron-ammonium sulfate bath makeup [F], pH reagents and packaging. Feed grade and bath composition are OPEN.
- Circulate and filter electrolyte, return clarified liquor and purge a bleed to control dissolved impurities. Strip, rinse and dry cathodes before flake finishing. Recycle clean offcuts internally.
- Dispatch packed flake. Account separately for spent bleed, wash effluent, anode slime, filter cake, rejected fines and hydrogen-bearing cell exhaust after mist removal. Stream rates and treatment duties are OPEN.
- Exclude upstream ironmaking and utility production, external waste treatment, transport and alloy melting. No hydrogen anneal is shown on the flake branch [B]. Exclude it pending confirmation of the gas specification after drying. If needed, add furnace heat, hydrogen makeup, water vapour and purge gas before inspection.

## Screening calculations per tonne

ASSUMED aqueous ferrous chemistry gives anode Fe → Fe²⁺ + 2e⁻ and cathode Fe²⁺ + 2e⁻ → Fe. Net transfer moves iron from anode to cathode. Competing cathodic reduction 2H⁺ + 2e⁻ → H₂ consumes charge.

**Calculated iron balance.** Treat the purity floor as bulk Fe mass fraction for this case only. ASSUMED net Fe recovery of 98% allows a small loss to purge and solids despite liquor recycle. Actual yield is OPEN. At steady inventory, counting any Fe in makeup with fresh feed and assuming all deposited Fe ships after internal recycle:

- Product Fe = 1,000 × 0.9995 = 999.500 kg.
- Fresh Fe = 999.500 / 0.98 = 1,019.898 kg. Gross raw iron mass requires its assay and the makeup split.
- Combined Fe loss = 1,019.898 × 0.02 = 20.398 kg. Distribution among outlets is OPEN.
- Residual = 1,019.898 − 999.500 − 20.398 = 0.000 kg Fe by construction.

**Calculated DC electricity.** Use two electrons per Fe from the assumed half-reaction, molar mass 55.845 g/mol [G] and rounded Faraday constant 96,485 C/mol [H]. ASSUMED cell voltage 1.2 V allows for resistance and electrode overpotentials in a same-metal cell. ASSUMED cathodic current efficiency 90% allows competing hydrogen evolution independently of material recovery.

- Deposited amount = 999,500 / 55.845 = 17,897.75 mol Fe.
- Cell work = 17,897.75 × 2 × 96,485 × 1.2 / (0.90 × 3,600,000) = **1,279 kWh/t flake**.

This falls within the 1,000–1,600 kWh/t refined iron reported for iron-ammonium sulfate purification [F]. That teaching reference gives no plant or meter boundary. Agreement cannot validate the assumptions. Rectifier losses, bath heating, pumping, drying and finishing electricity remain OPEN beyond the DC estimate.

## Recommendation

Keep **P3**. A commercial product and a plausible customer are identifiable. Before raising priority, obtain a buyer specification, producer assay basis, site throughput, anode and bleed analyses, measured recovery and matched cell voltage, current efficiency and plant energy records.

## Source register

For A–G and I use only factual observations in original wording and own arithmetic. Treat each page as copyright protected with no redistribution licence assumed. H supplies a US government physical constant only. No source artwork or tables are reproduced.

- **A** — [Toho Zinc, MAIRON Flake](https://www.toho-zinc.co.jp/eng/business/electronic/iron/mf.html), purity bullet, applications, chemical components table (SHG-1 standards column) and packing table.
- **B** — Toho Zinc [history](https://www.toho-zinc.co.jp/eng/company/history.html), Fujioka start entry, [FAQ](https://www.toho-zinc.co.jp/eng/business/electronic/iron/techterm.html), manufacture answer, and [production diagram](https://www.toho-zinc.co.jp/eng/business/electronic/iron/flow.html), flake branch.
- **C** — [BASF chronology](https://www.basf.com/es/es/who-we-are/historia/chronology/1925-1944/1934), magnetic tape entry, paragraph on induction coils.
- **D** — [Hertha Metals](https://herthametals.com/), continuous pilot and sample shipment statements, natural gas and hydrogen section, pilot, Chalyx and commercial mill capacity panels, and October 2026 Fastmarkets groundbreaking headline in News.
- **E** — [National Defense](https://www.nationaldefensemagazine.org/articles/2026/7/28/highpurity-iron-producer-addressing-rare-earth-magnet-gap), dateline, opening furnace description and Chalyx groundbreaking paragraph.
- **F** — [EEEGUIDE, electrolytic refining](https://www.eeeguide.com/refining-of-metals-by-electrolysis/), iron purification paragraph, electrolyte and specific energy.
- **G** — [CIAAW, iron](https://ciaaw.org/iron.htm), standard atomic weight recommendation.
- **H** — [NIST CODATA constants table](https://physics.nist.gov/cuu/Constants/Table/allascii.txt), Faraday constant row.
- **I** — [Mining Weekly, 12 October 2026](https://www.miningweekly.com/article/us-high-purity-iron-producer-hertha-metals-starts-commercial-plant-build-in-texas-2026-10-12), opening paragraph on Chalyx groundbreaking and paragraph on commissioning and commercial production.
