# Refractory bricks

[Issue #1154](https://github.com/ChemE-as-Code/process-library/issues/1154) · P3 · Unreviewed. Calculation maturity is not assessed.

## Reference product and route selection

Use **1 t of accepted, cooled fireclay brick** at final factory inspection, before packaging. Target a hot-blast-stove brick like Firebird RN-42, nominally 42 mass % Al₂O₃ with reference bulk density 2.00–2.20 g/cm³ (F, p. 2). These are commercial benchmarks. The example kiln has no verified link to that grade or supplier.

Fireclay directly tests the library's clay proxy and has a class-specific energy observation. The alternatives need different purchased grains or bonding chemistry. The following industrial examples come from B, §§2.3.3.1–5, Tables 2.10–2.11 and §2.3.3.7. Throughputs refer to equipment, not annual sales or matched lines. Pressing is the selected forming option for each fired variant.

- **Fireclay.** Blend crushed chamotte with plastic clay, hydraulically press and dry. The firing range is 1250–1500 °C. The tunnel example processes 4 t/h at 1260 °C.
- **Magnesia.** Grade sintered magnesia, mix with binder, press and dry. The general range is 1400–1800 °C. The reported tunnel examples reach 1760–1850 °C at 2–8 t/h, extending above that general range. Dead burning belongs with [magnesium compounds](1074-magnesium-compounds.md).
- **High alumina.** Press a graded bauxite or alumina body with binder and fire at 1500–1800 °C. A high-alumina dryer handles 3.5 t/h. Matched kiln capacity is OPEN.
- **Magnesia-carbon.** ASSUMED variant with magnesia, graphite and resin. For carbon bonds generally, B describes hot pressing with binder and either hardening around 150–220 °C or air-excluded tempering at 320–550 °C. A specific MgO-C schedule and demonstrated throughput are OPEN.

## Factory boundary and material screen

Receive dry purchased chamotte and clay. Crush and screen grain, weigh fractions, mix with clay binder and water, press, dry, tunnel-fire and cool. Inspect dimensions and cracks, segregate off-grade material and crush clean fired rejects back into the grain batch. Chamotte calcination, inbound freight, installation, service and spent lining recovery lie outside. [#781](https://github.com/ChemE-as-Code/process-library/issues/781) shares preparation and kiln operations for construction ceramics. Its product specifications and fuel rates do not establish refractory performance.

All quantities below are kg per functional unit. This is an ASSUMED steady-state test recipe to expose yield sensitivity. No plant recipe or measured yield was found in the cited examples.

- ASSUMED fresh chamotte 740, dry plastic clay 300 (also the binder), separate additives zero, added water 50 and internal fired returns 40. *Calculated* press feed = 740 + 300 + 50 + 40 = 1130.
- ASSUMED all added water evaporates during drying. Dry clay loss on ignition is ASSUMED 10% as bound water, with inert chamotte and returns. *Calculated* kiln loss = 300 × 0.10 = 30 and gross fired output = 1130 − 50 − 30 = 1050. Carbonate CO₂ is zero only under the ASSUMED carbonate-free feed. If assays show carbonate, partition measured ignition loss before assigning CO₂.
- ASSUMED inspection rejects 50, of which 40 return and 10 leave as scrap. Green losses and net dust loss are neglected for closure. *Calculated* external residual = (740 + 300 + 50) − (1000 + 10 + 50 + 30) = 0. This body balance excludes combustion air and gases. Oxide closure against the target remains OPEN.

## Utilities and direct emissions

B Table 2.11 gives 3200 kJ/kg for drying and firing together. ASSUMED interpretation is natural gas input on a lower heating value basis per gross fired kg. Allocate 500 kJ/kg to drying using the separate fireclay dryer in B Table 2.10 (2.1 t/h), ASSUMED on the same basis. Heat recovery and the actual metering basis are OPEN.

*Calculated* per accepted tonne, dryer gas = 500 × 1050 / 10⁶ = 0.525 GJ and kiln gas = (3200 − 500) × 1050 / 10⁶ = 2.835 GJ. Total = 3.360 GJ. Fuel CO₂ alone = 3.360 × (56 100 / 1000) = 188.5 kg using I Table 2.3 in kg/TJ. Exclude upstream gas and electricity emissions from this stack result.

Carry forward L's ASSUMED site electricity as a placeholder per accepted tonne. Separate kiln drives, dryer fans and preparation loads are OPEN. B Fig. 2.17 identifies relevant releases. Dust from handling and stacks, fluoride as HF, SO₂ and NOₓ are each OPEN in kg per accepted tonne. Neglecting dust in the screen gives no emission factor.

## Comparison and qualification gaps

L's global screening activity uses the 2003 refractory sector average of 5.57 GJ/t with an assumed fuel share of 92% (L, heat input). *Calculated* by multiplying its per-kg exchanges by 1000, it represents 1200 kg clay, 5.1244 GJ gas, 123.778 kWh electricity and 60 t·km haulage per tonne. This screen instead needs 740 + 300 = 1040 kg fresh dry solids and 5.1244 − 3.360 = 1.7644 GJ less gas. Different scopes, energy conventions and product mixes preclude interpreting that difference as a measured saving.

Before building an entry, obtain a matched line and grade with:

- supplier assays, moisture, carbonate and ignition tests, grain fractions, binder recipe and upstream chamotte production data to replace the single clay exchange
- press cycle and pressure, dryer outlet moisture, kiln loading and temperature history, throughput, acceptance tests, reject records and permitted return fraction
- metered fuel with calorific basis, recovered heat and unit electricity reconciled to accepted production
- dust collection and disposal records, feed fluorine and sulphur, stack flows and concentrations with oxygen and moisture reference conditions.

## Source register

- **B** — European Commission, [Ceramic Manufacturing Industry BREF](https://www.umweltbundesamt.de/system/files/medien/367/dokumente/bvt-merkblatt_keramikindustrie_2007_de.pdf), August 2007, UBA-hosted edition, §2.3.3, pp. 49–54. Process facts and equipment examples only.
- **F** — Firebird New Material Technology, [Fireclay Refractory Brick](https://www.firebirdref.com/wp-content/uploads/2024/07/Fireclay-Refractory-Brick-1.pdf), undated online sheet, p. 2, hot-blast-stove grades. Manufacturer reference properties only.
- **I** — IPCC, [2006 Guidelines, Vol. 2, Stationary Combustion](https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/2_Volume2/V2_2_Ch2_Stationary_Combustion.pdf), Table 2.3, natural gas. Default combustion factor only.
- **L** — Repository [building-products.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/building-products.yaml), working revision for #1154, `refractory-bricks` inputs, CC BY 4.0.

For B, F and I, no redistribution licence is assumed. Only attributed facts are used in original analysis. Third-party text, tables and figures remain with their rights holders.
