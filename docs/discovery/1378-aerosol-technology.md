# Aerosol technology – through-the-valve filling of shaving foam

P3 discovery candidate [#1378](https://github.com/ChemE-as-Code/process-library/issues/1378) · [Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) · [Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · **Unreviewed discovery brief. Maturity is not assessed.**

## Relation to the Aerosols brief

[Aerosols (#1272)](1272-aerosols.md) already sets out can filling, using an invented air freshener recipe and no named line. This brief keeps its gate and reject case and adds what it left open:

- a named plant with permitted filling lines, line speeds and emission limits
- a commercial product with a declared net content and published propellant ranges
- an industry range for propellant lost per can, in place of a percentage guess
- can tare weights from a can maker, and the US rules on net contents and container choice

**Recommendation:** one shared filling entry, with air freshener and shaving foam as recipe variants. No process ID is reserved.

## Product and deployment

Sell **1,000 tested, capped and case-packed cans of shaving foam at the filling plant gate**, each declaring 11 oz (311.845 g) net. Gillette Foamy Regular is sold in this size [1]. Its 2011 safety data sheet gives 1–5% isobutane and 0.1–1% propane in a water-based soap emulsion [2].

The Gillette plant in Andover, Massachusetts makes shaving cream and gel. Its September 2024 air permit [3] lists:

| Permitted unit | Capacity | VOC limit, short tons per rolling 12 months |
|---|---:|---:|
| Filling line 1 (EU5) | 300 cans/min | 7.9 |
| Filling line 5 (EU17) | 150 units/min | 6.0 |
| Propellant tank farm (EU12) | two 25,000 gal tanks and a 30,000 gal spare | 4.0 |
| Gas room venting, changeovers and repairs (EU25) | not stated | 4.0 |

The permit requires through-the-valve filling for all current non-gel shaving creams, so this **route is documented at a named site**. Capacities and limits are not production or measured emissions. No source read here ties the Foamy product to a particular line, and annual output is **OPEN**.

## Route and boundary

1. Receive concentrate, propellant blend, lined tinplate cans, valves, foam spouts, caps and cases. All are purchased. The permit mentions a liquid mix room, so the real site may compound its own concentrate. Compounding would then be a separate upstream step.
2. Dose concentrate into the open can, insert the valve and crimp it.
3. Inject liquid propellant through the valve in a ventilated gas room. Propellant left in the filling head escapes when it lifts off.
4. Check-weigh every can, then heat it in a water bath. The US rule asks for the pressure reached at 55 °C, or at 50 °C if liquid fills no more than 95% of the can at that temperature. It also allows defined alternatives [4].
5. Reject leaking, deformed or misfilled cans. Dry, fit spout and cap, code and pack the rest.

Rejected cans still hold flammable propellant and leave as waste for controlled treatment. Head losses, gas room venting and leaks go to air. Line washings and bath purge go to wastewater treatment. There is no co-product, and no credit is taken for scrap metal. Making the concentrate, propellant and packaging, and distribution, use and disposal, are outside the gate.

## Net contents and packaged mass

For US cosmetics under pressure, the declared net quantity is what the can **expels in use, propellant included** [5]. Three masses therefore differ:

- **Declared net:** 311.845 g.
- **Charge:** declared net ÷ (1 − fraction left in the can). The retained fraction is **OPEN**. The balance sets it to zero, so it understates purchases. A 3% residue (**ASSUMED**) would raise the charge to 321.5 g.
- **Packed mass:** charge plus can, valve, spout, cap and case share, here 413.8 g.

## Calculated balance

Inputs:

- **Propellant:** 4% of charge, as 85% isobutane and 15% propane by mass. Both are **ASSUMED**. They give 3.4% and 0.6% of the product, inside the published ranges [2].
- **Can:** 72 g, for a 65 × 122 mm necked-in can of 399 mL brimful capacity rated 2P [6]. The tare tolerance is ±5%. Using this can for this product is **ASSUMED**.
- **Valve 5 g, spout and cap 10 g, case share 15 g:** **ASSUMED**, the same totals as #1272.
- **Rejects:** 10 per 1,000 accepted, all after filling and before finishing. **ASSUMED**, as in #1272.
- **Head loss:** 0.5 mL liquid per fill, **ASSUMED** within the 0.2–1 mL that the European Aerosol Federation (FEA) calls typical [7]. Its vapour expansion ratios imply a blend density of about 0.544 g/mL, so the loss is 0.272 g.

| Component | g per can | kg in | kg sold | kg rejected | kg to air | kg in per 1,000 kg net |
|---|---:|---:|---:|---:|---:|---:|
| Concentrate | 299.371 | 302.365 | 299.371 | 2.994 | 0 | 969.60 |
| Propellant blend | 12.474 | 12.873 | 12.474 | 0.125 | 0.274 | 41.28 |
| Can | 72 | 72.720 | 72.000 | 0.720 | 0 | 233.19 |
| Valve | 5 | 5.050 | 5.000 | 0.050 | 0 | 16.19 |
| Spout and cap | 10 | 10.000 | 10.000 | 0 | 0 | 32.07 |
| Case share | 15 | 15.000 | 15.000 | 0 | 0 | 48.10 |
| Total | 413.845 | 418.008 | 413.845 | 3.888 | 0.274 | 1,340.43 |

The kg in, sold, rejected and to-air columns are per 1,000 accepted cans, with 1,010 filled. Inputs equal outputs within rounding. One tonne net is 3,206.7 cans, 1,327.1 kg packed, 12.5 kg of rejects and 0.88 kg of propellant to air. The propellant purchase splits into 10.94 kg isobutane and 1.93 kg propane per 1,000 cans.

Bath water, heat, electricity, washings, gas room venting and finishing scrap are **OPEN** and outside this balance.

## Checks on the numbers

**Loss against the permit.** If the whole EU5 limit (7,167 kg/year) were head loss, it would allow:

| Loss per fill | Share of propellant bought for that fill | Fills per year | Hours at 300 cans/min |
|---:|---:|---:|---:|
| 0.2 mL (0.109 g) | 0.9% | 65.9 million | 3,663 |
| 0.5 mL (0.272 g) | 2.1% | 26.4 million | 1,465 |
| 1.0 mL (0.544 g) | 4.2% | 13.2 million | 733 |

A line running most of the year would need losses at or below the low end. This is a consistency check, not a measured loss.

**Pressure.** Raoult's law with NIST vapour pressures [8, 9] gives the blend 45.5 psig at 21.1 °C. The site stores a propellant called A-46, which this resembles if the number is its pressure in psig, a reading to confirm with the supplier. At 54.4 °C the blend gives 126.5 psig. Air trapped at crimping adds about 21 psi if none is evacuated, taking the total to roughly 148 psig. That exceeds the 140 psig allowed in non-specification cans, so the case needs a 2P can (up to 160 psig) [4] or a vacuum crimp. The estimate takes concentrate density as 1.0 g/mL (**ASSUMED**) and ignores liquid expansion and dissolved gas. Hot tests must confirm it.

**Fill volume.** Liquid takes up about 322 mL, or 81% of brimful capacity at 20 °C.

**Ventilation.** At 300 cans/min and 0.5 mL, the FEA method [7] gives 2.2 m³/h of vapour and about 960 m³/h of dilution air. This sizes normal head loss only, not a leak.

## Library links and open data

`butane-isomerisation-1` is a candidate for isobutane, subject to aerosol-grade purity and odour. `ethanolamines-1` could supply triethanolamine to an upstream concentrate step. The open activity `tinplate` in `lci/open/steel-routes.yaml` stops at sheet. Propane of aerosol grade, stearic acid, can making, valves and plastic parts need separate supply checks.

**OPEN** before an entry: the concentrate recipe, retained product, can and valve specification, annual output, reject rate and fate, measured head loss, venting records, and water, heat and power use.

Indiana air permits for another aerosol filler and an EPA manual on hydrocarbon filling appeared in searches as further loss evidence. Both sites refused our fetch, so no value from them is used.

## Sources

Facts and our own calculations only. The [Kirk-Othmer encyclopedia](https://doi.org/10.1002/0471238961) title *Aerosol Technology* is a discovery lead. Its edition, chapter DOI and relevant sections are **OPEN**, and no chapter content was used.

1. [Hannaford product page](https://hannaford.com/groceries/health-beauty/gillette-foamy-shave-foam-regular-11-oz-can.html), size and ingredients. Retailer copyright.
2. [Gillette Foamy Regular safety data sheet](https://employees.delta.edu/facilities/_safety-data-sheets/gillette-foamy-gillette.pdf), section 3, updated October 2011. Company copyright. The current formula may differ.
3. [MassDEP Final Plan Approval NE-23-016](https://www.andoverma.gov/DocumentCenter/View/15451/MassDEP-Final-Air-Quality-Plan-Approval-91224), 12 September 2024, Tables 1, 2 and 6. State agency document.
4. [49 CFR 173.306](https://www.govinfo.gov/content/pkg/CFR-2024-title49-vol2/xml/CFR-2024-title49-vol2-sec173-306.xml), paragraph (a)(3), 2024 edition. US federal public domain.
5. [21 CFR 701.13](https://www.govinfo.gov/content/pkg/CFR-2024-title21-vol7/xml/CFR-2024-title21-vol7-sec701-13.xml), 2024 edition. US federal public domain.
6. [Sonoco aerosol can matrix](https://es-la.sonoco.com/sites/default/files/technical-files/Sonoco-Aerosol-Can-Matrix.pdf), size 211 × 413. Company copyright.
7. [FEA Guidelines on Basic Safety Requirements in Aerosol Manufacturing](https://kosmetyki-detergenty.pl/wp-content/uploads/2017/12/20131016-FEA-Basic-Safety-Guidelines-Manufacturing-3rd-edition.pdf), 3rd edition, pp. 37–40. Association copyright.
8. [NIST isobutane](https://webbook.nist.gov/cgi/cbook.cgi?ID=C75285&Mask=4&Type=ANTOINE), Antoine parameters. NIST SRD 69 copyright, factual inputs only.
9. [NIST propane](https://webbook.nist.gov/cgi/cbook.cgi?ID=C74986&Mask=4&Type=ANTOINE), same section and terms.
