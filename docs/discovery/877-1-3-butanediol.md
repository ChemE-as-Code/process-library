# 1,3-Butanediol from acetaldehyde (butanediols)

[Issue #877](https://github.com/ChemE-as-Code/process-library/issues/877) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3.
Unreviewed discovery brief. No process ID, tier or maturity is claimed.

**Recommendation: model racemic 1,3-butanediol by aldol addition of acetaldehyde, thermal cracking of the cyclic
trimer, and hydrogenation over Raney nickel.** The library already makes the acetaldehyde, and one Daicel patent
example gives stream compositions from the aldol reactor to the hydrogenated crude [1, Example 1].

- That example needs about **1,700 kg acetaldehyde and 42 kg hydrogen per tonne**. The theoretical minimum is 978 kg
  and 22 kg.
- **Two losses explain most of the gap:** 257 kg of by-product ethanol, and 305 kg of 1,3-butanediol lost in
  the distillation cuts.
- **Settle the trimer cracking step first.** It sets the ethanol make and the size of the acetaldehyde recycle.

These are laboratory results, not plant data. **ASSUMED** marks our own choices, *Calculated* marks arithmetic on this
page, and **OPEN** marks what we could not source. Numbers in brackets point to the [sources](#sources). "10:18" means
column 10, line 18.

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
| **Acetaldehyde aldol addition and hydrogenation** | Daicel states that this is the industrial route [1, 1:52–53]. Oxea also calls it conventional [8, Background], as does the US EPA [6] | **Reference** |
| Sugar fermentation with engineered *E. coli* | Genomatica made more than 1,500 t in total through 2019 [6]. Yield, titre and annual capacity: **OPEN** | Variant; pure R product |
| Hydration of 1,3-butylene oxide | Not completed as an industrial process [1, 1:45–47] | Not selected |
| Propylene and formaldehyde (Prins) | Low yield [1, 1:48–49] | Not selected |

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
three into ethanol [1, 1:66–2:8]. Cracking it first returns that acetaldehyde to the aldol reactor.

## Process steps

Conditions are from Daicel's Example 1 [1, 10:18–11:18] unless another source is given.

1. **Aldol reaction.** Acetaldehyde with 10 % water and a little 0.5 % caustic soda, 20 °C, 7 h. The general range is
   10–30 °C [1, 5:2–3]. Pressure is **OPEN**. The crude holds 24.9 % free acetaldehyde and 63.7 % aldoxane, so about
   72 % of the acetaldehyde has reacted (*Calculated*).
2. **Neutralisation.** Dilute acetic acid to pH 6.2, then 2 h standing. Mineral acid is avoided because it attacks the
   equipment [1, 5:4–8].
3. **Trimer cracking.** 80 °C, 760 Torr, 86 min in a continuous flash evaporator. The distillate is 46.5 % of the feed.
4. **Acetaldehyde recovery.** A column with 20–30 plates and a reflux ratio of 0.5–2.0 [1, column 6]. A side draw and
   decanter take out crotonaldehyde. Refined acetaldehyde, with less than 0.1 % crotonaldehyde, goes back to step 1.
5. **Hydrogenation.** Raney nickel at 15 % of the liquid, 120 °C, 80 kg/cm², 30 min, batch. A continuous version ran at
   135 °C, 140 atm and 80 min in a suspended-catalyst bubble column [2, Example 3-1]. The feed is slightly acidified
   there to protect the catalyst.
6. **Catalyst filtration and alcohol removal.** Ethanol and butanol go overhead. A later patent first raises the pH to
   11 with caustic soda [2, Example 4-1]. Column conditions for this step: **OPEN**.
7. **Water removal.** Below 100 Torr, preferably 20–60 Torr, with fresh water fed at the top to carry out odorous
   impurities [1, 9:21–25 and 9:45–48].
8. **Salt removal.** Thin-film evaporator. About 5 % of the feed leaves with the salts [3, Example 1].
9. **Heavy-ends column.** 150 °C at the bottom, 20 Torr at the top, 20 plates [2, Example 4-1].
10. **Light-ends column.** 115 °C at the bottom, 15 Torr at the top, reflux ratio 1.5 [2, Example 2-1]. The product
    leaves at the bottom in [3, Example 1].

**Optional odour treatment.** After the heavy-ends column, 0.2 % caustic soda at 120 °C for 20 min, then a second
thin-film evaporator [3, Example 1]. Activated carbon is another option [8]. Neither is in the balance.

## Screening balance per tonne

### Theoretical minimum

2 C₂H₄O + H₂ → C₄H₁₀O₂. *Calculated* with 44.053, 2.016 and 90.122 g/mol: **977.6 kg acetaldehyde and 22.4 kg
hydrogen**. If all aldoxane were hydrogenated without cracking, the need would be 1,466 kg and 44.7 kg, with 511 kg of
ethanol.

### Inputs for the sourced case

| Quantity | Value | Status |
|---|---:|---|
| Aldol crude: acetaldehyde / aldoxane / water / crotonaldehyde / other | 24.88 / 63.74 / 10.46 / 0.30 / 0.62 % | [1, Table 1, Example 1] |
| Cracker bottoms: aldoxane / paraldol / water / crotonaldehyde / other | 54.50 / 31.35 / 10.56 / 1.63 / 1.95 % | As above |
| Hydrogenated crude: diol / ethanol / water / butanol / heavies / other | 71.14 / 14.00 / 11.42 / 1.63 / 1.62 / 0.19 % | As above |
| Distillation yield of odourless product | 76.6 % | [1, 11:16–17] |
| Meaning of that yield | Diol in product per diol in the hydrogenated crude | **ASSUMED**; the patent does not define it or say whether it is assay-corrected |
| Crotonaldehyde in the cracker distillate | 3.6 % of the acetaldehyde | **ASSUMED**, from the unrefined recycle of Comparative Example 1 [1, Table 1] |
| Acetaldehyde recovered from the distillate | 98 % | **ASSUMED**; about 85 % in the laboratory (*Calculated*) |
| Water in the recycled acetaldehyde | 10 % | [1, Table 1, Example 1] |

### How the numbers follow

All *Calculated*, in kg per tonne of product. "Other" is counted as acetaldehyde.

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
| Acetaldehyde | 1,697.9 | 1,3-Butanediol product | 1,000.0 |
| Hydrogen consumed | 42.1 | 1,3-Butanediol in distillation cuts | 305.5 |
| Water to the aldol step | 202.9 | Ethanol | 256.9 |
| | | 1-Butanol | 29.9 |
| | | Heavy ends | 29.7 |
| | | Other | 3.5 |
| | | Water in the hydrogenated crude | 209.6 |
| | | Water from the cracker distillate | 16.2 |
| | | Crotonaldehyde cut, as pure | 48.0 |
| | | Acetaldehyde lost in recovery | 26.6 |
| **Total** | **1,942.9** | **Total** | **1,925.9** |

**Open residual: 17.0 kg, or 0.9 % of the input.** It is not fitted to zero. It arises at the cracker, where the stated
distillate mass is larger than the acetaldehyde, crotonaldehyde and water that the two analyses account for. A second check at
the hydrogenation step finds 1,611 kg of acetaldehyde equivalents going in and 1,591 kg coming out, a gap of 1.3 %.

The overall yield on acetaldehyde is 57.6 % (*Calculated*: 977.6 / 1,697.9).

**Left out of the table:**

- Caustic soda 0.33 kg, neutralised by 0.50 kg acetic acid to 0.68 kg sodium acetate (*Calculated* from 10 g of 0.5 %
  solution per 450 g acetaldehyde). The extra acid to reach pH 6.2 is **OPEN**.
- Wash water in the water column: about 232 kg in and out (*Calculated*), at 15 parts per 100 parts of feed
  [3, Example 1].
- Hydrogen in excess. The patent charges 6 parts per 100 parts of acetaldols [2, Example 3-1], about 92 kg here. Recycle and purge
  are **OPEN**.
- Raney nickel make-up: **OPEN**.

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
| Distillation yield 65.0 % [1, Example 3] | 2,001 | 50 | 303 |
| Distillation yield 90 % [2, Example 4-1] | 1,445 | 36 | 219 |
| Acetaldehyde recovery 85 % | 1,871 | 42 | 257 |
| Acetaldehyde recovery 99.5 % (**ASSUMED**) | 1,678 | 42 | 257 |
| Crotonaldehyde 1 % of the acetaldehyde (**ASSUMED**) | 1,656 | 42 | 257 |

The 90 % figure is the recovery of a 99.2 % distillate from the heavy-ends column. That example has no light-ends column, so it is
an optimistic limit. Its hydrogenated crude is also better: 85 % diol and 8 % ethanol, or about 94 kg of ethanol per
tonne of diol formed, against 197 kg in the reference.

**More complete cracking means less ethanol.** The table applies the reactions above to four measured cracker bottoms
[1, Tables 1 and 2].

| Cracking conditions | Aldoxane / paraldol in bottoms, % | Ethanol per tonne of diol formed, kg |
|---|---:|---:|
| Example 1: 80 °C, 760 Torr, 86 min | 54.5 / 31.4 | 274 (measured crude: 197) |
| Example 2: 75 °C, 760 Torr, 86 min | 41.4 / 44.1 | 197 (measured crude: 161) |
| Example 5: 85 °C, 760 Torr, 60 min | 34.8 / 41.7 | 183 |
| Example 4: 85 °C, 470 Torr, 60 min | 13.4 / 63.7 | 63 |

- The measured crudes hold less ethanol than the reactions predict. Some aldoxane probably cracks during hydrogenation.
- Harder cracking may cost quality. The distillation yield fell to 65.0 % when the cracker ran at 85 °C [1, Example 3].
- Little water makes the bottoms too viscous or lets them crystallise, so about 20 % water is preferred
  [1, Table 2 and column 7].

**The patent is not fully consistent.** Its text gives 200 and 280 parts of alcohols per 1,000 parts of diol for
Examples 1 and 2. Its table gives 220 and 186 (*Calculated*). This brief uses the table.

## By-products and wastes

| Stream | kg/t | Outlet |
|---|---:|---|
| Ethanol, wet | 257 | Possible sale after drying; aldehyde content **OPEN** |
| 1-Butanol | 30 | Possible sale. Daicel treats and redistils it, and also converts it to butyl acetate [2, Examples 6-1 and 6-2] |
| 1,3-Butanediol in the cuts | 305 | Partly recoverable by recycling or sale as a lower grade; split **OPEN** |
| Crotonaldehyde cut | 48 | Sale or incineration; composition **OPEN** |
| Heavy ends | 30 | Fuel or incineration, with the salts |
| Sodium acetate | 0.7 | Leaves with the heavy ends |
| Waste water | about 458 | Crude water, distillate water and wash water; organic load **OPEN** |
| Spent Raney nickel | **OPEN** | Metal recovery |

**Allocation question.** If ethanol, butanol or crotonaldehyde is sold, the plant has several products. Whether to use
system expansion or an allocation by mass, energy or price is left to the process entry.

## Energy

No open source gives measured energy use. Steam, power, cooling and vacuum duty are therefore **OPEN**. The figures below
are a screening estimate.

**Heat to evaporate the main streams: about 5.5–6.8 GJ/t.** Each duty is mass × enthalpy of vaporisation. A column with a
stated reflux ratio R is multiplied by (1 + R).

| Duty | Evaporated, kg | GJ/t |
|---|---|---:|
| Cracker overhead | 1,332 acetaldehyde, 161 water, 48 crotonaldehyde | 1.17 |
| Acetaldehyde column, R = 0.5–2.0 | 1,306 acetaldehyde | 1.15–2.29 |
| Alcohol column, no reflux | 257 ethanol, 30 butanol | 0.24 |
| Water column, no reflux | 442 water | 1.00 |
| Salt evaporator | 1,306 diol | 0.92 |
| Heavy-ends column, no reflux | 1,306 diol | 0.92 |
| Light-ends column, R = 0.5–2.0 | 131 diol, a 10 % cut | 0.14–0.28 |

Not included: preheating, the heat of cracking, reflux where the ratio is not known, water that boils with the alcohols, and heat
integration. The true demand could be well above this range.

**Heat released by reaction: about 2.3 GJ/t.**

| Overall reaction, liquid phase at 298 K | kJ/mol | kmol/t | GJ/t |
|---|---:|---:|---:|
| 2 C₂H₄O + H₂ → 1,3-butanediol | −116.6 | 14.49 | −1.69 |
| C₂H₄O + H₂ → ethanol | −84.8 | 5.58 | −0.47 |
| 2 C₂H₄O + 2 H₂ → 1-butanol + H₂O | −228.7 | 0.40 | −0.09 |

The split between the aldol reactor and the hydrogenation reactor is **OPEN**. It matters for safety, because the aldol reactor must
stay near 20 °C.

**Property methods.** Python packages `chemicals` 1.5.2 and `thermo` 0.6.1 [10].

- Enthalpy of vaporisation, kJ/mol: acetaldehyde 25.79 at 293 K, 1-butanol 43.11 at 391 K and 1,3-butanediol 63.73 at
  393 K (`DIPPR_PERRY_8E`, Perry's Handbook, 8th edition); ethanol 39.18 at 351 K and water 40.66 at 373 K
  (`HEOS_FIT`, fits to reference equations of state); crotonaldehyde 33.45 at 375 K (`MORGAN_KOBAYASHI`, an estimate).
- Liquid enthalpy of formation, kJ/mol: acetaldehyde −192.2, 1,3-butanediol −501.0 and 1-butanol −327.3 (`CRC`, CRC
  Handbook); ethanol −277.03 and water −285.83 (`ATCT_L`, Active Thermochemical Tables).

## Library links

| Input or outlet | Library entry | Check |
|---|---|---|
| Acetaldehyde | `acetaldehyde-1` | 99.9 wt% with only water as impurity, which is **ASSUMED** there. Crotonaldehyde leaves in a side draw. Example 1 used feed with no detectable crotonaldehyde, so a limit must be added |
| Hydrogen | `hydrogen-1` | 99.9 mol% at 2,850 kPa(a). Above the 99.5 % that Daicel prefers [2, "Hydrogen"], but it needs compression to 80–140 bar |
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
| Runaway reaction | May polymerise with acids or alkaline hydroxides when trace metals such as iron are present, with fire and explosion hazard [11]. Caustic soda is the catalyst here |
| Crotonaldehyde | Fatal if inhaled or in contact with skin [13]. Immediately dangerous at 50 ppm; may polymerise or condense with heat release in contact with alkalis, amines or acids [14] |
| Hydrogen | Flammable limits 4–75 % in air [15]. The reactor runs at 80 kg/cm² to 140 atm |
| 1,3-Butanediol | Combustible, flash point 121 °C [16]. It decomposes above 200 °C, which spoils the odour [1, column 8] |

A later study needs at least the aldol heat release and accumulation, loss of cooling, backflow of caustic into
acetaldehyde storage, inerting, and Raney nickel handling.

## Open points

1. **Cracker design:** the trade-off between ethanol, crotonaldehyde and product odour.
2. **Definition of the 76.6 % distillation yield** and where the lost diol goes.
3. **Aldol kinetics and heat release** in a continuous reactor.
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
| 1 | [US 5,345,004](https://patents.google.com/patent/US5345004A/en), Process for the preparation of 1,3-butylene glycol, Daicel Chemical Industries, 1994: description, Examples 1–8, Tables 1 and 2 | Public US patent, read. Facts only; no open licence claimed |
| 2 | [US 6,900,360 B2](https://patents.google.com/patent/US6900360B2/en), High-purity 1,3-butylene glycol, Daicel Chemical Industries, 2005: "Hydrogen" section, Examples 2-1, 3-1, 4-1, 6-1 and 6-2 | As 1 |
| 3 | [US 6,376,725 B1](https://patents.google.com/patent/US6376725B1/en), 1,3-Butylene glycol of high purity, Daicel Chemical Industries, 2002: Example 1, column 7 to column 8 | As 1 |
| 4 | JECFA, [Butan-1,3-diol specification](https://www.fao.org/fileadmin/user_upload/jecfa_additives/docs/Monograph1/Additive-066.pdf), FAO, revised 2004 | Open, read. Copyrighted, single facts only |
| 5 | [21 CFR 173.220](https://www.govinfo.gov/link/cfr/21/173?sectionnum=220&link-type=xml), 1,3-Butylene glycol, US Government Publishing Office | US government work, read |
| 6 | US EPA, [Green Chemistry Challenge: 2020 Greener Synthetic Pathways Award](https://www.epa.gov/greenchemistry/green-chemistry-challenge-2020-greener-synthetic-pathways-award), Genomatica | US government work, read |
| 7 | Daicel, [Corporate summary for investors](https://www.daicel.com/en/ir/library/pdf/investor_2025_e.pdf), November 2025, p. 51 | Open, read. Copyrighted, single facts only |
| 8 | [US 8,445,733 B1](https://patents.google.com/patent/US8445733B1/en), 1,3 Butylene glycol with reduced odor, Oxea Bishop, 2013: Background and Summary | As 1 |
| 9 | Daicel, [Materials business briefing](https://pdf.irpocket.com/C4202/xoA3/tx0r/cZFl/t0nI.pdf), 21 August 2026, p. 24 | As 7 |
| 10 | Caleb Bell and contributors, [chemicals 1.5.2](https://pypi.org/project/chemicals/1.5.2/) and [thermo 0.6.1](https://pypi.org/project/thermo/0.6.1/) | MIT licence, run for this brief |
| 11 | ILO and WHO, [ICSC 0009, Acetaldehyde](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_version=2&p_card_id=0009), 2003 | Open, read. Reuse terms not checked; single facts only |
| 12 | US Coast Guard, [CHRIS sheet AAD, acetaldehyde](https://cameochemicals.noaa.gov/chris/AAD.pdf), June 1999, items 4.1 and 4.2 | US government work, read |
| 13 | ILO and WHO, [ICSC 0241, Crotonaldehyde](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_version=2&p_card_id=0241) | As 11 |
| 14 | US Coast Guard, [CHRIS sheet CTA, crotonaldehyde](https://cameochemicals.noaa.gov/chris/CTA.pdf), June 1999, items 3.13 and 5.5 | As 12 |
| 15 | NOAA, [CAMEO Chemicals, hydrogen](https://cameochemicals.noaa.gov/chemical/8729) | As 12 |
| 16 | ILO and WHO, [ICSC 1182, 1,3-Butanediol](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_version=2&p_card_id=1182), 1997 | As 11 |

Ullmann's article on [butanediols, butenediol and butynediol](https://doi.org/10.1002/14356007.a04_455.pub2) is named
only as the coverage record. Nothing in this brief is taken from it.
