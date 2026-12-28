# Expanded perlite and exfoliated vermiculite

P3 discovery brief for [#1693](https://github.com/ChemE-as-Code/process-library/issues/1693) under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). `expanded-perlite-vermiculite` remains an uncommitted candidate ID. Calculation maturity and review are **not assessed**. No approved design, process entry or dataset.

## Route decision and overlap

Select **vertical co-current, direct-fired perlite expansion** for loose-fill insulation. Rapid heating softens hydrated glass while water flashes and inflates the grains in all directions. Co-current transport lets the light grains leave quickly for cyclone recovery. The horizontal counter-current rotary alternative exposes moving grains to progressively hotter gas and needs a separate residence-time and attrition estimate. The issue identifies vertical units as more common. EPA provides a perlite fuel benchmark across plants, without isolating this configuration.

Keep **exfoliated vermiculite** as a separate variant. Ship graded concentrate to a plant near the user to avoid hauling bulky expanded flakes. Upstream screening, jigging and air classification liberate and sort flakes. Steam separates layers along one axis. Compare rotary, cascade, vibrating-tray and injection-tray heating (issue leads) with EPA's vertical flash route. Flake thickness, heating rate and prompt discharge matter for exfoliation. Share feeding, gas firing, pneumatic classification and dust collection concepts, but obtain separate yield and energy data. Exclude pumice and basalt.

Checked `coverage.yaml`, the chemical registry and process catalog. Neither route has a listed supplier of graded feed or an expansion process. [Diatomite #1528](1528-diatomite.md) targets filter aid by flux calcination. Its classification and fabric filtration are relevant here. [asu-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/asu-1/DESIGN.md) uses perlite as cold-box and tank insulation, an equipment material outside the process feed balance. Issue scopes from #1693 place mica #756 and clay #780 upstream as beneficiation neighbours and insulation #1048 and refractories #1154 downstream. Live issue status and other possible duplicates remain unchecked.

## Proposed battery limits

All choices and numerical inputs below are **ASSUMED** unless attributed or calculated. Use a US expansion plant delivering 1 t/h of dry, uncoated, graded loose fill at 25 °C and loose bulk density 80 kg/m³ (calculated 12.5 m³/h). Product sieve limits, water absorption, closed/open cell ratio and allowable dense carryover need buyer tests.

Mining, crushing, drying and ore grading occur upstream. Receive free-flowing graded crude at 25 °C, meter directly without preheating, expand near atmospheric pressure, reject dense grains, recover product by cyclone, cool indirectly and screen to the bulk bin. Cool exhaust before fabric filtration and induced draft to stack. Rejects leave separately without recycle or sales credit. Exclude milling, silane or silicone treatment, packaging, transport and use. Fuel and dry air enter at ambient conditions. Electricity for drives and fans and indirect cooling duty require metering. No imported steam.

## Mass and water check

Per tonne of bin product, in kg. Use 1,100 kg ore containing 11 kg free moisture and 29 kg releasable bound water (1.00% and calculated 2.64% as received). Release both completely, including from dense grains. Model remaining glass and inclusions as inert.

| Stream | kg | Basis |
|---|---:|---|
| Graded crude in | 1,100 | 1,060 dry mineral plus 40 water |
| Natural gas in | 60 | Pure methane surrogate |
| Combustion and transport air in | 1,800 | 23.2 mass % oxygen, rest nitrogen |
| Expanded grade out | 1,000 | Basis |
| Unexpanded reject out | 30 | Calculated 2.83% of dry feed |
| Screen fines out | 20 | Separate from filter catch |
| Filter dust out | 9.9 | Collected |
| Stack particulate out | 0.1 | Illustrative slip only |
| Wet stack gas out | 1,900 | Calculated, excludes particulate |

Complete combustion CH₄ + 2 O₂ → CO₂ + 2 H₂O, with rounded molecular masses 16, 32, 44 and 18 kg/kmol respectively. Calculated fuel carbon = 60 × 12/16 = 45 kg C, hence **165 kg combustion CO₂/t**. Oxygen remaining = 417.6 − 240 = 177.6 kg. Add 1,382.4 kg nitrogen and 175 kg vapour to the oxygen and CO₂. Water closure = 11 + 29 + 60 × 36/16 − 175 = 0 kg. Total closure = 2,960 − (1,060 + 1,900) = 0 kg. Both residuals are zero before rounding. Trace pollutants omitted.

## Heat check

Furnace envelope before cooling, relative to 25 °C, no heat recovery. Methane lower heating value 50 MJ/kg gives 3,000 MJ/t. Calculated loads in MJ/t follow from assumed mean heat capacities in kJ/(kg K).

- Mineral sensible heat to 900 °C (within EPA's 760–980 °C ore range) = 1,060 × 0.90 × 875 / 1,000 = 834.75.
- Ore water release and heating to exhaust conditions = 40 × 4.0 MJ/kg = 160, a lumped evaporation, desorption and superheat allowance.
- Exhaust loss at 800 °C = 1,860 × 1.20 × 775 / 1,000 = 1,729.8. Includes combustion vapour on the lower heating value basis. Ore vapour is counted separately.
- Wall loss allowance = 275. Total = 2,999.55, leaving 0.45 MJ/t unallocated. Downstream cooling rejects sensible heat already counted here.

EPA §11.30.1 reports 2,800–8,960 kJ/kg product, equivalent to 2.80–8.96 GJ/t. The trial 3.00 GJ/t is 0.20 above the low end and 5.96 below the high end. Heating value convention and grade mix are unresolved. Arithmetic closure cannot validate the assumed firing rate. Air entrainment and exhaust temperature dominate the uncertainty.

## Risks, missing data and next step

Enclose transfers and extract dust locally. Test ore and airborne dust for respirable crystalline silica separately from total glass silica. Require mine-specific asbestos screening before considering vermiculite. Check burner safeguards, hot surfaces, filter inlet temperature and stack PM, CO and NOx. Obtain exposure and stack measurements before specifying controls.

The weakest solids estimates are bound-water release, dense rejection and filter slip. Obtain paired ore assays, sieve curves, residual moisture, yield and density tests alongside fuel composition, metered flow, stack oxygen, temperatures and heat losses. For simulation use solid enthalpy curves and ideal gas combustion products. Measure softening, water loss and expansion versus particle temperature and residence time, classifier splits and pressure drops. Check refractory compatibility and abrasive wear. No catalyst or liquid equilibrium step is proposed.

**One next deliverable:** a perlite-only block flow diagram showing the measurement points above. Brief acceptance, Project fields and any further progression remain with maintainers. No automatic 3D work.

## Evidence and reuse

Public sources consulted for facts only. No reproduction rights assumed.

- US EPA, AP-42, [Perlite Processing](https://www3.epa.gov/ttn/chief/ap42/ch11/final/c11s30.pdf), July 1993, reformatted January 1995. Read §§11.30.1–2, pp. 11.30-1 to 11.30-3 for preparation, furnace conditions, fuel and dust controls.
- US EPA, AP-42, [Vermiculite Processing](https://www.epa.gov/sites/default/files/2020-10/documents/c11s28.pdf), November 1995. Read §11.28.1, p. 11.28-1 on mine preparation and exfoliation.
- [OSHA silica overview](https://www.osha.gov/silica-crystalline) and [EPA vermiculite insulation advisory](https://www.epa.gov/asbestos/protect-your-family-asbestos-contaminated-vermiculite-insulation), online summaries consulted for exposure and contamination hazards only. Neither establishes this feed's composition.
- [Ullmann's Silicates](https://doi.org/10.1002/14356007.a23_661), original edition, §2.9 pp. 546–550 and §2.10 pp. 550–552 per #1693. Issue lead only, chapter unread. Furnace alternatives and application context follow the issue description.
