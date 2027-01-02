---
stage: design-brief/v1
issue: 1154
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: out-of-taxonomy
family_note: mineral products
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
    document: 1154-refractory-bricks.md
    issue: 1154
    author: codex
  sha256: 0834e8a041ad6be05cb58710b44bb6324df8f60bd1f6b1b9f812f2a104f36d12
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Reference product sets 1 t of accepted, cooled fireclay brick at final inspection before
          packaging. The example tunnel kiln runs at 4 t/h; no annual capacity is stated.
      feeds:
        state: present
        evidence: Factory boundary and material screen gives 740 kg chamotte, 300 kg dry plastic clay,
          50 kg water and 40 kg internal returns per tonne; Utilities gives 3.360 GJ gas and 123.8 kWh
          electricity.
      product_grade_state:
        state: present
        evidence: Reference product targets a hot-blast-stove fireclay brick of nominally 42% alumina
          and 2.00 to 2.20 g/cm³, like Firebird RN-42. The recipe is not yet tied to that grade.
      route:
        state: present
        evidence: Reference product and route selection picks hydraulically pressed, dried, tunnel-fired
          fireclay from chamotte and plastic clay; magnesia, high-alumina and magnesia-carbon bricks are
          described as alternatives.
      boundary:
        state: present
        evidence: Factory boundary runs from receipt of purchased chamotte and clay to inspected brick,
          with clean fired rejects returned. Chamotte calcination, freight, installation, service and
          lining recovery are outside.
      assumptions:
        state: present
        evidence: 'Marked in place: the recipe, 10% clay ignition loss, carbonate-free feed, 50 kg rejects,
          the gas and heating-value basis of 3,200 kJ/kg, the 500 kJ/kg dryer share and the 123.8 kWh
          site electricity.'
      comparison:
        state: present
        evidence: Comparison sets 1,040 kg dry solids and 3.360 GJ gas against 1,200 kg clay and 5.1244
          GJ in the library's refractory-bricks activity, a gas difference of 1.7644 GJ.
      target:
        state: absent
        evidence: No next output is named. The brief ends with assays, press and kiln records, metered
          energy and stack data to obtain before building an entry, which is a list of gaps.
    consistency:
      confirmed: true
      evidence: Recomputed the 1,130 kg press feed, 1,050 kg gross fired output, zero external residual,
        0.525 and 2.835 GJ, 188.5 kg fuel CO₂, 146 to 214 kWh/t, the four stack-emission ranges and the
        1.7644 GJ difference. All agree. Library values match. The brief itself notes that 123.8 kWh/t
        lies below the magnesia step energies; this is an uncertainty, not a contradiction.
    sources:
      confirmed: false
      evidence: 'Confirmed: [B] the fireclay tunnel kiln (4 t/h, 1,260 °C, 3,200 kJ/kg, 10,000 to 15,000
        m³/h), the fireclay dryer (500 kJ/kg, 2.1 t/h), firing ranges and alternatives, non-basic kiln
        concentrations, magnesia step energies and the periclase-chromite flows; [F] RN-42 at 42% alumina
        and 2.00 to 2.20 g/cm³; [L] in the library, 1.2 kg clay, 5.1244 MJ gas, 0.123778 kWh and 0.06
        t·km per kg. Unread: [I], the IPCC combustion chapter, excluded by robots.txt. The library''s
        own heat record quotes the same 56,100 kg/TJ, but that is not a reading of [I].'
    open:
    - 'The brief says to obtain a matched line and grade before building an entry: feed assays and recipe,
      press and kiln schedule, metered fuel and electricity, and dust and stack data. Needed: those records,
      or a person''s decision to start from the assumed recipe.'
    - 'Sources not confirmed for one value only. [I] (IPCC 2006 Volume 2, Table 2.3, robots.txt excludes
      it) carries the 56,100 kg CO₂/TJ behind 188.5 kg fuel CO₂ per tonne. Needed: a reading of that table,
      or a readable source for the factor.'
    deferred:
    - Oxide closure against 42% alumina follows once clay and chamotte assays exist.
    - Kiln and dryer heat recovery, press sizing and electricity by step belong to design.
    - Stack factors on a matched flow and oxygen basis, and handling dust, belong to the inventory.
---
# Refractory bricks

[Issue #1154](https://github.com/ChemE-as-Code/process-library/issues/1154) · P3 · Unreviewed. Calculation maturity is not assessed.

## Reference product and route selection

Use **1 t of accepted, cooled fireclay brick** at final factory inspection, before packaging. Target a hot-blast-stove brick like Firebird RN-42, nominally 42 mass % Al₂O₃ with reference bulk density 2.00–2.20 g/cm³ (F, p. 2). These are commercial benchmarks. The example kiln has no verified link to that grade or supplier.

Fireclay directly tests the library's clay proxy and has a class-specific energy observation. The alternatives need different purchased grains or bonding chemistry. The following industrial examples come from B, §§2.3.3.1–5, Tables 2.10–2.11 and §2.3.3.7. Throughputs refer to equipment, not annual sales or matched lines. Pressing is the selected forming option for each fired variant.

- **Fireclay.** Blend crushed chamotte with plastic clay, hydraulically press and dry. The firing range is 1250–1500 °C. The tunnel example processes 4 t/h at 1260 °C.
- **Magnesia.** Grade sintered magnesia, mix with binder, press and dry. The general range is 1400–1800 °C. The reported tunnel examples reach 1760–1850 °C at 2–8 t/h, extending above that general range. Dead burning belongs with [magnesium compounds](1074-magnesium-compounds.md).
- **High alumina.** Press a graded bauxite or alumina body with binder and fire at 1500–1800 °C. A high-alumina dryer handles 3.5 t/h. B Table 2.11 lists a bauxite-brick tunnel kiln at 4 t/h and 1400 °C, below the general firing range.
- **Magnesia-carbon.** ASSUMED variant with magnesia, graphite and resin. For carbon bonds generally, B describes hot pressing with binder and either hardening around 150–220 °C or air-excluded tempering at 320–550 °C. A specific MgO-C schedule and demonstrated throughput are OPEN.

## Factory boundary and material screen

Receive dry purchased chamotte and clay. Crush and screen grain, weigh fractions, mix with clay binder and water, press, dry, tunnel-fire and cool. Inspect dimensions and cracks, segregate off-grade material and crush clean fired rejects back into the grain batch. Chamotte calcination, inbound freight, installation, service and spent lining recovery lie outside. [#781](https://github.com/ChemE-as-Code/process-library/issues/781) shares preparation and kiln operations for construction ceramics. Its product specifications and fuel rates do not establish refractory performance.

All quantities below are kg per functional unit. This is an ASSUMED steady-state test recipe to expose yield sensitivity. The recipe and yield for the selected fireclay grade remain unverified.

- ASSUMED fresh chamotte 740, dry plastic clay 300 (also the binder), separate additives zero, added water 50 and internal fired returns 40. *Calculated* press feed = 740 + 300 + 50 + 40 = 1130.
- ASSUMED all added water evaporates during drying. Dry clay loss on ignition is ASSUMED 10% as bound water, with inert chamotte and returns. *Calculated* kiln loss = 300 × 0.10 = 30 and gross fired output = 1130 − 50 − 30 = 1050. Carbonate CO₂ is zero only under the ASSUMED carbonate-free feed. If assays show carbonate, partition measured ignition loss before assigning CO₂.
- ASSUMED inspection rejects 50, of which 40 return and 10 leave as scrap. Green losses and net dust loss are neglected for closure. *Calculated* external residual = (740 + 300 + 50) − (1000 + 10 + 50 + 30) = 0. This body balance excludes combustion air and gases. Oxide closure against the target remains OPEN.

B Fig. 3.6 (p. 112) gives a cross-check for another brick class. Per 1000 kg of periclase-chromite brick, it shows 40 kg of fired broken ware against the ASSUMED 50 kg here, plus 20 kg of dried and 60 kg of green broken ware returned to preparation. This screen omits both pre-firing returns. The example adds 5 kg of water against 50 kg here and separately uses 25 kg of sulphite liquor. Added water alone therefore cannot establish total moisture or validate the fireclay drying loss.

## Utilities and direct emissions

B Table 2.11 gives 3200 kJ/kg for drying and firing together. ASSUMED interpretation is natural gas input on a lower heating value basis per gross fired kg. Allocate 500 kJ/kg to drying using the separate fireclay dryer in B Table 2.10 (2.1 t/h), ASSUMED on the same basis. Heat recovery and the actual metering basis are OPEN.

*Calculated* per accepted tonne, dryer gas = 500 × 1050 / 10⁶ = 0.525 GJ and kiln gas = (3200 − 500) × 1050 / 10⁶ = 2.835 GJ. Total = 3.360 GJ. Fuel CO₂ alone = 3.360 × (56 100 / 1000) = 188.5 kg using I Table 2.3 in kg/TJ. Exclude upstream gas and electricity emissions from this stack result.

Carry forward L's ASSUMED site electricity of 123.8 kWh per accepted tonne. B Table 3.17 (p. 111) reports magnesia-brick preparation at 0.35–0.50 MJ/kg, mixing at 0.045–0.070 MJ/kg and shaping at 0.13–0.20 MJ/kg. *Calculated* sum = 0.525–0.770 MJ/kg, equivalent to 146–214 kWh/t (× 1000 / 3.6). Even the lower bound exceeds the site placeholder, but the brick class differs and the table does not specify the energy carrier. Metered fireclay electricity by step remains OPEN.

### Kiln stack screening ranges

B Table 3.15 (p. 110) reports concentrations for non-basic refractory kilns. For the fireclay tunnel kiln in B Table 2.11, *calculated* exhaust volume = 10 000–15 000 m³/h divided by 4 t/h = 2500–3750 m³/t, ASSUMED per gross fired tonne. The tables do not describe a matched kiln or give a common reference O₂ or temperature basis. Treat these estimates as screening ranges only.

Multiply the low and high concentrations by the corresponding volume endpoints and divide by 10⁶ to obtain kg per gross tonne. Multiply unrounded results by 1050 / 1000 for the accepted product.

| Pollutant | Non-basic kilns (mg/m³) | Calculated kg/gross t | Calculated kg/accepted t |
| --- | ---: | ---: | ---: |
| Dust | 44–113 | 0.110–0.424 | 0.116–0.445 |
| SO₂ | 260–490 | 0.650–1.838 | 0.683–1.929 |
| NOₓ | 25–200 | 0.0625–0.750 | 0.0656–0.788 |
| HF | 0.4–2.5 | 0.00100–0.00938 | 0.00105–0.00984 |

Handling dust remains OPEN. Neglecting dust in the body balance gives no emission factor (see B Fig. 2.17 for release points).

## Comparison and qualification gaps

L's global screening activity uses the 2003 refractory sector average of 5.57 GJ/t with an assumed fuel share of 92% (L, heat input). *Calculated* by multiplying its per-kg exchanges by 1000, it represents 1200 kg clay, 5.1244 GJ gas, 123.778 kWh electricity and 60 t·km haulage per tonne. This screen instead needs 740 + 300 = 1040 kg fresh dry solids and 5.1244 − 3.360 = 1.7644 GJ less gas. Different scopes, energy conventions and product mixes preclude interpreting that difference as a measured saving.

Before building an entry, obtain a matched line and grade with:

- supplier assays, moisture, carbonate and ignition tests, grain fractions, binder recipe and upstream chamotte production data to replace the single clay exchange
- press cycle and pressure, dryer outlet moisture, kiln loading and temperature history, throughput, acceptance tests, reject records and permitted return fraction
- metered fuel with calorific basis, recovered heat and unit electricity reconciled to accepted production
- dust collection and disposal records, feed fluorine and sulphur, stack flows and concentrations with oxygen and moisture reference conditions.

## Source register

- **B** — European Commission, [Ceramic Manufacturing Industry BREF](https://www.umweltbundesamt.de/system/files/medien/367/dokumente/bvt-merkblatt_keramikindustrie_2007_de.pdf), August 2007, UBA-hosted edition, §2.3.3, pp. 49–54 and §3.3.3, pp. 109–112. Process and equipment examples, kiln emissions, step energies and brick mass flows.
- **F** — Firebird New Material Technology, [Fireclay Refractory Brick](https://www.firebirdref.com/wp-content/uploads/2024/07/Fireclay-Refractory-Brick-1.pdf), undated online sheet, p. 2, hot-blast-stove grades. Manufacturer reference properties only.
- **I** — IPCC, [2006 Guidelines, Vol. 2, Stationary Combustion](https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/2_Volume2/V2_2_Ch2_Stationary_Combustion.pdf), Table 2.3, natural gas. Default combustion factor only.
- **L** — Repository [building-products.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/building-products.yaml), working revision for #1154, `refractory-bricks` inputs, CC BY 4.0.

For B, F and I, no redistribution licence is assumed. Only attributed facts are used in original analysis. Third-party text, tables and figures remain with their rights holders.
