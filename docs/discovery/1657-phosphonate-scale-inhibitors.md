# Phosphonate scale inhibitors

For [#1657](https://github.com/ChemE-as-Code/process-library/issues/1657), take **60 wt% aqueous 1-hydroxyethylidene-1,1-diphosphonic acid (HEDP)** from purchased phosphorus trichloride and aqueous acetic acid as the reference. This route exposes the chloride balance and has a published batch sequence with separate recovery of acetyl chloride and hydrogen chloride [2]. The proposed assay is the midpoint of a supplier’s 58–62 wt% active range [9]. No process ID is reserved. Calculation maturity and review are unassessed.

## Route choice and variants

- **HEDP via PCl3 [2].** Both the Chinese text and the English translation describe charging aqueous acetic acid first, then slowly dripping PCl3 into the stirred liquid under slight suction at no more than 55 °C (50 °C in example 2). HCl goes to absorption. In example 2, the condensed acetyl chloride is slowly dripped back at 75 °C before the mixture is heated to 106 °C for a two-hour hold, followed by hydrolysis at 85 °C and steam stripping at 129 °C. Recover acetic acid for reuse, cool, decolourise, filter and adjust the assay with water. These are example conditions. The patent's upstream arsenic removal is excluded pending a purchased feed specification.
- **HEDP via purchased phosphorous acid [1].** Acylate H3PO3 with acetic anhydride and hydrolyse the intermediates. Recover acetic acid. No stoichiometric HCl arises with anhydride. Acetyl chloride as acylating agent reintroduces HCl. A mixed-reagent variant [8] uses H3PO3, acetic anhydride and acetyl chloride at 30–90 °C and isolates a solid intermediate before hydrolysis. That extra separation complicates a liquid-grade comparison.
- **Aminomethylene phosphonates [1, 3].** For aminotris(methylenephosphonic acid) start with ammonia, or use a polyamine for higher functionality. Add formaldehyde gradually to the heated acidic mixture with H3PO3 under reflux (Mannich-type condensation). Water forms per substitution. With methanesulfonic acid as catalyst, neither HCl feed nor stoichiometric HCl production is required. Making H3PO3 from PCl3 on site would generate three moles of HCl per mole of PCl3.
- **2-Phosphonobutane-1,2,4-tricarboxylic acid (PBTC) [1, 4].** Form a phosphonosuccinate ester from dimethyl phosphite and dimethyl maleate, then add methyl acrylate under sodium methoxide catalysis. Hydrolyse the pentamethyl ester at 100–150 °C [4] and recover methanol. PBTC itself can catalyse hydrolysis without generating HCl. Check acid consumption and organic chloride formation separately if using hydrochloric acid for cleavage.

## Proposed basis and battery limits

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t bulk liquid at the tank outlet, 600 kg free HEDP equivalent and 400 kg water, no sodium neutralisation | [9] for range, exact binary composition **ASSUMED** |
| Capacity | Annual solution tonnage open, no scale inferred from batch mass | **ASSUMED** tonne basis only |
| Operating hours | Batch campaign, hours/year and cycle time open | [2] for batch, **ASSUMED** schedule unspecified |
| Geography | Generic site, country and utility mix open | **ASSUMED** |
| Phosphorus feed | Purchased dry liquid PCl3, pure for accounting. H3PO3 formation inside, no purchased H3PO3 | [2], purity **ASSUMED** |
| Other feeds | Glacial acetic acid and liquid demineralised water, counted as pure components and mixed on site | **ASSUMED** |
| Included | Feed mixing through reaction, condensation, recycle, stripping, filtration and blending. HCl measured at absorber inlet | [2], cut points **ASSUMED** |
| Excluded | Feed manufacture, absorber water and downstream acid treatment, packaging, transport, use and salt grades | **ASSUMED** |

## Ideal net balance

Derived from atom conservation for [2]. Hydrolysis of two PCl3 consumes six waters to give two H3PO3 and six HCl. Condensation of two H3PO3 with one acetic acid returns one water. This bookkeeping does not specify the reaction mechanism or charging sequence.

    2 PCl3 + C2H4O2 + 5 H2O → C2H8O7P2 + 6 HCl

**ASSUMED** complete conversion, selectivity and recovery, with no purge, dissolved HCl or net organic chloride loss. Use rounded atomic masses H 1.008, C 12.011, O 15.999, P 30.974 and Cl 35.450 (**ASSUMED** calculation precision). With molar masses in kg/kmol, extent n = 600 / 206.027 = 2.91224 kmol per tonne.

| Stream | Calculation | kg/t solution |
| --- | --- | ---: |
| In, PCl3 | 2 × 137.324 × n | 799.84 |
| In, acetic acid | 60.052 × n | 174.89 |
| In, net reaction water | 5 × 18.015 × n | 262.32 |
| In, retained water | 1000 − 600 | 400.00 |
| Out, aqueous HEDP | 600 + 400 | 1000.00 |
| Out, HCl gas equivalent | 6 × 36.458 × n | 637.05 |

Inputs and outputs each total 1637.05 kg. Residual = (1637.05 − 1637.05) / 1637.05 = **0.00%** at displayed precision. Net water includes any retained steam condensate. Gross steam, circulating acid and excess water cannot be inferred from this closure.

### Example 2 benchmark

Example 2 [2] charges 6 t of PCl3 and 5.8 t of 85 wt% aqueous acetic acid for 7.4 t of product. The text gives no HEDP assay, so **60 wt% is ASSUMED** for comparison. The PCl3 charge is 6000 / 7.4 ≈ 811 kg/t product against the ideal 799.84 kg/t.

The batch receives 5800 × 0.85 / 60.052 ≈ 82 kmol of acetic acid. The ideal balance requires only 7.4 × 2.91224 ≈ 22 kmol. The gross charge is roughly 3.8 times the stoichiometric requirement. This excess drives the acetic acid stripping and recycle duty.

## Overlap and interfaces

A check of `coverage.yaml` and local discovery briefs found no matching HEDP, aminophosphonate or PBTC route.

The existing HEDP consumer `peracetic-acid-1` lists the stabiliser as “a gap: no library producer” in `process.yaml` (line 78). Reuse the chemical ID `etidronic-acid` and convert the 60 wt% solution to the pure-acid basis of `feed:HEDPF`. Each kilogram of solution supplies 0.60 kg of pure acid, so the 0.8 g/kg requirement takes about 1.33 g/kg of solution.

In the issue set identified by [5], #1138 covers upstream PCl3. Check crude H3PO3 from `acetyl-chloride-1` for the purchased-acid variant before assuming interchangeability. Its condensation and phase separation work may also inform recovery. For the HCl by-product outlet, compare absorption in `hydrogen-chloride-1`. Its 33 wt% acid is a comparator only. Verify organic contamination and an offtaker before assigning credit.

`formaldehyde-1` and ethyleneamines (#1435) supply the Mannich variant. Competing products include `sodium-tripolyphosphate-1`, `polyacrylic-acid-1` (#1507 for scale inhibitors) and EDTA (#976). Drinking water and pool treatment (#1117, #1371) are downstream. Keep glyphosate outside this water-treatment scope. No child issues proposed under #306 or #174.

## Limits and next decision

No open specific utility consumption was found in the references reviewed. Budget steam for stripping [2], heat for the hold, cooling for reaction, condensation and adjacent absorption, and electricity for agitation, pumps and filtration. Direct fuel demand is unknown.

PCl3 reacts violently with water [7]. NIOSH also lists acetic acid as incompatible [6]. The patent sequence requires a reaction hazard study before any trial. Evaluate controls for slow PCl3 dosing under slight suction at or below 55 °C and for slow acetyl chloride return at 75 °C before further heating. Assess loss of suction, moisture isolation, heat removal and relief before scale-up. Contain corrosive HCl vapour and check scrubber failure and wet chloride corrosion. Formaldehyde inhalation and carcinogenicity require closed handling and exposure assessment for the Mannich variant [6]. Confirm materials against the hot acid mixture and characterise contaminated condensate, phosphorus-bearing purge and filter solids.

The weakest assumptions are quantitative recovery and the binary product assay. Benchmark the next **batch block flow diagram** against example 2 [2]. Confirm active assay before deriving yield. Obtain residual phosphite, acetate, chloride and arsenic limits, per-pass and overall conversion, side products, recycle splits, pressure profile and calorimetry. The HEDP case omits a separate catalyst (**ASSUMED**). Test electrolyte NRTL for aqueous acid speciation and vapour–liquid splits against measured data. Reactive chloride kinetics and interaction parameters remain open. Seek review of the grade and HCl outlet before a balanced flowsheet or inventory. No 3D work is implied.

## Source register

1. [Ullmann’s, Phosphorus Compounds, Organic](https://doi.org/10.1002/14356007.a19_545.pub2), pub2, §9.2 pp. 34–35 and §9.3 p. 35 as cited in [5]. Issue author's read report only. Section pointer, no encyclopedia values or reproduced material.
2. [CN103073579A](https://patents.google.com/patent/CN103073579A/en), description step (2) and embodiments 1–2. Charging sequence checked against the [Chinese original](https://patents.google.com/patent/CN103073579A/zh) and English machine translation.
3. [US20080234519A1](https://patents.google.com/patent/US20080234519A1/en), description of batch operation under reflux and gradual formaldehyde addition. Open passage read.
4. [EP0744403B1](https://patents.google.com/patent/EP0744403B1/en), background citing DE-A 2 061 838 and claim 1. Open English excerpts read for ester sequence and hydrolysis.
5. [Issue #1657](https://github.com/ChemE-as-Code/process-library/issues/1657), supplied discovery and related-issue notes read for scope. Tracker references only.
6. NIOSH Pocket Guide entries for [phosphorus trichloride](https://www.cdc.gov/niosh/npg/npgd0511.html), [hydrogen chloride](https://www.cdc.gov/niosh/npg/npgd0332.html) and [formaldehyde](https://www.cdc.gov/niosh/npg/npgd0293.html), incompatibilities and symptoms. Open search excerpts consulted for hazard screening only.
7. [ILO/WHO ICSC 0696](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_card_id=0696&p_lang=en&p_version=2), August 1997, Chemical dangers. Open section read for water reactivity.
8. [GB1076914A](https://patents.google.com/patent/GB1076914A/en), open abstract read for the mixed acylation route and temperature range.
9. [IROWATER, HEDP 60](https://www.irowater.com/products/hedp-60/), liquid product specification, active content. Open search excerpt read for a commercial comparator only.

For [2]–[9] use factual pointers and independent calculations only. No patent drawings, source tables, licensed database data or third-party text are included.
