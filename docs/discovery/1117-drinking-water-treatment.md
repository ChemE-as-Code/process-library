---
stage: design-brief/v1
issue: 1117
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: utilities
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
    document: 1117-drinking-water-treatment.md
    issue: 1117
    author: codex
  sha256: 45803a7ae26d7a3b9abd90a3b3fbec8b870299862ce9ace004451cee45b53d87
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and service sets 1,000 m³ of drinking water delivered to the network at the
          works outlet. No plant capacity is chosen, which a functional unit permits.
      feeds:
        state: present
        evidence: 'Screening inventory: 1,042 m³ of lake water and 20.84 kg of alum hydrate (ASSUMED 20
          mg/L) per 1,000 m³. Hypochlorite, lime or CO2, carbon make-up and electricity are named and
          left OPEN.'
      product_grade_state:
        state: present
        evidence: Potable water with EU Directive 2020/2184 as design target, at the works outlet; the
          brief notes that compliance is normally judged at the consumer's tap.
      route:
        state: present
        evidence: Routes table selects alum coagulation, flocculation, settling, rapid sand, granular
          activated carbon and hypochlorite contact; groundwater treatment and membranes are set aside
          with reasons.
      boundary:
        state: present
        evidence: Boundary includes abstraction, intake lift, treatment to contact storage, filter washing
          and sludge collection; catchment, distribution pumping, carbon regeneration and sludge disposal
          are excluded.
      assumptions:
        state: present
        evidence: 'Marked ASSUMED: 40 m³ wash water, 2 m³ water with sludge, 20 mg/L alum, 10 NTU at 1
          mg/L solids per NTU, complete capture and no recycle.'
      comparison:
        state: present
        evidence: 'Thin. The routes table sets named works side by side by rating in million US gallons
          per day: Croton 290, Andover 9, Columbia Heights 78. None is compared with a dose or energy
          figure of this service.'
      target:
        state: absent
        evidence: Header agrees. The closing section only says which plant data, jar tests and verifications
          are needed before P3 is raised; no diagram, balance, run record or model is named as the next
          output.
    consistency:
      confirmed: true
      evidence: 'Recomputed: 1,000 + 40 + 2 = 1,042 m³; 20 mg/L gives 20.84 kg alum hydrate; 156/594 kg
        hydroxide per kg gives 5.47 kg, plus 10.42 kg suspended solids, 15.9 kg in all. The stated route,
        boundary and flows use the same lake water case, and the library processes named exist in the
        roles described, with sodium-hypochlorite-1 a design brief only. The items present agree.'
    sources:
      confirmed: false
      evidence: 'Confirmed: 3 (Lake Ontario water; coagulant, rapid and gentle mixing, filters with sand
        and anthracite or activated carbon), 4 (9 million gallons per day, aeration, iron and manganese
        filtration, chlorination), 5 (78 million gallons per day in warm weather, existing filter plant
        as pretreatment). Unreachable: 1 (empty response from EUR-Lex), 2 (robots rule), 6 (only a viewer
        title page was returned). Source 1 defines the product quality, 2 is the main scale evidence for
        conventional treatment and 6 supports the solids balance method.'
    open:
    - 'Unreachable sources: Directive (EU) 2020/2184 [1] (empty response) carries the quality target and
      point of compliance; the New York Water FY 2026 engineer report [2] (robots rule) the 290 million
      gallons per day rating and treatment steps at Croton; the US EPA simultaneous compliance guidance
      [6] (only a viewer title page was returned) the solids accounting. Needed: a reading of Articles
      5 and 6 with Annex I, the Croton paragraph in chapter 5 and section 6.4.1.'
    deferred:
    - Jar tests, disinfectant demand, carbon replacement rate and metered electricity, to be taken from
      one works over the same period.
    - Pathogen control, disinfection by-products and water quality between outlet and tap.
    - Split of solids between sludge and wash water, and their treatment or disposal.
---
# Drinking water treatment from surface water

**Unreviewed discovery brief for [#1117](https://github.com/ChemE-as-Code/process-library/issues/1117) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Calculation maturity is **not assessed**.

## Product and service

Deliver **1,000 m³ of drinking water to the distribution network** at the works outlet. Use the quality requirements of EU Drinking Water Directive 2020/2184 [1] as the design target. For network supplies the normal compliance point is the consumer's tap. Outlet testing alone cannot demonstrate compliance after distribution.

Select lake water because variable suspended matter makes clarification and filter washing integral to the service. Retain dissolved minerals where compatible with drinking water quality. The industrial services in `water-softening-1` (hardness removal for make-up water) and `demineralised-water-1` (low dissolved ion content) have different acceptance criteria. Neither supplies this potable service.

## Routes and deployment

Capacities are plant ratings in million US gallons per day. The examples establish scale for individual treatment sequences. Deployment of the exact selected combination remains **OPEN**.

| Route | Scale evidence | Decision |
| --- | --- | --- |
| Conventional surface water | Croton, New York, 290 maximum, uses dissolved-air flotation, filtration and UV [2]. Toronto treats Lake Ontario water with granular media including activated carbon [3]. | **Selected.** Rapidly mix aluminium sulfate, flocculate, settle, pass through rapid sand then granular activated carbon (GAC), and disinfect with sodium hypochlorite in a contact tank. Settling gives a distinct sludge stream and GAC targets dissolved organics. |
| Groundwater | Andover, Minnesota, 9, aerates well water, filters oxidised iron and manganese and chlorinates [4]. | Appropriate for dissolved metals in wells. It would omit the lake clarification duty. |
| Membrane treatment | Columbia Heights, Minneapolis, 78 warm-weather design capacity for ultrafiltration (UF) after pretreatment [5]. | Defer UF pending a microbial barrier comparison. Nanofiltration (NF) or reverse osmosis (RO) would add concentrate handling without an identified dissolved contaminant requiring rejection. |

## Boundary

Include local abstraction, screening, intake lift, treatment through contact storage, pH adjustment as needed, filter washing and sludge collection. Bring in raw water, chemicals, replacement media and electricity. Export finished water, spent wash water, wet sludge, screenings and spent carbon.

Exclude catchment management, long-distance raw-water conveyance, off-site carbon regeneration and sludge disposal. Stop before distribution pumping because network elevation and pressure depend on the service area. Exclude network leakage and booster disinfection on the same basis.

## Screening inventory per 1,000 m³ delivered

**ASSUMED** denotes a sensitivity case, **OPEN** a missing quantity. No doses are operating recommendations. For a first water balance assume no recycle, negligible chemical carrier volumes and no other water losses.

| Flow | Quantity and basis |
| --- | --- |
| Backwash and sludge water | **ASSUMED** 40 m³ of filtered water discharged after washing both beds combined and 2 m³ of water leaving with sludge |
| Lake water | *Calculated* 1,000 + 40 + 2 = **1,042 m³** |
| Aluminium sulfate | **ASSUMED** 20 mg/L of intake as dry Al₂(SO₄)₃·14H₂O equivalent. *Calculated* 20.84 kg |
| Lime or CO₂ | **OPEN** pending inlet alkalinity, post-coagulation pH and finished-water stability target |
| Hypochlorite | **OPEN** kg available chlorine pending demand, contact time and required residual. Dose after withdrawing wash water. |
| GAC | **OPEN** kg fresh carbon per delivery. Divide annual make-up including regeneration losses by annual delivered volume in thousands of m³. |
| Electricity | **OPEN** kWh/m³ delivered for intake and works. Multiply by 1,000 for this service. Separate high-lift network meters. |
| Dry sludge solids including solids in backwash | *Calculated* **15.9 kg** across both waste streams, as derived below |

Following the solids balance approach in [6], add captured suspended matter and coagulant precipitate. **ASSUMED** raw turbidity of 10 NTU and a site conversion of 1 mg/L suspended solids per NTU give 10 mg/L. This conversion needs paired samples. Assume complete capture, no polymer, no lime precipitation and negligible carbon fines.

Use ideal dry hydroxide stoichiometry to keep the hydrate basis explicit. One mole of alum hydrate gives two of Al(OH)₃, or approximately 156/594 kg hydroxide per kg hydrate. The *calculated* total is 10 × 1,042 / 1,000 + 20.84 × 156 / 594 = **10.42 + 5.47 kg**. This excludes bound water beyond the hydroxide and additional adsorbed organics. The split between settled sludge and wash water is **OPEN**. Count these solids only once.

## Library links

- `aluminium-sulfate-1` provides the selected coagulant route. Match on Al₂O₃ assay before converting to purchased mass. `ferric-chloride-1` is an alternative requiring a new solids balance. [Polyaluminium chloride](842-polyaluminium-chloride.md) is a discovery option.
- `sodium-hypochlorite-1` is a design brief for bleach from chlorine and caustic supplied by `chlor-alkali-1`. Count upstream production through the bleach supply chain only.
- `lime-1` could supply quicklime with on-site slaking. `activated-carbon-1` supplies a virgin granular carbon design. Drinking-water grade qualification and spent-media handling remain open.
- `utility-wwtp` models biological wastewater treatment. Acceptance of mineral wash solids needs separate assessment. No existing entry connects these supplies to the potable outlet.

## Source register

Read the indicated sections or excerpts only. USLCI and HiQLCD listing names were discovery leads only. No database inventories or results were used.

1. [Directive (EU) 2020/2184](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?from=EN&uri=CELEX%3A32020L2184), Articles 5 and 6(1)(a), read provisions referring to Annex I and network compliance.
2. [New York Water, FY 2026 consulting engineer report](https://www.nyc.gov/assets/nyw/downloads/pdf/engineer/nyw-fy2026-consulting-engineer-report.pdf#page=18), chapter 5, Croton WFP capacity and treatment paragraph, read excerpt.
3. [City of Toronto, Tap Water in Toronto](https://www.toronto.ca/services-payments/water-environment/tap-water-in-toronto/), “How water is treated” and microplastics discussion, read excerpts on intake, mixing and media.
4. [Andover comprehensive water system plan](https://www.andovermn.gov/DocumentCenter/View/4109/Ch-4-B---Comprehensive-Water-System-Plan#page=11), chapter 4, PDF page 11, read treatment plant description.
5. [Minnesota Department of Health, Minneapolis Ready for Ultrafiltration](https://www.health.mn.gov/communities/environment/water/waterline/featurestories/mplsultrafiltration.htm), opening capacity paragraph and Columbia Heights pretreatment description, read excerpts.
6. [US EPA, simultaneous compliance guidance](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P100RUPJ.TXT), §6.4.1, pp. 6-5–6-6, read solids accounting discussion. The calculation above uses stoichiometry in place of the manual's empirical alum factor.

## Open points and priority

Keep **P3** until one works can provide seasonal turbidity and solids pairs, jar tests, chemical assays, metered flows and power, carbon replacement records and measured dry residuals for the same period. Verify pathogen control, disinfection by-products and outlet-to-tap quality before claiming the service meets its target.
