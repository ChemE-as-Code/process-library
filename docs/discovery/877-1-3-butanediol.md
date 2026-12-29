# 1,3-Butanediol from acetaldehyde (butanediols)

[Issue #877](https://github.com/ChemE-as-Code/process-library/issues/877) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3.
Unreviewed discovery brief. No process ID, tier or maturity is claimed.

**Recommendation: model racemic 1,3-butanediol by aldol addition of acetaldehyde, thermal cracking of the cyclic
trimer, and hydrogenation over Raney nickel.** The library already makes the acetaldehyde, and one Daicel patent
example gives stream compositions from the aldol reactor to the hydrogenated crude [1, 10:17–11:18 and Table 1, 12:1–34].

- That example needs about **1,700 kg acetaldehyde and 42 kg hydrogen per tonne**, with an **ASSUMED** 98 %
  acetaldehyde recovery. The theoretical minimum is 978 kg and 22 kg.
- **Two losses explain most of the gap:** 257 kg of by-product ethanol, and 305 kg of 1,3-butanediol lost in
  the distillation cuts.
- **Settle the trimer cracking step first.** It sets the ethanol make and the size of the acetaldehyde recycle.
- **The balance is open by 52 kg (2.6 %).** The aldol crude in the patent holds less water than was
  charged with the feed and the caustic soda.

These are laboratory results, not plant data. **ASSUMED** marks our own choices, *Calculated* marks arithmetic on this
page, and **OPEN** marks what we could not source. Numbers in brackets point to the [sources](#sources). "10:18" means
column 10, line 18 of a US patent.

## Which butanediol

The encyclopedia record covers a family. Library status was checked in `processes/` and `coverage.yaml`.

| Member | Library status | This brief |
|---|---|---|
| 1,4-Butanediol | Modelled: `1-4-butanediol-1`, Reppe route, Tier 2 | Out |
| 2-Butyne-1,4-diol | Intermediate inside `1-4-butanediol-1`; no entry of its own | Out |
| 2-Butene-1,4-diol | No process, no coverage entry | Out; a possible later child of the Reppe chain |
| **1,3-Butanediol** | No process, no coverage entry | **In** |
| 2,3-Butanediol | No process, no coverage entry | Out; needs its own route study |

The allyl alcohol route to 1,4-butanediol is covered by the
[2-methyl-1,3-propanediol brief](1425-methyl-propane-1-3-diol.md).

## Product, basis and boundary

| Item | Basis | Status |
|---|---|---|
| Product | 1,3-Butanediol (1,3-butylene glycol), C₄H₁₀O₂, CAS 107-88-0 [4] | Defined |
| Stereochemistry | Mixture of R and S. The acetaldehyde route gives both; fermentation gives only R [6] | Sourced |
| Assay | At least 99 % for food use [4, 5] | Sourced |
| Water | At most 0.5 % [4] | Sourced |
| Grade | Low-odour grade for cosmetics. Odour is the commercial difference, and Daicel sells odour-free grades [7, p. 51] | Numerical odour limit **OPEN** |
| Functional unit | **1 t of 1,3-butanediol at the product tank**, counted as pure | Purity of 100 % **ASSUMED** |
| Feed | Acetaldehyde and hydrogen at the battery limit | Defined |
| Inside | Aldol reaction, neutralisation, trimer cracking, acetaldehyde recovery, hydrogenation, distillation, odour treatment | Defined |
| Outside | Acetaldehyde and hydrogen manufacture, by-product upgrading, waste treatment, packing | Defined |
| Capacity | No plant capacity found | **OPEN** |
| Operating hours | 8,000 h/a | **ASSUMED** |

## Routes and demonstrated scale

| Route | What the sources show | Decision |
|---|---|---|
| **Acetaldehyde aldol addition and hydrogenation** | Daicel states that this is the industrial route [1, 1:57–59]. Oxea also calls it conventional [8, 1:17–21], as does the US EPA [6] | **Reference** |
| Sugar fermentation with engineered *E. coli* | Genomatica made "more than 1,500 tons" in total through 2019 [6]. The unit is as EPA prints it; the page does not say whether these are US short tons or metric tons, so it is not converted. Yield, titre and annual capacity: **OPEN** | Variant; pure R product |
| Hydration of 1,3-butylene oxide | Not completed as an industrial process [1, 1:47–48 and 1:52–54] | Not selected |
| Propylene and formaldehyde (Prins) | Low yield [1, 1:49–51 and 1:55–57] | Not selected |

**Commercial evidence for the product.** Daicel makes it at Ohtake and Aboshi, and a new Aboshi plant started in
August 2022 [7, p. 51]. A Daicel briefing of August 2026 estimates its own share of the world market at 29 % in 2025
and shows competitors in the United States, Japan and China [9, p. 24]. It gives no tonnage.

**What is still unverified.** Daicel's investor pages do not state the route used at each site. The link between those
plants and this route rests on the general statements in the patents. Plant capacities are **OPEN**.

## Chemistry

| Step | Reaction |
|---|---|
| Aldol addition | 2 C₂H₄O → C₄H₈O₂ (acetaldol) |
| Trimer formation | C₄H₈O₂ + C₂H₄O → C₆H₁₂O₃ (aldoxane) |
| Trimer cracking | 2 C₆H₁₂O₃ → C₈H₁₆O₄ (paraldol) + 2 C₂H₄O |
| Hydrogenation of paraldol | C₈H₁₆O₄ + 2 H₂ → 2 C₄H₁₀O₂ |
| Hydrogenation of aldoxane | C₆H₁₂O₃ + 2 H₂ → C₄H₁₀O₂ + C₂H₅OH |
| Side reaction | C₄H₈O₂ → C₄H₆O (crotonaldehyde) + H₂O; then C₄H₆O + 2 H₂ → C₄H₉OH (1-butanol) |

**Aldoxane is the key.** The aldol product is mainly this trimer. Hydrogenating it directly turns one acetaldehyde in
three into ethanol [1, 1:66–2:7]. Cracking it first returns that acetaldehyde to the aldol reactor.

## Process steps

Conditions are from Daicel's Example 1 [1, 10:17–11:18]. Each step gives the lines, and names any other source.

1. **Aldol reaction.** 500 g of a 90/10 mixture of acetaldehyde and water is cooled to 15–20 °C. Then 10 g of 0.5 %
   caustic soda is added dropwise, and the mixture is held at 20 °C for 7 h
   [1, 10:19–30]. The general range is 10–30 °C [1, 5:1–2]. Pressure is **OPEN**.
2. **Hold before neutralisation.** The mixture stands for 2 h before any acid is added [1, 10:33–35]. The patent gives
   no temperature for this hold: **OPEN**. Aldol and dehydration reactions can continue here, so the crude analysis
   reflects about 9 h before neutralisation, not 7 h.
3. **Neutralisation and second hold.** Dilute acetic acid to pH 6.2, then another 2 h standing [1, 10:34–37]. The
   strength and amount of the acid are **OPEN**. Mineral acid is avoided because it attacks the equipment [1, 5:3–7].
   The crude analysis is taken after this step [1, 10:38–44].
4. **Trimer cracking.** 80 °C, 760 Torr, 86 min in a continuous flash evaporator [1, 10:38–49; pressure from Table 1,
   12:8]. The distillate is 46.5 % of the feed [1, 10:49–51].
5. **Acetaldehyde recovery.** A column with 20–30 plates [1, 6:29–31] and a reflux ratio of 0.5–2.0 [1, 6:54–56].
   Example 1 ran at ordinary pressure, about 20 °C at the top and 100 °C at the bottom [1, 10:58–67]. A side draw and
   decanter take out crotonaldehyde [1, 6:3–11]. Refined acetaldehyde, with less than 0.1 % crotonaldehyde, goes back
   to step 1 [1, 10:67–11:3].
6. **Hydrogenation.** Raney nickel at 15 % of the liquid, 120 °C, 80 kg/cm², 30 min, batch [1, 11:4–9]. A continuous
   version ran at 135 °C, 140 atm and 80 min in a suspended-catalyst bubble column [2, 29:43–57]. The feed is slightly
   acidified there [2, 29:39–42] to protect the catalyst [2, 17:11–15].
7. **Catalyst filtration and alcohol removal.** Ethanol and butanol go overhead [1, 11:10–11]. A later patent first
   raises the pH to 11 with caustic soda [2, 31:38–41]. Column conditions for the Example 1 crude: **OPEN**. A crude
   with much more butanol was distilled at ambient pressure, 120 °C at the bottom and a reflux ratio of 3 [2, 35:32–43].
8. **Water removal.** Below 100 Torr, preferably 20–60 Torr [1, 9:44–46], with fresh water fed at the top to carry out
   odorous impurities [1, 9:21–28].
9. **Salt removal.** Thin-film evaporator [3, 3:65–66]. About 5 % of the feed volume leaves with the salts [3, 7:41–47].
10. **Heavy-ends column.** 150 °C at the bottom, 20 Torr at the top, 20 plates [2, 31:46–52].
11. **Light-ends column.** 115 °C at the bottom, 15 Torr at the top, reflux ratio 1.5 [2, 28:25–33]. The product
    leaves at the bottom in [3, 8:2–6].

**Optional odour treatment.** After the heavy-ends column, 0.2 % caustic soda at 120 °C with a retention time of 20 [3,
7:56–61], then a second thin-film evaporator [3, 7:62–8:1 and 4:1–2]. The example prints no unit for the 20; minutes is
our reading, from the general range of 5–120 minutes [3, 4:44–45]. Activated carbon is another option [8, 2:33–36].
Neither is in the balance.

## Screening balance per tonne

### Theoretical minimum

2 C₂H₄O + H₂ → C₄H₁₀O₂. *Calculated* with 44.053, 2.016 and 90.122 g/mol: **977.6 kg acetaldehyde and 22.4 kg
hydrogen**. If all aldoxane were hydrogenated without cracking, the need would be 1,466 kg and 44.7 kg, with 511 kg of
ethanol.

### Inputs for the sourced case

| Quantity | Value | Status |
|---|---:|---|
| Aldol crude: acetaldehyde / aldoxane / water / crotonaldehyde / other | 24.88 / 63.74 / 10.46 / 0.30 / 0.62 % | [1, 10:40–44 and Table 1, 12:14–20] |
| Cracker bottoms: aldoxane / paraldol / water / crotonaldehyde / other | 54.50 / 31.35 / 10.56 / 1.63 / 1.95 % | [1, 10:52–57 and Table 1, 12:21–27] |
| Hydrogenated crude: diol / ethanol / water / butanol / heavies / other | 71.14 / 14.00 / 11.42 / 1.63 / 1.62 / 0.19 % | [1, Table 1, 12:28–33] |
| Distillation yield of odourless product | 76.6 % | [1, 11:14–16] |
| Meaning of that yield | Diol in product per diol in the hydrogenated crude | **ASSUMED**; the patent does not define it or say whether it is assay-corrected |
| Crotonaldehyde in the cracker distillate | 3.6 % of the acetaldehyde | **ASSUMED**, from the unrefined recycle of Comparative Example 1 [1, Table 1, 12:12–13] |
| Acetaldehyde recovered from the distillate | 98 % | **ASSUMED**; about 85 % in the [laboratory](#laboratory-acetaldehyde-recovery) (*Calculated*) |
| Aldol charge: acetaldehyde / water / 0.5 % caustic soda solution | 450 / 50 / 10 g | [1, 10:19–28] |
| Water in the recycled acetaldehyde | 10 % | **ASSUMED** equal to the fresh charge. Table 1 gives 12 % for Example 2, which used recovered acetaldehyde [1, 11:24–29 and 12:12] |

### How the numbers follow

All *Calculated*, in kg per tonne of product. "Acetaldehyde equivalents" is the acetaldehyde needed to make a component:
1 kg per kg of aldoxane or paraldol, and 1.257 kg per kg of crotonaldehyde. "Other" is **ASSUMED** to count 1 kg per kg.

| Step | Calculation | Result |
|---|---|---:|
| Hydrogenated crude | 1,000 / (0.7114 × 0.766) | 1,835.1 |
| Hydrogen consumed | One H₂ per diol and per ethanol, two per butanol | 42.1 |
| Cracker bottoms | 1,835.1 − 42.1 | 1,793.0 |
| Aldol crude | 1,793.0 / (1 − 0.465) | 3,351.4 |
| Cracker distillate | 3,351.4 − 1,793.0 | 1,558.4 |
| Acetaldehyde equivalents, aldol crude | From its composition | 3,003.5 |
| Acetaldehyde equivalents, cracker bottoms | From its composition | 1,611.0 |
| Free acetaldehyde in the distillate | (3,003.5 − 1,611.0) less the crotonaldehyde share | 1,332.2 |
| **Acetaldehyde recycled** | 0.98 × 1,332.2 | **1,305.5** |
| **Fresh acetaldehyde** | 3,003.5 − 1,305.5 | **1,697.9** |

### Boundary balance

| In | kg | Out | kg |
|---|---:|---|---:|
| Fresh acetaldehyde | 1,697.9 | 1,3-Butanediol product | 1,000.0 |
| Hydrogen consumed | 42.1 | 1,3-Butanediol in distillation cuts | 305.5 |
| Make-up water to the aldol step | 188.7 | Ethanol | 256.9 |
| 0.5 % caustic soda solution | 66.7 | 1-Butanol | 29.9 |
| Acetic acid, as pure | 0.5 | Heavy ends | 29.7 |
| | | Other | 3.5 |
| | | Water in the hydrogenated crude | 209.6 |
| | | Water from the cracker distillate | 33.4 |
| | | Crotonaldehyde cut, as pure | 48.0 |
| | | Acetaldehyde lost in recovery | 26.6 |
| | | Sodium acetate and water of neutralisation | 0.8 |
| **Total** | **1,995.9** | **Total** | **1,943.9** |

**Open residual: 52.0 kg, or 2.6 % of the input.** It is not fitted to zero. Almost all of it is water missing at the
aldol step.

**Left out of the boundary table:**

- Dilution water of the acetic acid and the extra acid to reach pH 6.2: **OPEN**. The table has only the 0.50 kg that
  neutralises the 0.33 kg of caustic soda in the solution.
- Wash water in the water column: about 232 kg in and out (*Calculated*), at 15 parts per 100 parts of feed
  [3, 7:36–38].
- Hydrogen in excess. The patent charges 6 parts per 100 parts of acetaldols [2, 29:51–53], about 92 kg here. Recycle
  and purge are **OPEN**.
- Raney nickel make-up: **OPEN**.

### Water at the aldol step

The charge is scaled from 450 g acetaldehyde, 50 g water and 10 g caustic solution to 3,003.5 kg of acetaldehyde. All
*Calculated*.

| Water | g in Example 1 | kg/t |
|---|---:|---:|
| With the recycled acetaldehyde | | 145.1 |
| Make-up | | 188.7 |
| Subtotal, 90/10 charge | 50.00 | 333.7 |
| In the caustic solution (99.5 % of 10 g) | 9.95 | 66.4 |
| Formed with crotonaldehyde | 0.39 | 2.6 |
| **Expected in the crude** | **60.34** | **402.7** |
| Reported in the crude, 10.46 % | 52.53 | 350.6 |
| **Unexplained** | **7.8** | **52.2** |

- **The water is short by 13 %.** Water in the dilute acid would make the gap larger; its amount is **OPEN**.
- **The analysis and the charge disagree.** The charge, without acid, holds 88.2 % acetaldehyde and
  11.8 % water. The crude analysis gives 89.6 % acetaldehyde equivalents and 10.5 % water. Analytical error,
  evaporation or water counted in another component could explain this. The patent does not say.
- **Effect of the choice of basis.** The table matches acetaldehyde. If the total mass of charge and crude is matched
  instead, fresh acetaldehyde falls from 1,698 to 1,652 kg, but then 46 kg of acetaldehyde equivalents appear from
  nowhere and 46 kg of water is still missing.

### Other residuals

| Step | Difference | Meaning |
|---|---:|---|
| Cracker | −0.2 kg | Rounding. The step closes **by construction**: the distillate composition is found by difference, so this is no independent check. It includes 17.3 kg of water formed with 67 kg of crotonaldehyde |
| Hydrogenation, acetaldehyde equivalents | 1,611 kg in, 1,591 kg out | 20 kg, or 1.3 %, missing from the products |
| Hydrogenation, water | 189 kg in, 210 kg out | 20 kg of extra water that the listed reactions do not explain |

The two hydrogenation differences cancel in the total mass, so the boundary table does not show them.

### Conversion and selectivity

The patent states no selectivity. These values are *Calculated* from its analyses, as shares of acetaldehyde equivalents.

| Step | Quantity | Value |
|---|---|---:|
| Aldol, both holds included | Conversion of acetaldehyde: 1 − 24.88 / 89.62 | 72.2 % |
| | Selectivity to aldoxane: 63.74 / (89.62 − 24.88) | 98.5 % |
| | Selectivity to crotonaldehyde / other | 0.6 / 1.0 % |
| Hydrogenation, per equivalent in the cracker bottoms | To 1,3-butanediol / ethanol / 1-butanol | 79.2 / 15.2 / 2.2 % |
| | To heavies and other / not accounted for | 2.1 / 1.3 % |
| Whole process, with recycle | 1,3-Butanediol formed per fresh acetaldehyde | 75.2 % |
| | 1,3-Butanediol in the product per fresh acetaldehyde (977.6 / 1,697.9) | 57.6 % |

The aldol values assume that the crude analysis is complete, although its water does not match the charge. The
whole-process values also depend on the assumed 98 % recovery. Selectivity in a continuous plant, and its change with
conversion, temperature and catalyst age: **OPEN**.

### Laboratory acetaldehyde recovery

Example 1 collects 192 g of refined acetaldehyde [1, 10:67–11:1]. All steps are *Calculated*.

| Step | Calculation | Result |
|---|---|---:|
| Crude, without the unknown acid | 500 + 10 | 510 g |
| Distillate | 0.465 × 510 | 237.2 g |
| Acetaldehyde in the distillate | 510 × 1,332.2 / 3,351.4, from the table above | 202.7 g |
| Acetaldehyde in the refined product, at 10 % water (**ASSUMED**) | 0.90 × 192 | 172.8 g |
| **Recovery** | 172.8 / 202.7 | **85 %** |

- The patent gives no water content for the 192 g. At 12 % water the recovery is 83 %; if it were dry, 95 %.
- Scaling to the 450 g charged instead of the 510 g total gives 87 %.
- The 202.7 g also depends on the **ASSUMED** crotonaldehyde content of the distillate.
- Samples and handling losses are not reported. The 85 % is one laboratory batch, so the balance uses an
  **ASSUMED** 98 % for a plant and shows 85 % as a sensitivity.

### Where the hydrogen goes

| Use | kg H₂ |
|---|---:|
| Diol in the product | 22.4 |
| Diol lost in the cuts | 6.8 |
| Ethanol | 11.2 |
| Butanol | 1.6 |
| **Total** | **42.1** |

The parts are rounded.

### Sensitivity

One input is changed at a time. All results are *Calculated*.

| Case | Acetaldehyde, kg | Hydrogen, kg | Ethanol, kg |
|---|---:|---:|---:|
| **Reference** | **1,698** | **42** | **257** |
| Distillation yield 65.0 % [1, 11:51–58] | 2,001 | 50 | 303 |
| Distillation yield 90 % [2, 31:54–55] | 1,445 | 36 | 219 |
| Acetaldehyde recovery 85 %, the laboratory value | 1,871 | 42 | 257 |
| Acetaldehyde recovery 99.5 % (**ASSUMED**) | 1,678 | 42 | 257 |
| Aldol step matched on total mass instead of acetaldehyde | 1,652 | 42 | 257 |
| Crotonaldehyde 1 % of the acetaldehyde (**ASSUMED**) | 1,656 | 42 | 257 |

The 90 % figure is the recovery of a 99.2 % distillate from the heavy-ends column [2, 31:46–55]. That example has no
light-ends column, so it is an optimistic limit. Its hydrogenated crude is also better: 85 % diol and 8 % ethanol [2,
31:33–36], or about 94 kg of ethanol per tonne of diol formed, against 197 kg in the reference.

**More complete cracking means less ethanol.** The table applies the reactions above to four measured cracker bottoms
[1, Table 1, 12:6–27, and Table 2, 12:57–65].

| Cracking conditions | Aldoxane / paraldol in bottoms, % | Ethanol per tonne of diol formed, kg |
|---|---:|---:|
| Example 1: 80 °C, 760 Torr, 86 min | 54.5 / 31.4 | 274 (measured crude: 197) |
| Example 2: 75 °C, 760 Torr, 86 min | 41.4 / 44.1 | 197 (measured crude: 161) |
| Example 5: 85 °C, 760 Torr, 60 min | 34.8 / 41.7 | 183 |
| Example 4: 85 °C, 470 Torr, 60 min | 13.4 / 63.7 | 63 |

- **The measured crudes hold less ethanol than the reactions predict; the cause is OPEN.** The patent gives no
  explanation. For Example 1 the reactions give 341 kg of ethanol and 1,241 kg of diol per tonne of product; the measured
  crude gives 257 kg and 1,306 kg (*Calculated*). Cracking of aldoxane during hydrogenation would not by itself explain
  this: the acetaldehyde it releases also gives one ethanol per aldoxane when hydrogenated. Telling a further reaction,
  a loss of acetaldehyde and an analytical error apart needs data that the patent does not report.
- Harder cracking may cost quality. The distillation yield fell to 65.0 % when the cracker ran at 85 °C [1, 11:51–58].
- Little water makes the bottoms too viscous or lets them crystallise, so about 20 % water is preferred
  [1, 7:42–58 and Table 2, 12:62–66].

**The patent is not fully consistent.** Its text gives 200 and 280 parts of alcohols per 1,000 parts of diol for
Examples 1 and 2 [1, 11:16–18 and 11:32–33]. Its table [1, 12:28–33] gives 220 and 186 (*Calculated*). This brief uses
the table.

## By-products and wastes

| Stream | kg/t | Outlet |
|---|---:|---|
| Ethanol, wet | 257 | Possible sale after drying; aldehyde content **OPEN** |
| 1-Butanol | 30 | Possible sale. Daicel treats and redistils it, and also converts it to butyl acetate [2, 35:44–36:17 and 36:19–40] |
| 1,3-Butanediol in the cuts | 305 | Partly recoverable by recycling or sale as a lower grade. Measured split **OPEN**; the [energy estimate](#energy) assumes one |
| Crotonaldehyde cut | 48 | Sale or incineration; composition **OPEN** |
| Heavy ends | 30 | Fuel or incineration, with the salts |
| Sodium acetate | 0.7 | Leaves with the heavy ends |
| Waste water | about 475 | Crude water 210, distillate water 33 and wash water 232; up to 52 more if the missing aldol water is real. Organic load **OPEN** |
| Spent Raney nickel | **OPEN** | Metal recovery |

**Allocation question.** If ethanol, butanol or crotonaldehyde is sold, the plant has several products. Whether to use
system expansion or an allocation by mass, energy or price is left to the process entry.

## Energy

No open source gives measured energy use. Steam, power, cooling and vacuum duty are therefore **OPEN**. The figures below
are a screening estimate.

**Heat to evaporate the main streams: about 5.4–6.6 GJ/t** (*Calculated*, with the assumptions below). Each duty is
mass × enthalpy of vaporisation × (1 + R), where R is the reflux ratio.

| Duty | Evaporated, kg | Reflux ratio R | GJ/t |
|---|---|---|---:|
| Cracker overhead | 1,332 acetaldehyde, 178 water, 48 crotonaldehyde | 0, **ASSUMED** | 1.21 |
| Acetaldehyde column | 1,306 acetaldehyde | 0.5–2.0 [1, 6:54–56] | 1.15–2.29 |
| Alcohol column | 257 ethanol, 30 butanol | 0, **ASSUMED** | 0.24 |
| Water column | 442 water | 0, **ASSUMED** | 1.00 |
| Salt evaporator | 1,240.2 diol | 0, **ASSUMED** | 0.88 |
| Heavy-ends column | 1,111.1 diol | 0, **ASSUMED** | 0.79 |
| Light-ends column | 111.1 diol | 0.5–2.0 [3, 5:39–40]; one example uses 1.5 [2, 28:30] | 0.12–0.24 |

**Diol through the distillation.** The duties use the same 305.5 kg/t of lost diol as the
[boundary balance](#boundary-balance). The patent gives only the total, so the split is **ASSUMED**; kg/t, *Calculated*.

| Step | Diol in | Diol lost | Diol onward | Basis of the loss |
|---|---:|---:|---:|---|
| Alcohol and water columns | 1,305.5 | 0 | 1,305.5 | **ASSUMED** |
| Salt evaporator | 1,305.5 | 65.3, in the bottoms | 1,240.2, overhead | 5 % of the feed, from the cut in [3, 7:41–47] |
| Heavy-ends column | 1,240.2 | 129.1, in the bottoms | 1,111.1, overhead | By difference, 10.4 % of the feed |
| Light-ends column | 1,111.1 | 111.1, overhead | 1,000.0, bottom product | 10 % of the feed, from the cut in [3, 8:2–6] |
| **Total** | | **305.5** | | 1,305.5 − 1,000.0 |

The cuts are treated as pure diol, by mass. The heavy-ends loss is fitted so that the balance closes, so it is no
independent check. The patents take larger heavy-ends cuts, 15 % [2, 28:22–25] and 20 % [3, 7:48–53] of the feed, but
those cuts also hold other material.

No source supports these simplifications. All are **ASSUMED**:

- Reflux is zero where no ratio was found for this crude. Real columns need reflux, so these duties are lower limits. For
  the alcohol column, the ratio of 3 used on a different crude [2, 35:41–43] would add 0.7 GJ/t (*Calculated*).
- The diol loss is split as in the table above. Moving it to a later step raises the duties, and moving it to an earlier
  step lowers them.
- Overheads are pure: water that boils with the alcohols or with the recycled acetaldehyde is left out.
- Enthalpies of vaporisation are taken at the temperatures listed below, not at the operating temperatures and pressures.
- Heat losses, preheating, the heat of cracking and heat integration are zero.

The true demand could be well above this range. It must not be used as an inventory value.

**Heat released by reaction: about 2.3 GJ/t** (*Calculated*). **ASSUMED:** all species are pure liquids at 298 K except
hydrogen gas, mixing heat is zero, and the reactions for by-product heavies and crotonaldehyde are left out.

| Overall reaction | kJ/mol | kmol/t | GJ/t |
|---|---:|---:|---:|
| 2 C₂H₄O + H₂ → 1,3-butanediol | −116.6 | 14.49 | −1.69 |
| C₂H₄O + H₂ → ethanol | −84.8 | 5.58 | −0.47 |
| 2 C₂H₄O + 2 H₂ → 1-butanol + H₂O | −228.7 | 0.40 | −0.09 |

The split between the aldol reactor and the hydrogenation reactor is **OPEN**. It matters for safety, because the aldol
reactor must stay near 20 °C.

**Property methods.** Python packages `chemicals` 1.5.2 and `thermo` 0.6.1 [10].

- Enthalpy of vaporisation, kJ/mol: acetaldehyde 25.79 at 293 K, 1-butanol 43.11 at 391 K and 1,3-butanediol 63.73 at
  393 K (`DIPPR_PERRY_8E`, Perry's Handbook, 8th edition); ethanol 39.18 at 351 K and water 40.66 at 373 K
  (`HEOS_FIT`, fits to reference equations of state); crotonaldehyde 33.45 at 375 K (`MORGAN_KOBAYASHI`, an estimate).
- Liquid enthalpy of formation, kJ/mol: acetaldehyde −192.2, 1,3-butanediol −501.0 and 1-butanol −327.3 (`CRC`, CRC
  Handbook); ethanol −277.03 and water −285.83 (`ATCT_L`, Active Thermochemical Tables).

## Library links

| Input or outlet | Library entry | Check |
|---|---|---|
| Acetaldehyde | `acetaldehyde-1` | 99.9 wt% with only water as impurity, which is **ASSUMED** there. Crotonaldehyde leaves in a side draw. Example 1 used feed with no detectable crotonaldehyde [1, 10:24–25], so a limit must be added |
| Hydrogen | `hydrogen-1` | 99.9 mol% at 2,850 kPa(a). Above the 99.5 % that Daicel prefers [2, 8:33–35], but it needs compression to 80–140 bar |
| Caustic soda | `chlor-alkali-1` | 50 wt% solution; dilute to 0.5 % |
| Acetic acid | `acetic-acid-1` | Small amount |
| Raney nickel | None | Used by other entries but no producer in the library |
| Crotonaldehyde | [Sorbic acid brief](813-sorbic-acid.md) | Uses crotonaldehyde; the quality of this cut is not known |

**Users of the product:** none found in the library. `polyester-polyols-1` uses 1,4-butanediol and ethylene glycol.
1,3-Butanediol has no entry in `chemicals/chemicals.yaml` yet.

## Hazards

These points come from the sources. This is not a safety assessment, and no claim is made that the process is safe.

| Hazard | What the source says |
|---|---|
| Acetaldehyde fire | Boils at 20.2 °C and is extremely flammable [11]. Flash point −36 °F (−38 °C, closed cup), flammable limits 4–60 % in air [12] |
| Acetaldehyde peroxides | Forms explosive peroxides in contact with air [11] |
| Acetaldehyde polymerisation | May polymerise with acids or alkaline hydroxides when trace metals such as iron are present, with fire and explosion hazard [11]. This is a contamination hazard, in storage as well as in the plant, and not the intended reaction |
| Runaway aldol addition | The intended reaction, with caustic soda as catalyst. Acetaldehyde condenses with vigorous heat release in contact with strong bases [17]. The source does not name the aldol product or report a runaway. Evidence for a runaway under these conditions is **OPEN**: no heat-release rate, adiabatic temperature rise or onset temperature was found |
| Crotonaldehyde | Fatal if inhaled or in contact with skin [13]. Immediately dangerous at 50 ppm; may polymerise or condense with heat release in contact with alkalis, amines or acids [14] |
| Hydrogen | Flammable limits 4–75 % in air [15]. The reactor runs at 80 kg/cm² [1, 11:8] to 140 atm [2, 29:55–56] |
| 1,3-Butanediol | Combustible, flash point 121 °C [16]. It decomposes above 200 °C, which spoils the odour [1, 8:55–59] |

**The two acetaldehyde hazards are separate.** Keeping metals and contaminants out addresses the first. The second
depends on cooling, caustic dosing and unreacted acetaldehyde in the reactor, even with clean feed.

A later study needs at least the aldol heat release and accumulation, loss of cooling, backflow of caustic into
acetaldehyde storage, inerting, and Raney nickel handling.

## Open points

1. **Cracker design:** the trade-off between ethanol, crotonaldehyde and product odour, and why the measured crudes hold
   less ethanol than the reactions predict.
2. **Definition of the 76.6 % distillation yield** and where the lost diol goes. The split used for the energy estimate is
   **ASSUMED**.
3. **Aldol kinetics, selectivity and heat release** in a continuous reactor, with calorimetry for a **runaway aldol
   addition**, and the **missing 52 kg of water** in Example 1.
4. **Acetaldehyde recovery** and crotonaldehyde content of the recycle in continuous operation.
5. **Hydrogen** excess, recycle and purge, and **catalyst** life.
6. **Plant capacity**, and the route used at each named site.
7. **Measured steam, power and cooling.**
8. **Odour specification** as a number, and the chosen odour treatment.
9. **By-product outlets** and the allocation.
10. **Fermentation:** yield, titre and recovery energy, for a fair route comparison.

**A Tier 2 entry would still need:** vapour–liquid data for acetaldehyde, water, crotonaldehyde, aldoxane and paraldol;
a model for the reversible aldoxane–paraldol system; a flowsheet with closed recycles; column and reactor sizing;
an inventory; chemical registry entries; and a named review.

**Next deliverable:** a block flow diagram and stream table for the reference case, run with the cracker bottoms of
Examples 1, 2 and 4.

## Sources

"Read" means the cited passage was opened for this brief on 2026-12-29. Facts are restated in our own words. No
third-party text, table or drawing is reproduced. Column and line numbers were read from the printed patent pages
and may be off by a line or two.

| # | Source and passage | Access and reuse |
|---|---|---|
| 1 | [US 5,345,004](https://patents.google.com/patent/US5345004A/en), Process for the preparation of 1,3-butylene glycol, Daicel Chemical Industries, 1994: columns 1–13, with Examples 1–8 and Tables 1 and 2 | Public US patent, read. Facts only; no open licence claimed |
| 2 | [US 6,900,360 B2](https://patents.google.com/patent/US6900360B2/en), High-purity 1,3-butylene glycol, Daicel Chemical Industries, 2005: 8:29–35, 17:11–15 and Examples 2-1, 3-1, 4-1, 6-1 and 6-2 in columns 27–36 | As 1 |
| 3 | [US 6,376,725 B1](https://patents.google.com/patent/US6376725B1/en), 1,3-Butylene glycol of high purity, Daicel Chemical Industries, 2002: columns 3–5 and Example 1, 7:20–8:26 | As 1 |
| 4 | JECFA, [Butan-1,3-diol specification](https://www.fao.org/fileadmin/user_upload/jecfa_additives/docs/Monograph1/Additive-066.pdf), FAO, revised 2004 | Open, read. Copyrighted, single facts only |
| 5 | [21 CFR 173.220](https://www.govinfo.gov/link/cfr/21/173?sectionnum=220&link-type=xml), 1,3-Butylene glycol, US Government Publishing Office | US government work, read |
| 6 | US EPA, [Green Chemistry Challenge: 2020 Greener Synthetic Pathways Award](https://www.epa.gov/greenchemistry/green-chemistry-challenge-2020-greener-synthetic-pathways-award), Genomatica | US government work, read |
| 7 | Daicel, [Corporate summary for investors](https://www.daicel.com/en/ir/library/pdf/investor_2025_e.pdf), November 2025, p. 51 | Open, read. Copyrighted, single facts only |
| 8 | [US 8,445,733 B1](https://patents.google.com/patent/US8445733B1/en), 1,3 Butylene glycol with reduced odor, Oxea Bishop, 2013: 1:17–21 and 2:33–36 | As 1 |
| 9 | Daicel, [Materials business briefing](https://pdf.irpocket.com/C4202/xoA3/tx0r/cZFl/t0nI.pdf), 21 August 2026, p. 24 | As 7 |
| 10 | Caleb Bell and contributors, [chemicals 1.5.2](https://pypi.org/project/chemicals/1.5.2/) and [thermo 0.6.1](https://pypi.org/project/thermo/0.6.1/) | MIT licence, run for this brief |
| 11 | ILO and WHO, [ICSC 0009, Acetaldehyde](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_version=2&p_card_id=0009), 2003 | Open, read. Terms: see [ICSC reuse](#icsc-reuse-terms) |
| 12 | US Coast Guard, [CHRIS sheet AAD, acetaldehyde](https://cameochemicals.noaa.gov/chris/AAD.pdf), June 1999, items 4.1 and 4.2 | US government work, read |
| 13 | ILO and WHO, [ICSC 0241, Crotonaldehyde](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_version=2&p_card_id=0241) | As 11 |
| 14 | US Coast Guard, [CHRIS sheet CTA, crotonaldehyde](https://cameochemicals.noaa.gov/chris/CTA.pdf), June 1999, items 3.13 and 5.5 | As 12 |
| 15 | NOAA, [CAMEO Chemicals, hydrogen](https://cameochemicals.noaa.gov/chemical/8729) | As 12 |
| 16 | ILO and WHO, [ICSC 1182, 1,3-Butanediol](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_version=2&p_card_id=1182), 1997 | As 11 |
| 17 | NOAA, [CAMEO Chemicals, acetaldehyde](https://cameochemicals.noaa.gov/chemical/2269), Reactivity Profile | As 12 |

### ICSC reuse terms

Checked on 2026-12-29 for sources 11, 13 and 16.

- **The cards:** each one carries "© ILO and WHO 2021" and "All rights reserved". None names an open licence.
- **ILO:** its [rights and permissions page](https://www.ilo.org/rights-and-permissions) applies CC BY 4.0 to works
  published from 3 May 2023, unless otherwise indicated. Earlier works do not get that licence automatically, and the
  copyright notice of each work decides. The cards' notice is dated 2021 (the years in the source table are their
  review dates), so CC BY 4.0 is not claimed.
- **WHO:** its [copyright page](https://www.who.int/about/policies/publishing/copyright) uses CC BY-NC-SA 3.0 IGO for its
  open publications and asks for permission for commercial use. That would not fit this library's CC BY 4.0 either.
- **Result:** the cards are not openly licensed. This brief restates a few single facts in its own words, with the
  source. It copies no card text, layout or data set. Any wider use needs permission from ILO and WHO.

Ullmann's article on [butanediols, butenediol and butynediol](https://doi.org/10.1002/14356007.a04_455.pub2) is named
only as the coverage record. Nothing in this brief is taken from it.
