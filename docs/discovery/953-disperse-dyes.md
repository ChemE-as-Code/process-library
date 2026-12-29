# Disperse dyes — C.I. Disperse Red 1

Discovery brief for [#953](https://github.com/ChemE-as-Code/process-library/issues/953), tracker #174. P3, deployment unverified, no ID reserved. [#1662](1662-nitro-nitroso-dyes.md) keeps Disperse Yellow 42. This case covers a monoazo red for polyester [2], **C.I. 11110, CAS 2872-52-8** [1–3]. Aldrich 344206 is a saleable 95% dye-content grade [3]. The **dry crude dye** below is an intermediate. Neither that assay nor a finished textile dispersion is demonstrated at the outlet.

## Evidence and boundary

- Aqueous hydrochloric acid route [1]. Laboratory beaker preparation yielding 6.7 g dried cake. Pilot and commercial scale OPEN.
- Toluene and dodecylbenzenesulfonic acid route [2]. Laboratory patent example with 13.8 g of 4-nitroaniline. A sample of the reaction mixture dyes polyester, but isolated yield and larger scale are OPEN.

Select the aqueous case because it weighs an isolated product. From purchased feeds, diazotize 4-nitroaniline with sodium nitrite in HCl at or below 10 °C and quench excess nitrite with sulfamic acid. Couple into acidified N-ethyl-N-(2-hydroxyethyl)aniline with ice and Tamol NNOK at 10–15 °C. Follow the reported bicarbonate adjustment to pH 3, dilution, filtration, water wash and cake drying at 60–70 °C [1] as the boundary description. The pH balance needs verification below. Exclude acetone purification, subsequent grinding with dispersant [1], strength adjustment, formulation drying and dyeing.

## Calculated screen per tonne of dry crude

Use only [1], p. 362 for batch data. Formal molecular balances (D is the diazonium chloride C6H4ClN3O2) are

```text
C6H6N2O2 + NaNO2 + 2 HCl -> D + NaCl + 2 H2O
D + C10H15NO -> C16H18N4O3 + HCl
NaNO2 + NH2SO3H -> NaHSO4 + N2 + H2O
HCl + NaHCO3 -> NaCl + CO2 + H2O
```

Multiply grams by 1000/6.7 for kg/t. ASSUMED densities in g/mL are 1 for water and bicarbonate liquor and 1.09 for acid. ASSUMED HCl strength is 18 wt% for the reported 12 °Bé liquor. Interpret 14% bicarbonate as mass fraction (ASSUMED). These are screening conversions pending assay.

| Feed | Batch basis [1] | Calculated kg/t |
| --- | ---: | ---: |
| 4-Nitroaniline | 3.1 g | 462.7 |
| Sodium nitrite | 1.5 g | 223.9 |
| Coupler (ASSUMED) | 4.3 g (0.026 mol) | 641.8 |
| Tamol NNOK | 0.5 g | 74.6 |
| Metered water | 50 + 100 + 50 mL | 29,850.7 |
| HCl liquor | 11 + 10 mL | 3,416.4 |
| Bicarbonate liquor | 150 mL | 22,388.1 |
| **Quantified input** | | **57,058.2** |

**Coupler charge.** The printed 9.3 g (0.0563 mol, 1,388.1 kg/t) is very probably a misprint for 4.3 g. Using ASSUMED rounded formula masses in g/mol, 4.3/165.23 = 0.0260 mol matches the printed 0.026 mol [1]. The Disperse Orange 25 preparation on the same page uses 4.4 g (0.0252 mol) of the analogous coupler. The balance assumes 4.3 g and retains the printed 9.3 g as the alternative. Confirmation of the actual charge remains OPEN.

**Yield basis.** The source uses the printed coupler moles as the yield denominator [1]. The theoretical mass on that basis is 0.026 × 314.34 = 8.17 g, so 6.7/8.17 = 82.0%, matching the reported yield. The coupler is in excess under either charge. The amine supplies 3.1/138.12 = 0.0224 mol and nitrite limits nominal production to (1.5/69.00) × 314.34 = 6.83 g. The 6.7 g dried cake gives 98.0% apparent crude recovery on nitrite. Crude dye assay remains OPEN.

**Salt and acid.** ASSUMED complete productive consumption of nitrite gives 3.245 kmol/t extent before isolation, hence 189.6 kg NaCl/t and equal molar net HCl demand. Of 615.0 kg HCl/t charged, 13.62 kmol/t acid equivalents remain before neutralization. Converting all remaining chloride to sodium salt would give 985.7 kg/t total NaCl and 599.5 kg/t CO2 (ASSUMED formula masses HCl 36.46, NaCl 58.44, CO2 44.01 and NaHCO3 84.01 kg/kmol). This consumes only 1,144.4 of 3,134.3 kg/t bicarbonate. The nominal addition therefore fails to explain the acidic endpoint. Verify volume, strength, amine protonation and quench before assigning actual salts.

**Residual.** Quantified input less 1,000 kg crude leaves 56,058.2 kg/t across filtrate, washings, vapour, gases and losses, including salts. Add unreported ice, wash water and quench mass one for one. In the illustrative CO2 case 55,458.7 kg/t plus those additions remains after gas removal. Dye loss and retained dispersant are OPEN.

## Library and qualification gaps

Checked process folders, coverage.yaml and lci/open/ by product. Sodium nitrite, HCl and bicarbonate have coverage through `sodium-nitrite-1`, `hydrogen-chloride-1` (33 wt%, dilute) and `sodium-bicarbonate-1`. Open inventories include `sodium-bicarbonate-soda-ash-carbon-dioxide` and `sulfamic-acid-urea-oleum`. No dedicated sulfamic acid process or standalone open HCl or nitrite inventory identified. No direct process, coverage or open inventory match found for either aromatic feed or Tamol NNOK. Check [#1499](1499-naphthalenesulfonate-formaldehyde-condensates.md) for a dispersant candidate once grade equivalence is verified.

- **Tier 1 OPEN** — confirm the actual coupler charge and assay the crude dye, measure quench, wash, ice, cake moisture and liquor composition. Heating, cooling and cake drying energy OPEN pending heat capacities, reaction heats, evaporation and dryer efficiency. Milling energy outside scope and OPEN.
- **Tier 2 OPEN** — establish representative batch size, cycle and heat transfer data, filtration flux, drying curve, utility peaks and independent plant validation.
- **Hazard review OPEN** — obtain diazonium stability and decomposition data, aromatic amine exposure limits and containment requirements, dry dye dust exposure and explosibility tests, and coloured effluent treatability data including residual amines and salt tolerance. The laboratory temperatures establish no safe scale-up limit.

## Source register

1. [Akbar et al., Pakistan Journal of Scientific and Industrial Research (1992)](https://pjsir.org/multidisciplinary-archive/Volume%2035%201992/Issue%209/Article%2013%20Vol%2035%20Issue%209%201992.pdf#page=1), p. 362, Experimental, Red 1 preparation through cake drying and subsequent partition test. Batch facts only, calculations above are original.
2. [US5162511A](https://patents.google.com/patent/US5162511A/en), examples 2 and 3. Route, scale and polyester test facts only.
3. [Aldrich 344206](https://www.sigmaaldrich.com/US/en/product/aldrich/344206), product heading and CAS identification. Commercial identity and advertised strength only.
