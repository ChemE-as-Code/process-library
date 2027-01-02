---
stage: design-brief/v1
issue: 1064
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: null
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
    document: 1064-lead-compounds.md
    issue: 1064
    author: codex
  sha256: 38dae63636ac03aaa4991957f348a9fbefe86938af9862cc4b637297f204bb65
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Which product can leave the plant sets the functional unit at one tonne of dry powder
          packed at the factory gate, without container mass. The 8 t/day mill rating is evidence of scale
          only.
      feeds:
        state: present
        evidence: Gate and material balance takes refined lead ingots, 949.82 kg of pure Pb per tonne
          before losses, and 50.18 kg of oxygen taken up from air.
      product_grade_state:
        state: present
        evidence: Which product can leave the plant gives dry battery grey oxide at 70 wt% PbO and 30
          wt% metallic Pb, ASSUMED within the range the producer offers. Acid uptake and particle size
          await a buyer.
      route:
        state: present
        evidence: Evidence before selection chooses the ball mill, with ingot melting and casting of mill
          feed, over the Barton pot.
      boundary:
        state: present
        evidence: Gate and material balance runs from ingot receipt through melting, casting, milling,
          classification and dust collection to packing. Lead smelting and refining, battery recycling
          and paste mixing are outside.
      assumptions:
        state: present
        evidence: Gate and material balance marks as ASSUMED pure dry feed, no losses or other oxides,
          and return of conforming collected powder to product.
      comparison:
        state: present
        evidence: 'Screening comparison sets the mixture against the library activity lead-oxide-lead-metal-oxidation:
          949.82 against 928.32 kg Pb per tonne, a difference of 21.50 kg.'
      target:
        state: present
        evidence: Decision and next deliverable names a matched mill campaign balance with buyer-approved
          assay, weighed feed and shipments, metered utilities and stack tests.
    consistency:
      confirmed: true
      evidence: 'Product, feed, route and boundary agree. Recomputed: 300 + 649.8237 kg Pb and 50.1763
        kg O close to 1,000 kg, 949.8237 kg feed at 5.0 mg/kg gives 4.75 g Pb, and the Pb difference is
        21.50 kg. The stored inputs of 0.92832 kg Pb, 0.38525 kWh gas and 0.19031 kWh power per kg match
        lci/open/inorganics-gases-fertilisers.yaml.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [A] merchant grey oxide, adjustable free lead, 60 to 80% PbO and a ball mill
        of 8 t/day. [D] refined ingots, melting, ball casting, milling and heat release. [E] in the local
        file. [J] separate thresholds for lead and lead compounds. Unreachable: [B], [C], [F] and [I],
        excluded by robots rules, and [G] and [H], HTTP 202 with no text. These carry the Barton rating,
        mill process and control details, exposure limits, the battery lead limit and the US emission
        ceiling. No figure read was mismatched.'
    open:
    - 'Source [B] (Materials, robots rule) could not be read. It carries the Barton pot rating of 1,200
      kg PbO/h and supports the route comparison. Needed: a permitted copy of the article.'
    - 'Source [C] (OSHA oxide production page, robots rule) could not be read. It supports air classification,
      coarse return, dust collection and the exposure controls inside the boundary. Needed: a permitted
      source for these steps.'
    - 'Sources [F] and [I] (29 CFR 1910.1025 and 40 CFR 63 subpart PPPPPP, robots rules) could not be
      read. They carry the 30 and 50 µg/m³ limits, the 5.0 mg Pb/kg feed ceiling and the applicability
      to a merchant mill. Needed: the regulation text from a permitted official copy.'
    - 'Sources [G] and [H] (Directive (EU) 2024/869 and Regulation (EU) 2023/1542, HTTP 202 without text)
      could not be read. They carry the 0.03 mg/m³ limit and the 0.01% portable battery limit. Needed:
      the official texts.'
    deferred:
    - Cooling duty, holding fuel, electricity, airflow, and stack and fugitive lead per tonne packed await
      mill measurements.
    - Acid uptake and particle size limits await a buyer specification.
---
# Lead compounds — battery grey oxide

[Issue #1064](https://github.com/ChemE-as-Code/process-library/issues/1064) · Discovery only · Retain P3

## Which product can leave the plant?

Argus Metals sells grey oxide for lead-acid battery plates and offers adjustable residual metal content [A]. The functional unit is **one tonne of dry powder packed at the factory gate**, excluding container mass. The ASSUMED target within that offering is 70 wt% PbO and 30 wt% metallic Pb. This is a physical mixture. A buyer would also need an agreed acid uptake and particle size specification [A].

## Evidence before selection

| Route | Demonstrated scale and status | Limit of evidence |
| --- | --- | --- |
| Ball mill | Argus Metals, Bangladesh, reports commercial production and an installed grey oxide mill rated at 8 t/day [A]. | Actual daily dispatch and utilisation OPEN. |
| Barton pot | AUTOPART, Mielec, Poland. Researchers ran industrial campaigns on a stirred molten-lead reactor rated at 1,200 kg PbO/h [B]. | Rating on the authors' PbO basis. Packed mixture output and current operation OPEN. |

Select the mill because the same producer documents the feed, equipment and merchant product. The routes differ in particle formation and paste performance needs separate qualification [B, C]. A furnace melting ingots is part of the line. No independent furnace-only route to this residual-metal grade was established in [B, C].

Exclude fully oxidised litharge because it removes the desired metallic fraction. Red lead and lead dioxide change oxidation state. Silicates, sulfates, acetates, carbonates and halides require separate reagents and product specifications. Organolead additives serve a different market. These are scope decisions for battery paste feed.

## Gate and material balance

Receive refined lead ingots [D], melt and cast mill feed, then tumble in air. Abrasion exposes metal and releases partially oxidised fines. Include air classification, coarse return, dust collection, controlled transfer and packing [C, D]. ASSUMED routing sends conforming collected powder to product and segregates contaminated dust and dross for treatment. Include ventilation and cleaning. Lead smelting and refining belong to [#1063](https://github.com/ChemE-as-Code/process-library/issues/1063), battery recycling to [secondary lead](../processes/1608-secondary-lead.md). Stop before paste mixing.

ASSUMED pure feed, no moisture, losses or other oxides. For Pb + ½ O₂ → PbO, use the library mass ratios [E]. Oxygen mass per mole of oxide is calculated as 223.199 − 207.200 = 15.999 g/mol. Count only oxygen retained. Nitrogen and excess oxygen pass through, with gross airflow OPEN.

| Component | Calculation in kg per tonne packed | kg in product |
| --- | --- | ---: |
| Free Pb | 1,000 × 0.30 | 300.0000 |
| Pb bound in PbO | (1,000 × 0.70) × 207.200 / 223.199 | 649.8237 |
| O from air | 700 × 15.999 / 223.199 | 50.1763 |
| Total | 300.0000 + 649.8237 + 50.1763 | 1,000.0000 |

Calculated refined Pb demand is 300 + 649.8237 = **949.8237 kg**. Pb residual = 949.8237 − 300 − 649.8237 = 0 kg. Oxygen residual = 50.1763 − (700 − 649.8237) = 0 kg. Overall residual = 949.8237 + 50.1763 − 1,000 = 0 kg. This theoretical closure cannot establish plant yield.

Oxidation releases heat [D]. Reaction heat and cooling duty (MJ), start-up and holding fuel (kWh thermal, allocated over campaign output), and electricity for mill, fans and packing (kWh) are each **OPEN per tonne packed**. Stack and fugitive releases (kg Pb per tonne packed) and dust recovery (kg dry solids captured and returned per tonne packed, with Pb assay) are **OPEN**. Measure each separately. For US lead oxide manufacturing facilities, Table 1 sets a regulatory ceiling of 5.0 mg Pb per kg of lead feed [I]. For one tonne packed, 949.8237 kg lead feed × 5.0 mg Pb/kg ≈ 4.75 g Pb per tonne packed. This calculated ceiling gives no measure of actual stack emissions. Internal returns cancel across the gate. Add exported residues and emissions on a Pb basis to estimate actual metal purchases at steady state.

## Screening comparison

The global screening activity [E] groups litharge and leady oxide but calculates as pure PbO. Per tonne of its reference oxide the stored inputs convert to 0.92832 × 1,000 = 928.32 kg Pb, 0.38525 × 1,000 = 385.25 kWh gas heat and 0.19031 × 1,000 = 190.31 kWh electricity. Its energy estimates already convert metal-throughput intensities to oxide output. The selected mixture requires 949.8237 − 928.32 = **21.5037 kg more Pb** per equal tonne before losses. A separate sourced entry would preserve that grade distinction, replace generic energy midpoints with mill measurements and account for airborne Pb and exported solids.

## Exposure and market constraints

- Enclose powder transfers and extract at filling and collection points. Assess inhalation during filter service and ingestion from contaminated hands. Separate clean changing and eating areas and use controlled vacuum cleaning [C, F].
- **EU.** Directive (EU) 2024/869 sets an eight-hour limit of 0.03 mg Pb/m³ for lead and inorganic compounds and requires biological monitoring under specified conditions [G]. Check national implementation. Target industrial starter battery customers. The EU portable battery lead limit of 0.01% by weight applies to the finished portable battery, with a temporary zinc-air button cell exception [H]. Starter batteries have a separate classification.
- **US.** Federal general industry rules cover both constituents. The eight-hour action level is 30 µg Pb/m³ and permissible exposure limit is 50 µg Pb/m³. Apply exposure monitoring, engineering controls, hygiene and medical surveillance as triggered [F]. Subpart PPPPPP covers a standalone merchant grey oxide mill that is an area source and makes lead oxide for lead acid batteries, subject to the exemption in § 63.11421(e). The mill qualifies as a lead acid battery component manufacturing plant because it produces oxide for battery use without making finished batteries [I]. Screen elemental lead and lead compounds separately for release reporting at covered facilities [J].

## Decision and next deliverable

Keep P3. Commercial evidence resolves the route question. The next deliverable is a matched mill campaign balance with a buyer-approved assay, weighed feed and shipments, inventory changes, metered utilities, stack tests, fugitive estimates and dust disposition. Reconsider priority when that balance can support a distinct inventory.

## Source register and reuse

- **[A]** Argus Metals, [product description and free lead specification](https://argusmetals.com/page/lead_sub_oxide.html) and [infrastructure, automated mill line](https://argusmetals.com/page/infrastructure.html). Proprietary pages, factual identification and equipment rating only.
- **[B]** Rafał Szela, Stanisław Małecki and Krzysztof Gargul, [Materials, doi:10.3390/ma15144941](https://doi.org/10.3390/ma15144941), abstract, introduction, experimental method and Fig. 2 site attribution. CC BY 4.0, campaign facts summarised.
- **[C]** OSHA [oxide production](https://www.osha.gov/etools/battery-manufacturing/oxide-grid-processing/production), process descriptions and exposure controls. US federal text, public domain.
- **[D]** Birla Metal & Alloys [raw materials](https://birlametalsandalloys.com/index.php/raw-material-used-in-the-manufacturing/), grey oxide paragraph. Proprietary, qualitative facts only.
- **[E]** Repository data, CC BY 4.0, `lci/open/inorganics-gases-fertilisers.yaml`, `lead-oxide-lead-metal-oxidation`, inputs and source fields. Calculations above use the local screening record.
- **[F]** OSHA [29 CFR 1910.1025](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1025), paragraphs (b)–(e), (h)–(j). US federal regulation, public domain.
- **[G]** [Directive (EU) 2024/869](https://eur-lex.europa.eu/eli/dir/2024/869/oj/eng), annexes I and II, lead entries. EU legislation, reuse with attribution.
- **[H]** [Regulation (EU) 2023/1542](https://eur-lex.europa.eu/eli/reg/2023/1542/oj/eng), Articles 3 and 6 and Annex I, lead. EU legislation, reuse with attribution.
- **[I]** eCFR, [40 CFR Part 63, Subpart PPPPPP](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-63/subpart-PPPPPP), § 63.11421(a)–(b) and (e) (applicability and exemption), § 63.11426 (definitions) and Table 1 (emission limits). US federal text, public domain.
- **[J]** EPA [TRI advanced concepts](https://www.epa.gov/system/files/documents/2026-04/ry25_tri_advanced_concepts_final.pdf#page=42), lead thresholds discussion. US federal text, public domain.
