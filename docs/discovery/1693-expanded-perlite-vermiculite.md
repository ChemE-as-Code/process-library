# Expanded perlite and exfoliated vermiculite

P3 discovery brief for [#1693](https://github.com/ChemE-as-Code/process-library/issues/1693) under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). `expanded-perlite-vermiculite` remains an uncommitted candidate ID. Calculation maturity and review are **not assessed**. No approved design, process entry or dataset.

## Route decision and overlap

Select **vertical co-current, direct-fired perlite expansion** for loose-fill insulation. Rapid heating softens hydrated glass while water flashes and inflates the grains in all directions. Co-current transport lets the light grains leave quickly for cyclone recovery. The horizontal counter-current rotary alternative exposes moving grains to progressively hotter gas and needs a separate residence-time and attrition estimate. The issue identifies vertical units as more common. EPA provides a perlite fuel benchmark across plants, without isolating this configuration.

Keep **exfoliated vermiculite** as a separate variant. Ship graded concentrate to a plant near the user to avoid hauling bulky expanded flakes. Upstream screening, jigging and air classification liberate and sort flakes. Steam separates layers along one axis. Compare rotary, cascade, vibrating-tray and injection-tray heating (issue leads) with EPA's vertical flash route. Flake thickness, heating rate and prompt discharge matter for exfoliation. Share feeding, gas firing, pneumatic classification and dust collection concepts, but obtain separate yield and energy data. Exclude pumice and basalt.

Checked `coverage.yaml`, the chemical registry and process catalog. Neither route has a listed supplier of graded feed or an expansion process. [Diatomite #1528](1528-diatomite.md) targets filter aid by flux calcination. Its classification and fabric filtration are relevant here. [asu-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/asu-1/DESIGN.md) uses perlite as cold-box and tank insulation, an equipment material outside the process feed balance. Issue scopes from #1693 place mica #756 and clay #780 upstream as beneficiation neighbours and insulation #1048 and refractories #1154 downstream. Live issue status and other possible duplicates remain unchecked.

## Proposed battery limits

All choices and numerical inputs below are **ASSUMED** unless attributed or calculated. Use a US expansion plant delivering 1 t/h of dry, uncoated, graded loose fill at 25 °C and loose bulk density 80 kg/m³ (calculated 12.5 m³/h). Product sieve limits, water absorption, closed/open cell ratio and allowable dense carryover need buyer tests.

AP-42 §11.30.1 describes optional ore preheating to about 430 °C to reduce fines. Omit it because preheater duty and the change in fines yield are unknown for this ore.

Mining, crushing, drying and ore grading occur upstream. Receive free-flowing graded crude at 25 °C, meter directly without preheating, expand near atmospheric pressure, reject dense grains, recover product by cyclone, cool indirectly and screen to the bulk bin. Cool exhaust before fabric filtration and induced draft to stack. Rejects leave separately without recycle or sales credit. Exclude milling, silane or silicone treatment, packaging, transport and use. Fuel and dry air enter at ambient conditions. Electricity for drives and fans and indirect cooling duty require metering. No imported steam.

## Mass and water check

Per tonne of bin product, in kg. Use 1,100 kg ore containing 11 kg free moisture and 29 kg releasable bound water (1.00% and calculated 2.64% as received). Release both completely, including from dense grains. Model remaining glass and inclusions as inert.

| Stream | kg | Basis |
|---|---:|---|
| Graded crude in | 1,100 | 1,060 dry mineral plus 40 water |
| Natural gas in | 150 | Pure methane surrogate |
| Combustion and transport air in | 5,772 | 23.2 mass % oxygen, rest nitrogen |
| Expanded grade out | 1,000 | Basis |
| Unexpanded reject out | 30 | Calculated 2.83% of dry feed |
| Screen fines out | 20 | Separate from filter catch |
| Filter dust out | 9.9 | Collected |
| Stack particulate out | 0.1 | Illustrative slip only |
| Wet stack gas out | 5,962 | Calculated, excludes particulate |

Complete combustion CH₄ + 2 O₂ → CO₂ + 2 H₂O, with rounded molecular masses 16, 32, 44 and 18 kg/kmol respectively. Fuel carbon = 150 × 12/16 = 112.5 kg C, hence **412.5 kg combustion CO₂/t**. Oxygen remaining = 1,339.104 − 600 = 739.104 kg. Add 4,432.896 kg nitrogen and 377.5 kg vapour to the oxygen and CO₂. Water closure = 11 + 29 + 150 × 36/16 − 377.5 = 0 kg. Total closure = 7,022 − (1,060 + 5,962) = 0 kg. Both residuals are 0%. Trace pollutants omitted.

## Heat check

EPA §11.30.1 reports 2,800–8,960 kJ/kg product (2.80–8.96 GJ/t). [AP-42 Table 11.30-1, p. 11.30-4](https://www.epa.gov/sites/default/files/2020-10/documents/c11s30.pdf#page=4) gives 420 kg CO₂/Mg expanded perlite for the expansion furnace (rating D). As methane this implies 420 × 16/44 ≈ 153 kg/t or 7.64 GJ/t at an assumed lower heating value of 50 MJ/kg. Use a round 150 kg/t (7.50 GJ/t) near that benchmark because there is no plant evidence for low-end firing. Calculated CO₂ is 7.5 kg/t (1.8%) below the factor by construction. The factor provides no independent validation. EPA heating value convention and grade mix remain unresolved.

Use a furnace envelope before cooling, relative to 25 °C, without heat recovery. Assume gas and solids approach a common 900 °C outlet as a limiting case for co-current heating. Hotter exhaust would raise duty at fixed flow. Calculated loads in MJ/t use assumed mean heat capacities in kJ/(kg K).

- Mineral sensible heat to 900 °C (within EPA's 760–980 °C ore range) = 1,060 × 0.90 × 875 / 1,000 = 834.75.
- Ore water from liquid at 25 °C to steam at 900 °C ≈ 40 × 4.30 = 172. Allow 0.314 MJ/kg for liquid heating to 100 °C, 2.26 for vaporization and 1.726 for superheat. Exclude additional bound-water desorption energy pending measurements.
- Wall loss allowance = 275.
- Remaining heat for exhaust = 7,500 − 834.75 − 172 − 275 = 6,218.25. At 1.20 × 875 / 1,000 = 1.05 MJ/kg this implies about 5,922 kg gas including combustion vapour on the lower heating value basis. Subtract 150 kg methane to infer 5,772 kg combined combustion and transport air. Ore vapour is counted separately.
- Exhaust sensible heat = 5,922 × 1.05 = 6,218.10. Total = 7,499.85, leaving 0.15 MJ/t from flow rounding. Downstream cooling rejects sensible heat already counted here.

The inferred air flow is about 2.23 times stoichiometric (600/0.232 kg/t required). Verify entrainment and stack oxygen before using this flow for sizing.

## Risks, missing data and next step

Table 11.30-1 gives 0.15 kg filterable PM/Mg expanded perlite for a cyclone and baghouse. Assumed stack slip of 0.10 kg/t is 0.05 kg/t (33%) lower and needs stack testing. AP-42 §11.30.2 describes NOx from perlite expansion as generally negligible.

Enclose transfers and extract dust locally. Test ore and airborne dust for respirable crystalline silica separately from total glass silica. Require mine-specific asbestos screening before considering vermiculite. Check burner safeguards, hot surfaces, filter inlet temperature and stack PM, CO and NOx. Obtain exposure and stack measurements before specifying controls.

The weakest solids estimates are bound-water release, dense rejection and filter slip. Obtain paired ore assays, sieve curves, residual moisture, yield and density tests alongside fuel composition, metered flow, stack oxygen, temperatures and heat losses. For simulation use solid enthalpy curves and ideal gas combustion products. Measure softening, water loss and expansion versus particle temperature and residence time, classifier splits and pressure drops. Check refractory compatibility and abrasive wear. No catalyst or liquid equilibrium step is proposed.

**One next deliverable:** a perlite-only block flow diagram showing the measurement points above. Brief acceptance, Project fields and any further progression remain with maintainers. No automatic 3D work.

## Evidence and reuse

Public sources consulted for facts only. No reproduction rights assumed.

- US EPA, AP-42, [Perlite Processing](https://www3.epa.gov/ttn/chief/ap42/ch11/final/c11s30.pdf), July 1993, reformatted January 1995. Read §§11.30.1–2, pp. 11.30-1 to 11.30-4 for preparation, furnace conditions, fuel, dust controls and emission factors.
- US EPA, AP-42, [Vermiculite Processing](https://www.epa.gov/sites/default/files/2020-10/documents/c11s28.pdf), November 1995. Read §11.28.1, p. 11.28-1 on mine preparation and exfoliation.
- [OSHA silica overview](https://www.osha.gov/silica-crystalline) and [EPA vermiculite insulation advisory](https://www.epa.gov/asbestos/protect-your-family-asbestos-contaminated-vermiculite-insulation), online summaries consulted for exposure and contamination hazards only. Neither establishes this feed's composition.
- [Ullmann's Silicates](https://doi.org/10.1002/14356007.a23_661), original edition, §2.9 pp. 546–550 and §2.10 pp. 550–552 per #1693. Issue lead only, chapter unread. Furnace alternatives and application context follow the issue description.
