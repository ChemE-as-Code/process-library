# Calcium nitrate from limestone and nitric acid

**First model proposed for [#1654](https://github.com/ChemE-as-Code/process-library/issues/1654)** — dissolve limestone and recover calcium nitrate tetrahydrate (CNTH). This isolates a saleable chemical form without allocating phosphate fertiliser production or specifying an ammonium nitrate blend. No process ID is reserved. Maturity and review are unassessed. Grade and scale await agreement.

## Routes and overlap

- **Direct route.** A continuous limestone bed contacted with aqueous nitric acid gives hot nitrate liquor and CO2. Reference 1 describes operation at or above 40 °C and evaporation followed by cooling for an ammonium nitrate (AN) containing flake product. Use only its dissolution precedent. For pure CNTH, propose clarification, vacuum evaporation, cooling crystallisation, centrifugation and mother liquor return (**ASSUMED**). Ammonia trimming of excess acid would form AN and change the specification. Reserve double-salt granulation for a separate fertiliser case.
- **Nitrophosphate by-product.** Phosphate rock in roughly 60 wt% nitric acid at 60–70 °C gives a mixed acid liquor. Remove sand and cool to 0–20 °C to separate CNTH crystals (2, 3). The acid side, including crystal recovery, is outside this brief. One outlet is conversion to AN and lime, Ca(NO3)2 + (NH4)2CO3 → 2 NH4NO3 + CaCO3, with hydration water joining the liquor. Crediting both conversion and merchant production for the same cake would double count calcium.
- **Industrial merchant calcium nitrate (CN).** Plants melt the separated CNTH, neutralise residual acids with gaseous NH3, evaporate the AN-containing melt from 60% to 85%, then pan-granulate or prill it (2, 8). The deferred double-salt fertiliser grade targets 15.5 wt% N (8). Reference 1 cites a 5:1 molar ratio of Ca(NO3)2 to NH4NO3 in the melt. This route requires residual acid and phosphate assays, co-product allocation and control of AN content. The first model instead isolates AN-free CNTH from a standalone limestone feed.
- **Tail gas.** Treat lime-milk absorption of nitric plant NOx as abatement (5). Mixed nitrate/nitrite liquor has no demonstrated product specification here.

The local `coverage.yaml` and process records (3) show no dedicated merchant CNTH route. `npk-fertilizers-1` already covers the by-product sequence through conversion ([#617](https://github.com/ChemE-as-Code/process-library/issues/617)). Reuse its separation concepts, subject to different liquor equilibria. The calcium-ammonium-nitrate variant of `ammonium-nitrate-1` ([#609](https://github.com/ChemE-as-Code/process-library/issues/609)) granulates AN with limestone filler, about 27% N. That leaves carbonate in the fertiliser and differs from a calcium nitrate double salt. `nitric-acid-1` supplies the upstream acid grade. `lime-1` covers calcination for an alternative CaO feed, moving carbonate CO2 upstream. Neither supplier performs the selected dissolution. Issue comparison uses the links and scope in #1654 and local records.

## Proposed basis and battery limits

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t solid Ca(NO3)2·4H2O, no free moisture or AN, 11.86 wt% N by formula | **ASSUMED** ideal grade |
| Capacity | Unset pending market and crystalliser data. EFMA gives 1,000 t/d CN at 15.5% N. Unit examples span 40–100 t/h CN (EFMA 40, BREF 50 and 100) | 2, 8, fertiliser scales only |
| Operating hours | Unset, steady-state net flows only | **ASSUMED** |
| Geography | European reference context, site unspecified | **ASSUMED** |
| Limestone analysis | Dry solid, 100 wt% CaCO3 for closure only | **ASSUMED** |
| Acid | Aqueous 60 wt% HNO3 at gate | 3 |
| Boundary | Received feeds through separated crystals, vent, residues and evaporator condensate. Exclude quarry, acid manufacture, packaging, distribution and use | **ASSUMED** |

## Ideal balance per tonne

CaCO3 + 2 HNO3 → Ca(NO3)2 + CO2 + H2O (1). Crystallisation binds four waters per formula unit. **ASSUMED** complete overall reaction and recovery, no entrainment, purge, wash addition or vent moisture. No catalyst. Rounded atomic masses used for arithmetic (**ASSUMED**, kg/kmol) are Ca 40.08, C 12.01, N 14.01, H 1.008 and O 16.

With n = 1000 / 236.164 kmol CNTH, all masses below are kg per tonne.

| Stream or component | Calculation | kg |
| --- | --- | ---: |
| Limestone in | 100.09 n | 423.816 |
| Acid solution in | 126.036 n / 0.60 | 889.467 |
| Water in acid | 84.024 n | 355.787 |
| Reaction water | 18.016 n | 76.286 |
| Water in crystals | 72.064 n | 305.144 |
| Net evaporated water | (84.024 + 18.016 − 72.064) n | 126.929 |
| Carbonate CO2 out | 44.01 n | 186.354 |
| Crystals out | 236.164 n, including 28.02 n nitrogen | 1000.000 |

Residual = 423.816 + 889.467 − 1000.000 − 186.354 − 126.929 = **0.000 kg (0.000% of input)** at displayed precision. Internal water terms are counted only within their parent streams. Closure checks stoichiometry alone.

## Evidence needed before simulation

**Candidate dissolution benchmark (1).** Example 2 feeds 537 kg/h limestone and 900 L/h of 55 wt% HNO3 and reports 966 L/h liquor at 959 kg Ca(NO3)2/m³. After neutralisation, the process removes Fe and Al by hypochlorite oxidation and precipitation at pH 7.5 followed by flocculation, filter pressing and candle filtration.

Check calcium closure before fitting the model. The reported 0.966 × 959 = 926.4 kg/h Ca(NO3)2 exceeds the pure limestone limit of 537 × 164.10 / 100.09 = 880.4 kg/h by about 5.2%. Example 1 feeds 292 kg/h limestone and 500 L/h of 53 wt% HNO3. Its 537 L/h at 916 kg Ca(NO3)2/m³ gives 491.9 kg/h against 478.7 kg/h theoretical, about 2.7% high. Both liquor measurements precede neutralisation. Use them as approximate concentration checks pending reconciliation.

**Separation benchmark.** In the phosphate case in reference 7, staged cooling with seeding gave a slurry near 5 °C and filtered crystals of 1.3–1.4 mm. This provides a check on particle size for a future phosphate model. The direct route lacks the phosphoric acid in that liquor, so its saturation temperature and attainable crystal size remain open.

**Sensitivity to acid strength.** For acid mass fraction w, net evaporation on the ideal basis is n × [126.036 × (1/w − 1) − 54.048] kg. At w = 126.036 / (126.036 + 54.048) ≈ 0.700 the acid contributes exactly the three additional waters needed per formula unit. Stronger acid would require make-up water under these assumptions. The result gives no steam duty without a heat balance.

The weakest estimates are evaporation and crystal recovery. Obtain moisture, MgCO3, iron and insolubles assays. Magnesium carbonate also consumes two HNO3 per mole and releases CO2, leaving soluble magnesium nitrate to accumulate. Measure acid slip, per-pass conversion, bed residence time and pressure drop. Establish filtration losses, wash demand, purge to nitrate treatment and crystal moisture against a buyer specification.

Test an electrolyte activity model such as electrolyte NRTL (**ASSUMED** starting point) against measured boiling elevations and hydrate solubilities before choosing vacuum pressure, cooling endpoint or recycle split. Verify liquor concentration at the proposed 60 wt% acid strength and obtain plant measurements of crystal yield and condensate quality. Reference 1 reports a 43–50 °C melting range for crystalline calcium nitrate. Allow a margin below the onset of melting during any crystal drying and storage. No open specific evaporation duty or granulation fuel figure for these products was identified in the reviewed sources. Granulation is excluded. Quantify steam, cooling or refrigeration, vacuum and pump power separately. The integrated NPK utility totals in 2 cannot benchmark this train.

Screen for oxidiser contact with combustibles, hygroscopic uptake and caking, and NOx from thermal decomposition (4, 6). Assess acid mist and NOx in the CO2 vent before sizing scrubbing. Verify corrosion resistance against actual hot acid and chloride levels before selecting materials.

**Next deliverable** — a block flow diagram with liquor return, purge and vent treatment, checked against a measured CNTH crystallisation case. Review the grade and boundary before a balanced PFD or inventory. No 3D work proposed.

## Source register

1. [PL200842B1, Method for the manufacture of calcium nitrate](https://patents.google.com/patent/PL200842B1/en), description, preferred embodiment at the limestone reaction equation, Examples 1–2 and claim 1. Open machine translation consulted. Process facts only, no patent licence inferred.
2. European Commission, [LVIC-AAF BREF](https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/lvic_aaf.pdf), August 2007, §§7.2.2.1 and 7.2.7, Tables 7.3–7.4. These sections and tables were consulted through SRC-1 in 3. Read §7.4.8 and Table 7.10, pp. 310–311, directly in the [December 2006 final text hosted by VITO](https://emis.vito.be/sites/emis.vito.be/files/pages/migrated/bref_lvic.pdf#page=338). Attributed facts only.
3. [Library coverage](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml), entries for the four processes above, [NPK design](https://github.com/ChemE-as-Code/process-library/blob/main/processes/npk-fertilizers-1/DESIGN.md) source register SRC-1 and SRC-2, and [nitric acid design](https://github.com/ChemE-as-Code/process-library/blob/main/processes/nitric-acid-1/DESIGN.md) D-002. Local records read, CC BY 4.0 design data. Model choices only.
4. ILO/WHO, [ICSC 1037](https://inchem.org/documents/icsc/icsc/eics1037.htm), August 2003, Physical & Chemical Information and Notes on hydrates. Open card read, rights reserved, hazard facts only.
5. [Nitrates and Nitrites, Ullmann’s Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a17_265), original edition, §3, pp. 161–165. Read reported in #1654, article not independently accessed. Route pointer only, no numerical inputs or reproduced material.
6. NOAA, [CAMEO Chemicals, Calcium nitrate](https://cameochemicals.noaa.gov/report?key=CH2785), Fire Hazard and Reactivity Profile. Open report read, hazard facts only.
7. [CA1244627A, Process for separating off calcium nitrate tetrahydrate by crystallization](https://patents.google.com/patent/CA1244627A/en), Example IX, final filtration. Open patent example read, experimental facts only, no patent licence inferred.
8. EFMA, [Booklet 7, Production of NPK Fertilizers by the Nitrophosphate Route](https://www.fertilizerseurope.com/wp-content/uploads/2019/08/Booklet_7_final.pdf), 2000, §1 (reference capacity and nitrogen grade) and §2.2.6, pp. 16–18 (CN production and unit scales). Open booklet read, facts only.
