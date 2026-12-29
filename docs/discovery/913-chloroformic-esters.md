# Methyl chloroformate by continuous phosgenation of methanol (chloroformic esters)

[Issue #913](https://github.com/ChemE-as-Code/process-library/issues/913) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: use methyl chloroformate, made by continuous phosgenation of methanol in a loop of its own product, as the reference case for chloroformic esters.** "Chloroformic esters" is a family, not a product. Methyl chloroformate is the member for which an open source states a continuous plant rate with its feeds (1, Example 1), and the one with the larger reported US volume of the two short-chain esters (6). The other alkyl chloroformates — ethyl, isopropyl, higher and polyol esters — stay named variants of the same chemistry.

The library already has a chloroformate: `benzyl-chloroformate-1`, a **batch** phosgenation of benzyl alcohol. This brief does not duplicate it; it screens the **continuous, bulk** case and keeps the benzyl ester as the library's related entry.

No process ID is selected or reserved. Calculation maturity and review are both **not assessed**. This is an unreviewed discovery brief, not a design, and the safety notes below are not a hazard assessment.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or estimate without a source, **OPEN** a gap, and *calculated* a value derived here. t is a metric tonne.

## Which ester

Chloroformic esters (chloroformates, chlorocarbonates) are the half-esters of carbonic acid, ROC(O)Cl, made from an alcohol and phosgene. US volumes below are the national bands of EPA's Chemical Data Reporting database for the 2024 cycle, converted from pounds with 1 lb = 0.45359237 kg (*calculated*).

| Ester | US volume, CDR (6) | Library status | Decision |
| --- | --- | --- | --- |
| **Methyl, CAS 79-22-1** | 2023: 50,000–<250,000 lb = **22.7–113.4 t**; 2022 and 2021: 0; 2020: 50,000–<250,000 lb | No producer | **Selected** |
| Ethyl, CAS 541-41-3 | 2023, 2022, 2021: 0; 2020: <50,000 lb (<22.7 t) | No producer | Variant: same chemistry, (3, col. 5, Example 2) gives data |
| Isopropyl | Not looked up | No producer | Variant, (3, col. 5, Example 3) |
| Benzyl, CAS 501-53-1 | Not looked up | **`benzyl-chloroformate-1`** (concept, batch) | Covered |
| Diglycol bis(chloroformate) and other polyol esters | Not looked up | No producer | Variant, (4, col. 3, Example) |
| Higher alkyl (e.g. 2-ethylhexyl) | Not looked up | No producer. Named in `pvc-1` as the precursor of its initiator (10) | Later variant |

**What the CDR bands do and do not show.** In the 2024 cycle only one site row appears for each of the two esters, and both are **Import** activity by BASF (6). No US manufacturing site is reported for either, and the reported volumes are small; US supply of these esters is therefore by import, or below the CDR reporting threshold, or made and consumed on site under an exemption. That is the limit of what this source supports. **World production and capacity are OPEN**: no open source with a plant capacity for any alkyl chloroformate was found.

Methyl chloroformate is selected on process evidence rather than on volume: it is the one ester with a published continuous operating point at a plant-like rate (1, Example 1), and a second, independent continuous process description with 13 runs of operating data (2, col. 5, Tables I and II).

## Product and grade

Methyl chloroformate is C2H3ClO2, CAS 79-22-1, molar mass 94.494 g/mol (*calculated* from the atomic masses in (9)); (2, col. 1, ll. 10–11) states 94.50 and a boiling point of 71.4 °C.

**It is sold and used.** (2, col. 1, ll. 5–8) calls it an intermediate for pharmaceuticals, agrichemicals and plastics; (1, col. 3, ll. 32–34) names plant protection agents and dyestuffs. The CDR industrial use file reports both esters with the industrial function category "Intermediate", processed as a reactant, in the sector "All Other Basic Organic Chemical Manufacturing" (6). Two manufacturers offer it by name: Framochem, with a public data sheet that states a guaranteed specification and a package (15), and LANXESS, for crop protection, pharmaceutical and fine-chemical synthesis and for polymerisation initiation (14).

### The traded grade and package, as sourced

These are the values an outside source gives for the material as it is sold and shipped. They are **not** this brief's design assumptions. The commercial grade and package come from a seller's data sheet (15); the transport rules in (8) only say what is permitted, not what is sold.

| Item | Value | Source |
| --- | --- | --- |
| Commercial assay | **≥99.0% by gas chromatography**, guaranteed value | (15), p. 2 |
| Commercial impurity limits | Dimethyl carbonate ≤0.7%, phosgene ≤0.2%, HCl ≤0.1%, methanol ≤0.1%, ethyl chloroformate ≤0.05% | (15), p. 2 |
| Commercial package | **200 kg in a polyethylene-lined metal drum** | (15), p. 2 |
| Older generic purity | 97+%, no supplier named | (13), shipping information §7.1 |
| Storage temperature | Ambient | (13), §7.2 |
| Inert atmosphere | No requirement | (13), §7.3 |
| Venting | Pressure–vacuum | (13), §7.4 |
| Transport name and class | UN 1238, class 6.1, packing group I, labels 6.1, 3 and 8 | (8), §172.101 table; same class and group in (13), §§8.1–8.3 |
| Inhalation hazard | Special provision 1: poisonous by inhalation, **Hazard Zone A** | (8), §172.101 column 7 with §172.102(c)(1) |
| Packaging permitted by US rules (not a commercial pack) | No exceptions; non-bulk under §173.226, bulk under §173.244 | (8), §172.101 columns 8A–8C |
| By air | **Forbidden** on passenger and on cargo aircraft | (8), §172.101 columns 9A–9B |
| By water | Vessel stowage D, with stowage codes 21, 40, 53, 58 and 100 | (8), §172.101 column 10 |
| US waste and release status | RCRA waste number U156; EPA reportable quantity 1,000 lb | (13), §§8.6 and 8.8 |

The commercial grade is that of **one seller**, Framochem, in its data sheet Nr 2010 K of August 2018 (15); whether other sellers guarantee the same is **OPEN**, as the LANXESS data sheets behind (14) need an account. The sheet does not say whether its percentages are by mass or by peak area, and sets no limit for water or methyl chloride. It asks for a new check of HCl and methanol after prolonged storage. The 97+% of (13) is a June 1999 compilation that describes bulk shipping only; it is kept for comparison and is not the grade used here for the commercial product. Whether the 200 kg drum meets §173.226 for US transport was not checked.

### This brief's reference grade and delivery, as assumed

- **Reference grade for screening: at least 98 wt% methyl chloroformate, with dimethyl carbonate below 1 wt%.** The 98 wt% is the purity the finishing column of (2) is designed to reach (col. 3, ll. 49–51, and the abstract); the carbonate limit is what (1, col. 4, ll. 16–17) reports for its continuous product. This is a **screening criterion built from two patents, not a market specification**, and **whether it meets the commercial grade is unverified**. The screening values are mass fractions; (15) gives its ≥99.0% gas-chromatography assay and its ≤0.7% dimethyl carbonate limit without stating the percentage basis. The numbers therefore cannot be compared directly: neither 98 wt% ester against ≥99.0%, nor carbonate below 1 wt% against ≤0.7%, shows that the product passes or fails. A plant that sells the ester would have to establish that basis, analyse its product on it, and tighten the finishing of (2) if the result falls short; it would also take the limits of (15) for phosgene, HCl and methanol. Limits for water and methyl chloride stay **OPEN**; (2, col. 1, ll. 27–29) names all five as the major contaminants.
- **Delivery state: ASSUMED captive bulk liquid.** The ester leaves the plant of (2) as a liquid cooled back to 20 °C or less for storage (col. 3, ll. 60–63). This brief **ASSUMES** a captive, on-site consumer with no packaging step, because the phosgene is generated captively anyway. A plant that sells the ester instead would add drum filling: the sourced commercial package is the 200 kg polyethylene-lined metal drum of (15), with US transport subject to the rules of (8) and no air transport. That filling step is outside this boundary and not designed here.

## Routes and demonstrated scale

| Route | Demonstrated scale | Process evidence | Decision |
| --- | --- | --- | --- |
| **Continuous phosgenation in a loop of product, gas phosgene dispersed by a nozzle into a bubble column** | 300 kg/h of ester withdrawn, from 103 kg/h methanol and 325 kg/h phosgene (1, col. 3, ll. 36–41 and col. 4, ll. 13–15). About **2.4 kt/a** at 8,000 h/a (*calculated*; hours **ASSUMED**) | Temperature band, phosgene and solvent ratios, residence time, circulation rate, degassing column, carbonate content (1, col. 2, ll. 14–29 and col. 4, ll. 1–17) | **Selected** |
| Same loop, with phosgene made on site from CO and chlorine and a static mixer for the methanol | 13 runs at 19.8–24.8 g-mol/h of recovered ester (2, col. 5, Table I; the rows marked with an asterisk there are on chlorine and are left out of this range), that is **1.9–2.3 kg/h** or about 15–19 t/a at 8,000 h (*calculated*). Pilot scale | Full process description with light-ends column, HCl tower and scrubber, product purities 93–99% in Table II, phosgene solubility, circulation ratio (2, cols. 3–5) | Main source for the periphery |
| Continuous atomising ("fog") reactor, isothermal, 60–120 °C | Laboratory: a glass reactor 1,800 mm long and 100 mm across, about 1 kg/h of ester (3, col. 4, ll. 55–57 and Examples 1–3) | Methanol, ethanol and isopropanol examples with feeds, temperature, 13–16 s throughput time and yields (3, col. 4, ll. 60–68, and col. 5, Examples 2 and 3) | Variant chemistry for other alcohols |
| Continuous circulation reactor with liquid phosgene, for polyol bis(chloroformates) | Reported in relative "parts", so the absolute rate cannot be read. Space–time yield about 0.6 kg per litre of reactor per hour (4, col. 3, ll. 46–48); the hourly charge is 424 parts of diglycol with 1,000 parts of phosgene (col. 3, ll. 29–31) | Diglycol example with phosgene content of the loop, −25 °C vent coolers, degassing at 70 °C and 70 mbar, 99.8% purity (4, col. 3, ll. 31–48) | Variant for polyol esters |
| Batch phosgenation of the alcohol in a stirred, cooled vessel, 0–10 °C at ambient pressure or 0–6 °C under 500 mbar | Laboratory: **275 g of benzyl chloroformate from a single charge** of 217 g of benzyl alcohol and 250 g of phosgene in a 500 mL jacketed reactor, 6.5 h (5, col. 3, l. 35 and col. 4, ll. 22–31); 263 g per charge in the 250 mbar run (5, col. 4, ll. 45–50). No open source gives an industrial batch rate for any chloroformate | Charges, pressure, temperature band and duration, with 81% yield and a 98.4 wt% product holding 0.4% benzyl alcohol, 0.51% benzyl chloride and 0.26% dibenzyl carbonate (5, col. 4, ll. 22–36); 75% and 97.1 wt% in the 250 mbar run (5, col. 4, ll. 44–52). Both examples are for the **benzyl** ester: no batch example with charges was found for the methyl ester. The batch route at 0–10 °C is named as known practice in (1, col. 1, ll. 11–14) | Covered for the benzyl ester by `benzyl-chloroformate-1`, which scales these charges to a 1,000 t/a concept design — a design value, not a demonstrated rate. Not selected for the bulk case |
| Counter-current gas-phase reactor packed with ceramic or activated carbon | No rate reported | (2, col. 1, ll. 22–27) states that the best purity to be expected from this method is about 85% | Not selected: product grade |
| Phosgene-free routes | **None found with a reported scale** | — | **OPEN** (see below) |

**Why the continuous loop rather than a batch.** Three of the four continuous descriptions keep the alcohol at a very low concentration in a large circulating stream of the finished ester, which both removes the reaction heat and keeps the free phosgene inventory small (1, col. 2, ll. 14–29; 2, col. 3, ll. 15–20; 4, col. 2, ll. 14–24). The ester is the solvent, so no foreign solvent enters the boundary. The batch route is already represented in the library by `benzyl-chloroformate-1`, whose own README describes the ten-hour phosgene dose, the vent and the degassing step.

**Phosgene-free routes.** No open source was found that makes an alkyl chloroformate without phosgene at any reported rate. Searches for a carbonate-plus-HCl route returned only the reverse reaction — the carbonate is the **by-product** of the phosgene route, formed from the ester and excess alcohol (2, col. 1, ll. 27–29). Phosgene substitutes used in fine chemistry (trichloromethyl chloroformate, bis(trichloromethyl) carbonate) are themselves made by chlorination of chloroformates or carbonates, so they move the phosgene chemistry rather than remove it; no open scale data were collected for them here. This row stays **OPEN** and should be re-checked before a process is built.

## Overlap with the library

Checked against `coverage.yaml`, the folders under `processes/`, `lci/open/` and `docs/discovery/` (11). No library process makes an alkyl chloroformate, and `coverage.yaml` has no entry for this family; its only chloroformate entry is `benzyl-chloroformate` (rank 94), covered at Tier 2.

| Entry | Relation to this boundary |
| --- | --- |
| `phosgene-1` | **Upstream, inside the fence, outside this boundary.** CO and chlorine over activated carbon; 17.3 t/h of liquid phosgene delivered to a captive consumer without storage. Its DESIGN.md states that downstream chloroformate or isocyanate use stays outside its own boundary, so the two meet exactly at the phosgene pipe |
| `benzyl-chloroformate-1` | **The library's existing chloroformate.** Batch, neat benzyl alcohol, 1.27 mol phosgene per mol alcohol (the ratio of (5), Example 3), HCl vented as it forms, crude degassed in the same vessel, off-gas to a caustic scrubber, no HCl recovery. Its 1,000 t/a is a design choice of that concept, not a rate any source demonstrates. Related entry, not duplicated here |
| `hydrogen-chloride-1` | **Comparator for the HCl outlet.** It makes 33 wt% hydrochloric acid by burning chlorine in hydrogen and absorbing the gas. The HCl of this boundary is a by-product of the same quality question: recover as acid, or destroy in a scrubber |
| `chlor-alkali-1` | Supplies the chlorine behind `phosgene-1` and the caustic soda of any scrubber |
| `polycarbonate-1` | **Consumer of chloroformate chemistry, in situ**: bisphenol A and phosgene give chloroformate-ended oligomers that are coupled in the same plant (its `process/reactions.yaml`). It buys no chloroformate |
| `di-tert-butyl-dicarbonate-1` | Its DESIGN.md names the *tert*-butyl chloroformate path and its decomposition as a route not modelled, and copies the phosgene dosing, degassing still and scrubber pattern from `benzyl-chloroformate-1` |
| `pvc-1` | **Indirect consumer**: its initiator gap names di(2-ethylhexyl) peroxydicarbonate, made from 2-ethylhexyl chloroformate, hydrogen peroxide and caustic soda (`lca/gaps.csv`, line `feed:INITF`). No library process makes it |
| [Carbamates brief](885-carbamates.md) (#885) | **Consumer of a chloroformate**: the commercial carbaryl route goes through 1-naphthyl chloroformate, then methylamine. That is where carbamates arise — downstream of this boundary, not inside it |
| [Dimethyl carbonate brief](894-dimethyl-carbonate.md) (#894) | The by-product of this boundary is that brief's product. A plant making both would have to decide whether the carbonate is a loss or a stream worth recovering |
| `mdi-1`, `tdi-1`, `hexamethylene-diisocyanate-1` | The library's other phosgene consumers (`mdi-1` and `tdi-1` take their phosgene from `phosgene-1`). They compete for the same phosgene and the same HCl handling, and `mdi-1` and `tdi-1` recover both HCl and phosgene |

## Proposed basis and battery limits

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of contained methyl chloroformate | — |
| Product | At least 98 wt% ester, carbonate below 1 wt%; screening grade for captive use; compliance with the commercial specification of (15) is unverified, as its percentage basis is not stated | (2, col. 3, ll. 49–51); (1, col. 4, ll. 16–17) |
| Capacity | About 2.4 kt/a, the rate of (1, Example 1) at 8,000 h/a | **ASSUMED** hours |
| Methanol feed | Liquid, taken as dry and pure | **ASSUMED** |
| Phosgene feed | Gas, from `phosgene-1` (which delivers it as a liquid; the evaporator sits inside this boundary, as in `benzyl-chloroformate-1`) | **ASSUMED** |

**Inside:** phosgene evaporation and dosing, the circulation loop with its coolers and the bubble column or absorber, the after-reaction volume, the degassing or light-ends column, product cooling and storage, the vent train (condenser, HCl absorber or caustic scrubber) and the spent liquor to treatment.

**Outside:** phosgene manufacture (`phosgene-1`), methanol manufacture, chlorine and caustic supply, utilities generation, final treatment of the scrubber liquor and of the recovered acid, and every downstream use of the ester.

```text
 methanol ───────────────┐
                         ▼
 phosgene ──►[1 Evapo-]──►[2 Circulation loop: absorber or bubble ]── vent gas ──►[3 Vent      ]
  (liquid)   [  ration ]  [   column, cooler, after-reaction       ]              [  condenser ]
                          [   volume; about 15 °C                  ]◄─ condensate ─┤            │
                          └──────────────┬─────────────────────────┘                            │
                                         │ crude, about 90 wt% ester                            ▼
                                         ▼                                   [4 HCl absorber OR     ]
                      [5 Degassing / light-ends column, about 71 °C]          [   caustic scrubber   ]
                                         │              │                             │         │
                     overhead: HCl, ─────┘              ▼                             ▼         ▼
                     phosgene, ester ───────►  ester ≥98 wt% ──► cooling      33 wt% acid    spent
                     (to 3 and 4)                           ──► storage       (option A)     liquor
                                                            ──► consumer                   (option B)
```

This outline is our own arrangement of the steps described in (1) and (2). The vessel count, the choice between the HCl absorber and the caustic scrubber, and the return of the condensate are **ASSUMED**.

1. **Evaporation and dosing.** Phosgene arrives as a liquid and is dosed as a gas, finely dispersed by a nozzle into circulating ester (1, col. 2, ll. 3–8). (2, col. 3, ll. 25–27) notes that if the exchanger liquefies the phosgene instead, the absorber tower is unnecessary.
2. **Reaction.** CH3OH + COCl2 → CH3OCOCl + HCl. (1) runs at 0–30 °C with at most a 10 °C rise, 1–1.3 (preferably 1–1.1) mol phosgene and 5–20 (preferably 10–15) mol of ester as solvent per mol of methanol, and 1–5 min residence time (col. 2, ll. 14–29). (2) holds the reactor below 20 °C, preferably at about 15 °C or in the range 11–16 °C (col. 3, ll. 31–32; col. 4, ll. 43–44), with 15–20 min in the reactor and a circulation of about 50 times the production rate, which keeps free methanol at 1–2% in the loop (col. 3, ll. 17–19 and ll. 32–34).
3. **Vent.** HCl leaves at the top and carries phosgene and ester vapour; a cold condenser returns the condensable part (2, col. 4, ll. 53–58).
4. **HCl outlet.** (2, col. 4, ll. 1–2) sends the non-condensable gas through an HCl absorption tower and scrubs the rest. `benzyl-chloroformate-1` instead destroys everything in a caustic scrubber and recovers nothing. Both are carried below as options.
5. **Finishing.** A part-stream of the loop is degassed or distilled: (1) vaporises the ester at about 71 °C and takes HCl and phosgene overhead (col. 4, ll. 7–15); (2) heats the crude to about 71 °C and raises it from about 90 wt% to about 98 wt% (col. 3, ll. 43–51). Reflux, stages and duties are **OPEN**.

**By-products named in the sources.** Dimethyl carbonate, from the ester and excess methanol; methyl chloride and water, from HCl and methanol (2, col. 2, ll. 1–4); plus the HCl, phosgene and water that the crude carries (2, col. 1, ll. 27–29). The water matters twice over: (3, col. 2, ll. 42–45) describes how the HCl reacts on with the alcohol to an alkyl chloride and water, and how that water can hydrolyse the chloroformate and so lower the yield again. **No carbamate can form inside this boundary**: a carbamate needs an N–H compound, and none enters here. Carbamates belong to the downstream use of the ester, as in the carbaryl route of the [carbamates brief](885-carbamates.md).

## Mass balance per tonne of contained ester

Molar masses are *calculated* from the atomic masses C 12.011, H 1.008, O 15.999 and Cl 35.45 (9): methanol 32.042, phosgene 98.910, methyl chloroformate 94.494, hydrogen chloride 36.458 and dimethyl carbonate 90.078 g/mol. As a check on the atomic masses, the same values reproduce the molar mass of 170.592 g/mol that the library registry records for benzyl chloroformate (11).

### Stoichiometric minimum

CH3OH + COCl2 → CH3OCOCl + HCl, with 1,000 / 94.494 = 10.5827 kmol.

| Stream | Calculation | kg | C, kg | H, kg | O, kg | Cl, kg |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Methanol in | 10.5827 × 32.042 | 339.1 | 127.1 | 42.7 | 169.3 | 0.0 |
| Phosgene in | 10.5827 × 98.910 | 1,046.7 | 127.1 | 0.0 | 169.3 | 750.3 |
| Ester out | 10.5827 × 94.494 | 1,000.0 | 254.2 | 32.0 | 338.6 | 375.2 |
| HCl out | 10.5827 × 36.458 | 385.8 | 0.0 | 10.7 | 0.0 | 375.2 |

Residual 0.0 kg in total and for each element. This is a limit, not a consumption figure: **half the chlorine fed leaves as HCl, and the HCl mass is 38.6% of the ester mass.**

### Screening case, from the continuous plant of (1)

Example 1 of (1) reports 325 kg/h of phosgene, 12,000 kg/h of circulating ester and 103 kg/h of methanol into the bubble column (col. 3, ll. 36–41), about 10 m³/h circulated by the pump (col. 4, l. 5), the ester vaporised at about 71 °C in the degassing column (col. 4, l. 10), a part-stream of 300 kg/h taken at its bottom (col. 4, ll. 13–15) and a carbonate content below 1 wt% (col. 4, ll. 16–17).

| Input | Value | Status |
| --- | --- | --- |
| Withdrawn product | 300 kg/h | (1, col. 4, ll. 13–15) |
| Ester in that product | 99 wt%, the rest dimethyl carbonate | **ASSUMED**, the "less than 1%" of (1, col. 4, ll. 16–17) used as if exact; compliance with the 0.7% carbonate limit of (15) is unverified, as its percentage basis is not stated |
| Methanol, phosgene | 103 and 325 kg/h | (1, col. 3, ll. 36–41) |
| Methyl chloride and water formation | None | **ASSUMED**, optimistic. (1, col. 3, ll. 23–25) states that the HCl formed does not attack the ester, and (col. 3, ll. 1–5) that the product carries little carbonate and methyl chloride; it reports no amount |
| Ester lost with the vent | None | **ASSUMED**, optimistic. The overhead of the degassing column carries ester to a cooler (1, col. 4, ll. 11–13); no amount is given |

Steps, all *calculated*. Scale factor 1,000 / (300 × 0.99) = 3.3670 per hour of Example 1.

- Methanol in: 103 × 3.3670 = 346.8 kg = 10.8233 kmol. Phosgene in: 325 × 3.3670 = 1,094.3 kg = 11.0634 kmol.
- Ester in product: 1,000 kg = 10.5827 kmol. Carbonate: 10.1 kg = 0.1121 kmol.
- The carbonate is made from the ester and methanol, so the phosgenation step must run 10.5827 + 0.1121 = **10.6948 kmol**, and methanol consumption is 10.6948 + 0.1121 = **10.8069 kmol** = 346.3 kg.
- Phosgene consumed 10.6948 × 98.910 = 1,057.8 kg, leaving **36.5 kg (0.3685 kmol) of excess phosgene** in the vent.
- HCl formed, one per methanol consumed: 10.8069 kmol = **394.0 kg**.
- Methanol fed minus methanol consumed = **0.5 kg**. This line is obtained by difference and is the open residual of the account, not a check.

| Per t of contained ester | kg | C, kg | H, kg | O, kg | Cl, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| Methanol | 346.8 | 130.0 | 43.6 | 173.2 | 0.0 |
| Phosgene | 1,094.3 | 132.9 | 0.0 | 177.0 | 784.4 |
| **In** | **1,441.1** | **262.9** | **43.6** | **350.2** | **784.4** |
| Product: methyl chloroformate | 1,000.0 | 254.2 | 32.0 | 338.6 | 375.2 |
| Product: dimethyl carbonate | 10.1 | 4.0 | 0.7 | 5.4 | 0.0 |
| Vent: hydrogen chloride | 394.0 | 0.0 | 10.9 | 0.0 | 383.1 |
| Vent: excess phosgene | 36.5 | 4.4 | 0.0 | 5.9 | 26.1 |
| Open residual: methanol, by difference | 0.5 | 0.2 | 0.1 | 0.3 | 0.0 |
| **Out** | **1,441.1** | **262.9** | **43.6** | **350.2** | **784.4** |

The account closes in mass and in every element **by construction**: each row is written as a balanced reaction and the methanol line is taken by difference. It shows the arithmetic is consistent, not that a plant performs this way.

**Independent check.** The feeds of Example 1 give 11.0634 / 10.8233 = **1.022 mol of phosgene per mol of methanol** (*calculated*), inside the 1–1.1 mol/mol that the same patent prefers (col. 2, ll. 25–27) and far below the 1.27 mol/mol of the batch `benzyl-chloroformate-1`. A second, independent check comes from (2): in run 1 of Table I the chlorine feed of 68.00 g-atom/h is 34.00 mol/h of Cl2 against 31.71 mol/h of methanol, which is 7.22% excess — exactly the "excess phosgene 7.22 mole-%" printed in the same row (*calculated*). The chlorine column of that table is therefore in gram-atoms, and the table is internally consistent.

**Feed use: 346.8 kg of methanol against a minimum of 339.1 kg (2.3% more), and 1,094.3 kg of phosgene against 1,046.7 kg (4.5% more).** No reported plant consumption figure was found to compare these with.

### The HCl co-product

394.0 kg of HCl per t of contained ester (*calculated* above) is the largest stream leaving beside the product. Two outlets appear in the sources, and the choice is **OPEN**:

| Option | Quantity | Source of the pattern |
| --- | --- | --- |
| A — absorb as hydrochloric acid | 394.0 kg HCl = **1,194 kg of 33 wt% acid** (*calculated*; the strength is the grade of `hydrogen-chloride-1`, **ASSUMED** here). The gas also carries phosgene, which must be removed first | (2, col. 4, ll. 1–2): HCl absorption tower, remaining gases scrubbed |
| B — destroy in a caustic scrubber | At least **491 kg of NaOH** (*calculated*: 10.807 kmol for the HCl plus 4 mol per mol for the 0.369 kmol of phosgene, at 39.997 g/mol), leaving a spent liquor of NaCl and Na2CO3 to treatment. Nothing is recovered | `benzyl-chloroformate-1` (11), which scrubs vent and degassing gas together |

Option A is what a bulk plant would be expected to do, and `mdi-1` and `tdi-1` recover both HCl and phosgene, but no source read here reports the acid strength, the recovery or the residual phosgene of a chloroformate plant. The 491 kg of caustic in option B is a **lower bound**: it counts no excess caustic and no scrubbing of the ester vapour that the vent carries.

## Energy

**Reaction heat.** (4, col. 2, ll. 25–27) reports about 10 kcal per mole of alcoholic groups for this reaction. Applied to the 10.5827 kmol per tonne of ester, and with the thermochemical calorie of 4.184 J, that is 10.5827 × 41.84 = **443 MJ, or 123 kWh, per t of contained ester** (*calculated*). The transfer from the polyol esters of (4) to the methyl ester is **ASSUMED**; no measured heat of reaction for methanol and phosgene was found. The same source states that an adiabatic reaction would raise the mixture by at least 200 °C (col. 2, ll. 27–29).

**Grade of the heat.** It is released at about 15 °C (2, col. 3, ll. 31–32) or 0–30 °C (1, col. 2, ll. 14–16), so it must be removed by chilled water or brine and cannot be used. The heat of absorption of the dosed phosgene comes on top of it, as `benzyl-chloroformate-1` records for the batch case.

**Everything else is OPEN:** the reboiler duty of the degassing column at 71 °C, the pump power for the large circulation (about 10 m³/h in Example 1 of (1) for 300 kg/h of product), the vent condenser duty at 0–3 °C and the scrubber duty.

## Safety and containment points for a later entry

**Not assessed.** This is a list of points a design would have to study, with what the sources state; it is neither a hazard assessment nor an assurance that any of them is manageable.

- **Phosgene inventory in the loop.** The whole point of the circulation is that free phosgene stays low: (3, col. 4, ll. 44–50) argues that with a short throughput time only a small amount of material, and a small proportion of phosgene in it, is in the reactor at any time. But the dissolved phosgene is not small: (2, col. 4, ll. 10–12) keeps about 10 wt% excess phosgene dissolved in the initial charge, and (4, col. 3, l. 33 and l. 40) reports a loop at about 40% phosgene and an after-reaction solution still at about 23%. The inventory of a reference case is **OPEN**.
- **Phosgene solubility is not settled by the sources read.** (2, col. 4, ll. 46–47) gives 48 wt% at 0 °C falling to 2.5 wt% or less at 16 °C, and (2, col. 4, ll. 52–53) gives roughly 15 wt% at 15 °C. The two statements on the same page do not agree, so the dissolved inventory, and with it the gas released on loss of cooling, is **OPEN** until measured data are found.
- **Loss of cooling.** The reaction is complete in 1–5 min in (1, col. 2, ll. 28–29) and is exothermic (above), the vessels run near ambient, and warming drives dissolved phosgene out of the liquid: (2, col. 4, ll. 48–51) states that higher temperatures drive off most of the phosgene before it reacts. A relief and vent-capacity screening of the kind `benzyl-chloroformate-1` runs for its batch reactor is needed; none exists for a continuous loop.
- **Scrubbing is the last barrier.** Both outlets of the vent (absorber or caustic scrubber) must destroy phosgene as well as absorb HCl. `phosgene-1` and `benzyl-chloroformate-1` both end in a caustic scrubber, and `phosgene-1` adds a thermal oxidiser.
- **Water ingress.** Water hydrolyses the chloroformate (3, col. 2, ll. 42–45) and is named among the contaminants of the crude (2, col. 1, ll. 27–29). (13, §5.1) states that the ester reacts slowly with water, evolving hydrogen chloride, and that the reaction can be hazardous if the water is hot. A wet product therefore carries acid; (13, §5.2) adds that it corrodes rubber. Materials of construction are **OPEN**.
- **Toxicity and containment class.** EPA-credited values in (7): a concentration of 1 mg/L (190 ppm) was lethal to humans in 10 minutes, and the final AEGL-3 values are 12 ppm (10 min) and 6.7 ppm (60 min). (13, §3.7) grades it 4 by ingestion, with an oral LD50 below 50 mg/kg in the rat; the seller's sheet gives 60 mg/kg (15). US transport rules put it in the most severe inhalation class, **Hazard Zone A**, forbid it on aircraft and allow no packaging exceptions (8, and the [grade and package table](#the-traded-grade-and-package-as-sourced) above). What that implies for a plant's inventory, siting and detection is **not assessed** here.
- **Flash point: the public sheets disagree.** (7) gives 54 °F (12 °C), credited to US EPA 1998; (13, §4.1) gives 76 °F open cup and 73 °F closed cup (24 and 23 °C); (15) gives 18 °C closed cup. The EPA value of 12 °C falls inside the 11–16 °C band the loop of (2) runs at, while the closed-cup values of 18 and 23 °C lie above it; all are below the about 71 °C of the finishing column. Which one holds decides whether the loop itself handles a liquid above its flash point, so the value is **OPEN** until a measured source settles it.

## What is still missing

**For Tier 1** (sourced route, basis and mass balance):

1. A plant capacity, or any production figure, for an alkyl chloroformate. The CDR bands in (6) cover imports only.
2. A sourced yield or by-product amount. The case above assumes no methyl chloride, no water and no vent loss of the ester; each of these consumes feed in a real plant.
3. The fate of the HCl in a real plant: acid strength, recovery and residual phosgene, or caustic demand.
4. Reboiler, chiller and pump duties, and the annual operating hours behind any per-tonne energy figure.
5. If the reference case is to sell the ester: the percentage basis of the commercial specification of (15), ≥99.0% by gas chromatography with carbonate at most 0.7%, and an analysis of the finished product on that basis. Until then it is unverified whether the two-patent screening grade complies. Limits for water and methyl chloride, and a second seller's specification, are also missing.
6. A re-check of phosgene-free routes before a process is built.

**For Tier 2** (flowsheet and simulation):

1. Measured phosgene solubility in the ester across 0–20 °C, to replace the disagreeing statements in (2).
2. Kinetics, or a fixed conversion per pass, for methanol in the loop, plus the carbonate and methyl chloride side reactions.
3. Vapour–liquid equilibrium for the ester with phosgene, HCl, methanol and the carbonate, for the degassing column at about 71 °C.
4. Heat of reaction and heat of solution of the dosed phosgene for this system, measured rather than carried over from (4).
5. Materials, relief sizing, vent capacity on loss of cooling and the scrubber design.
6. Patent status, not analysed here. (1) to (4) are from 1975–1981 and are expected to be expired, but expiry is not a reuse licence and was not checked.

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. Columns and lines of the patents were read from the page images of the scans; the passages quoted by number were checked against rendered pages, and a cited line may still be off by one.

**Reuse of US patents.** The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that patent text and drawings are typically not subject to copyright restrictions, apart from material carrying a copyright notice as allowed by 37 CFR 1.71(d)–(e) and 1.84(s). No such notice was found in the patents listed here. This concerns reuse of the text, not the right to practise the invention.

### Sources of numbers

| No. | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | Bayer AG (Schulte-Huermann, Schellmann, Lahrs), [US 4,261,918 A, Process for the preparation of chloroformic acid methyl ester](https://patents.google.com/patent/US4261918A/en), 14 April 1981 | Background col. 1; operating window col. 2; plant description and Example 1, col. 3, l. 36 to col. 4, l. 17 | US patent, see above |
| 2 | Minerec Corporation (Bell, Crozier, Shaw), [US 4,039,569 A, Methyl chloroformate process](https://patents.google.com/patent/US4039569A/en), 2 August 1977 | Background col. 1; process description cols. 3–4; Tables I–III, cols. 5–6 | US patent, see above |
| 3 | Északmagyarországi Vegyiművek (Rózsa, Mészáros, Mogyoródi), [US 3,966,786 A, Method for producing chloroformates](https://patents.google.com/patent/US3966786A/en), 29 June 1976 | Prior-art drawbacks, col. 2, ll. 19–45; reactor and Example 1, col. 4, ll. 40–68; Examples 2 and 3, col. 5 | US patent, see above |
| 4 | BASF AG (Merkel, Datow, Paetsch, Hoffmann, Winderl), [US 3,910,983 A, Process for the production of chloroformic esters](https://patents.google.com/patent/US3910983A/en), 7 October 1975 | Mixing and heat of reaction, col. 2, ll. 14–29; plant description and the diglycol example, col. 3, ll. 1–48 | US patent, see above |
| 5 | SNPE (Bonnard, Ferruccio, Gauthier, Senet), [US 6,696,590 B2, Process for the synthesis of aliphatic, cycloaliphatic or araliphatic chloroformates](https://patents.google.com/patent/US6696590B2/en), 24 February 2004 (the patent `benzyl-chloroformate-1` builds on) | Apparatus, col. 3, l. 35; Examples 2–4 with charges, conditions, yields and product analyses, col. 4, ll. 1–52 | US patent, see above |
| 6 | US EPA, [2024 Chemical Data Reporting public data](https://www.epa.gov/chemical-data-reporting/access-cdr-data) | National production volume, manufacture-import and industrial use files, rows for CAS 79-22-1, 541-41-3 and 75-44-5 | US government data |
| 7 | NOAA, [CAMEO Chemicals, Methyl chloroformate](https://cameochemicals.noaa.gov/chemical/1096) | Only values credited there to US EPA (1998) and the final AEGLs | US government data. Its [terms](https://cameochemicals.noaa.gov/help/reference/terms_and_conditions.htm) reserve data of named third parties, none of which is used |
| 8 | [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), hazardous materials table, entry "Methyl chloroformate", with [49 CFR 172.102](https://www.ecfr.gov/current/title-49/section-172.102) for the special provisions | Columns 3 to 10 of that row: class, UN number, packing group, labels, special provisions, packaging sections, the two aircraft columns and vessel stowage; text of numeric special provision 1 in §172.102(c)(1). Both from the eCFR XML of 1 January 2026 | US federal regulation |
| 9 | CIAAW/IUPAC 2021 abridged standard atomic weights, as recorded in this library's `chemicals/chemicals.yaml` (`source:` of the molar-mass entries). The CIAAW table itself was not read here | C 12.011, H 1.008, O 15.999, Cl 35.45 | Library file, CC BY 4.0 |
| 11 | This library: `coverage.yaml`, `chemicals/chemicals.yaml`, and the process folders and briefs named above | December 2026 | CC BY 4.0 |
| 13 | US Coast Guard, Chemical Hazards Response Information System (CHRIS), [data sheet for methyl chloroformate](https://cameochemicals.noaa.gov/chris/MHC.pdf), June 1999, served by NOAA CAMEO Chemicals | Shipping information §§7.1–7.4, hazard classifications §§8.1–8.8, reactivity §§5.1–5.2, flash point §4.1 | US government data; the CAMEO [terms](https://cameochemicals.noaa.gov/help/reference/terms_and_conditions.htm) reserve data of named third parties, none of which is used |
| 15 | Framochem (a VanDeMark company), [Data sheet Nr 2010 K, Methyl chloroformate](https://framochem.com/wp-content/uploads/2024/12/TDS_Methyl-Chloroformate.pdf), August 2018 | Specification, packaging, flash point, oral LD50 and storage advice, p. 2 | No open licence stated. Facts only, restated in our own form with the source |

### Sources of qualitative statements only

| No. | Source | Used for |
| --- | --- | --- |
| 10 | `pvc-1`, `lca/gaps.csv` and `lca/inventory.csv`, line `feed:INITF` | Names 2-ethylhexyl chloroformate as the precursor of the peroxydicarbonate initiator |
| 12 | Ullmann's Encyclopedia, [Chloroformic Esters](https://doi.org/10.1002/14356007) | Lead only, named in #913. **Not accessed** |
| 14 | LANXESS, [Methylchloroformate product page](https://lanxess.com/en-us/products-and-brands/products/m/methylchloroformate) | That a manufacturer sells the ester, and the uses it names. Its data sheets are behind a login and were not read; no number is taken from this page |
