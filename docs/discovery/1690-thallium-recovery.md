# Thallium recovery and refining

Discovery brief for [#1690](https://github.com/ChemE-as-Code/process-library/issues/1690), under #306 and #174. P3 candidate. Unreviewed, maturity not assessed, no process ID reserved. Sources S1–S12 are listed at the end.

**Recommendation: do not open a process entry now.** Thallium recovery at lead and zinc works is documented historically: a 2002 review, citing a 1990 paper, describes it at the Harima works in Japan (S4), and Kazzinc's own product page describes a thallium line at Ust-Kamenogorsk, Kazakhstan (S2). Recent operation is unconfirmed, and so is cessation. The Kazzinc page gives no dated output, its later removal came without a statement that production stopped (S2), and the 2025 emission inventory lists the thallium equipment without showing whether it runs (S3). This brief therefore cannot say when either plant last produced thallium, or whether one still does.

The recommendation rests on that gap and on scale. The metal is made in tonnes per year, as a side stream of lead, zinc and cadmium metallurgy. Record thallium instead as an outlet of the lead (#1063) and cadmium (#773) scopes, with a thallium sulfate gate as described below. Reopen the question if one of the conditions under [Next decision](#next-decision) is met.

## Is the route still operated?

**Probably somewhere, but no currently operating plant could be confirmed** (sources checked on 2026-12-28).

| Evidence | What it shows | What it does not show |
|---|---|---|
| USGS (S1), World Refinery Production and Reserves | About 10 000 kg made worldwide in 2023, the latest year with data. China, Kazakhstan and Russia are estimated to lead. Recovered from flue dust of copper, lead and zinc ore roasting | An estimate: most producers withhold data. No plant or country figures |
| USGS (S1), Domestic Production and Use | No United States production since 1981 | |
| Kazzinc product page (S2), archived 2020-10-24 to 2025-11-18 | Names a thallium line at the lead plant in Ust-Kamenogorsk, Kazakhstan, fed by lead and copper plant dusts, with a stated output of 6 t/a | The text did not change over five years, so it is no proof of output in any given year |
| Kazzinc product list (S2) | Thallium is described in the list archived on 2025-09-08. By 2026-01-21 only its menu link is left, and by 2026-05-14 that is gone too. The product page now returns "not found". Indium went the same way | No statement by the company that production stopped |
| Emission permit summary for the same site (S3), inventory of 2025-11-01 | Still lists thallium melting furnaces and casting, extraction cells and cementation tanks as emission sources. Lists one source of an extraction section in the lead plant's chemical-metallurgical shop (no. 0147) as mothballed | Does not say which metal the mothballed section served, or whether the thallium equipment runs |
| Sumitomo Harima lead/zinc works, Japan (S4) | A 2002 review, citing a 1990 paper, describes recovery for sale | Current status not found |
| EU critical raw materials study 2023 (S5), Table 1 | Thallium is not among the 87 materials screened | So it gives no EU supply data |

The issue says production has been declining. The USGS estimates do not show this: less than 10 000 kg in 2015 and 2016, less than 8 000 kg in 2019, about 10 000 kg in 2021 and in 2023 (S1, editions 2016, 2017, 2020, 2022 and 2026). They are too coarse to show a trend. No Chinese or Russian plant could be named from an open source.

## Product decision

| Candidate | Decision |
|---|---|
| **Thallium sulfate, Tl₂SO₄**, purified solution or crystals | **Gate, not a product.** It is where recovery from the host circuit ends and refining starts. No open evidence of a present market was found |
| **Refined thallium metal, 99.9 wt% Tl, cast** | **Reference product** if an entry is ever opened. ASSUMED grade, matching the "99.9 % or more" of S6 (p. 2, col. 1, lines 29–30). Unit: 1 kg Tl |
| **99.99 % and purer** | Later finishing module (zone melting, crystal pulling). No open process data collected |
| **Compounds for optics, glass, scintillators, Tl-201** | Downstream variants, no separate entries. The uses are in S1. No industrial evidence for a separate route was found |

Capacity, site, impurity limits and operating hours are **OPEN**.

## Route

The steps below are assembled from separate sources. No source shows them as one continuous process, and **the leach of step 2 does not connect directly to the cadmium plating of step 3** (see [Compatibility of steps 2 and 3](#compatibility-of-steps-2-and-3)).

1. **Capture.** Roasting and sintering drive much of the thallium into the fine dust. Smelters that recirculate their dust send it to the lead bullion instead, up to about 250 ppm (S7, col. 1, lines 16–27). In zinc hydrometallurgy it dissolves with the calcine and leaves with the cadmium when that is cemented with zinc (S8, col. 1, lines 30–34 and col. 2, lines 14–17).
2. **Sulfating roast and leach.** S9, Example 8 (col. 6, lines 7–30) treats lead works dust with sulfuric acid at 500 °C, which expels most of the arsenic, then leaches with 5 % acid at 60 °C. S9 treats the filtrate with zinc amalgam, not by electrowinning.
3. **Cadmium split, for a different feed.** S6 (ASARCO, 1935) starts from a strong, purified cadmium-thallium sulfate solution made from crude cadmium dust. It plates pure cadmium first and stops when thallium reaches about one tenth of the remaining cadmium (p. 1, col. 2, lines 36–48). A second crop takes the rest of both metals. This is dissolved in acid, and soda ash precipitates cadmium carbonate while thallium stays in solution (p. 2, col. 1, lines 1–9).
4. **Purification to the sulfate gate.** Sodium sulfide precipitates Tl₂S, sulfuric acid redissolves it, and soda ash removes traces of Cd, Pb and Zn (p. 2, col. 1, lines 10–20).
5. **Metal.** Electrolysis with ferrosilicon anodes and aluminium cathodes, then pressing, melting under oxalic acid and casting (p. 2, col. 1, lines 20–30). Lead anodes can take up to about half of the thallium (lines 34–39).

| Alternative | Decision |
|---|---|
| Electrowinning from sulfate (S6) | **Provisional reference for steps 4 and 5 only**: the only open source that covers sulfate to cast metal. Its cadmium plating (step 3) applies only to a feed with Tl/Cd below about 0.10 |
| Cementation with zinc, then melting (S2, S4) | **Main alternative**, and the final step at both named plants. Conditions and recovery OPEN |
| Chloride or chromate precipitation (S2, S4; S9, col. 1, lines 39–44) | Purification alternatives. Chromate adds Cr(VI) to the wastes |
| Zinc amalgam and vacuum distillation (S9) | Rejected for a new design because it needs a mercury inventory |
| Chloride slag from lead bullion (S7) | A different feed point, for smelters that recirculate dust. Belongs with lead refining |

Overall recovery, residence times, solution strengths, cell voltage, current efficiency and utilities are **OPEN**. None of these sources gives a full plant balance.

### Compatibility of steps 2 and 3

**OPEN: no feed conditioning that links the S9 leach to the S6 cadmium plating has been sourced.** The two are separate examples, not consecutive steps of one design.

S6 stops plating pure cadmium when the thallium concentration reaches about one tenth of the remaining cadmium, because thallium would then deposit too. The S9 feeds start above that point (*calculated*, S6 does not state whether its ratio is by mass or by mole):

| S9 material | Tl/Cd by mass | Tl/Cd by mole |
|---|---|---|
| Example 8, leach filtrate, 3.1 g/L Tl and 14.2 g/L Cd | **0.218** | 0.120 |
| Example 8, lead works dust | 0.207 | 0.114 |
| Example 2, zinc purification residue | 0.185 | 0.102 |
| Example 3, zinc purification residue | 0.24 | 0.132 |

- **Consequence.** On the mass basis the Example 8 filtrate is at about twice the limit before any current flows. Plating removes cadmium and raises the ratio further, so by the S6 criterion there is no pure cadmium crop: thallium would be expected to co-deposit from the start.
- **Size of the gap.** At 3.1 g/L Tl the solution would need more than 31 g/L Cd just to start below the limit, against 14.2 g/L. Concentrating the solution does not help, because it leaves the ratio unchanged.
- **Purity and strength.** S6 describes a solution of specific gravity 1.5 to 1.6, largely freed of other metals and arsenic (p. 1, col. 2). The S9 filtrate is dilute and still holds 1.5 g/L As with some iron and nickel (Example 8), so it would need purification as well.

Options to test, none selected: lower the ratio by blending with a cadmium-rich, low-thallium solution; remove thallium first, as in the hot soda extraction of S9, Example 3, or by precipitation; or skip the pure cadmium crop, recover both metals together and go straight to the S6 dissolution and soda ash split. Each needs its own purification, balance and test on the actual solution.

### Feed grades

USGS gives no thallium grade for dusts. The patent examples are single batches, not typical values: lead works dust with 0.62 % Tl, 3.0 % Cd and 5 % As (S9, Example 8), and zinc purification residues with 4 % Tl and 21.6 % Cd (Example 2, col. 4, lines 70–75) or 6 % Tl and 25 % Cd (Example 3, col. 5, lines 11–26).

## Independent checks (*calculated*)

Molar masses from the `chemicals` package (MIT): Tl 204.38, Tl₂SO₄ 504.83, Zn 65.38 kg/kmol. Per **1 000 kg Tl** = 4.893 kmol Tl = 2.446 kmol Tl₂SO₄, stoichiometric minimum without losses:

| Step | Reaction | Per t Tl |
|---|---|---|
| Sulfate gate | | 1 235 kg Tl₂SO₄ |
| Sulfide precipitation | Tl₂SO₄ + Na₂S → Tl₂S + Na₂SO₄ | 191 kg Na₂S |
| Redissolution | Tl₂S + H₂SO₄ → Tl₂SO₄ + H₂S | 240 kg H₂SO₄, releasing **83 kg H₂S** |
| Electrowinning | 2 Tl₂SO₄ + 2 H₂O → 4 Tl + O₂ + 2 H₂SO₄ | 131 kA h, so 131 kWh per volt of cell voltage at 100 % current efficiency |
| or cementation | Tl₂SO₄ + Zn → 2 Tl + ZnSO₄ | 160 kg Zn |

**Leach balance of S9, Example 8.** 10 kg of dust holds 62 g Tl and 300 g Cd. **ASSUMED** a filtrate of 20 L, equal to the acid added, at the reported 3.1 g/L Tl and 14.2 g/L Cd. It then holds 62 g Tl (100 %) and 284 g Cd (95 %). Both metals dissolve, so the leach does not separate them. The filtrate has Tl/Cd = 3.1 / 14.2 = 0.218, too high for the S6 cadmium plating ([compatibility](#compatibility-of-steps-2-and-3)).

**Dust needed.** With 0.62 % Tl and an **ASSUMED** overall recovery of 80 % (a scale figure, not a result of joining S9 and S6), 1 t Tl needs 1 000 / (0.0062 × 0.80) = 202 t of dust. That dust also carries 6.0 t Cd, 10.1 t As and 0.25 t of unrecovered Tl. For each tonne of product the plant handles about 16 t of cadmium and arsenic, so it is mainly a cadmium and arsenic plant.

## By-product allocation

The allocation choice decides any later footprint. Apply [system model §2](../system-model.md#2-multi-functionality).

- **Subdivide first.** Everything after the Cd/Tl split serves thallium alone. Only smelting, dust treatment and leaching are shared.
- **The gate changes the rule.** Across a whole lead or zinc smelter, thallium is far below 1 % of the output mass and does not enter the price-ratio test. Across a dust plant selling only Cd and Tl it does.
- **Size of the effect.** ASSUMED equal recovery of both metals from the dust of S9, Example 8, so 4.84 kg Cd per kg Tl. Prices are 9 300 USD/kg Tl (S1, 2025 estimate) and 3.90 USD/kg Cd (S10, 2025 estimate). By mass thallium takes 1 / 5.84 = **17 %** of the shared burden. By value it takes 9 300 / (9 300 + 18.9) = **99.8 %**.
- **Caveat.** The thallium price is for 99.99 % granules in 100 g lots, the cadmium price for 10 t lots. They are not comparable. Still, the price ratio stays above the threshold of 5 for any thallium price above about 20 USD/kg, so the rule points to economic allocation. A bulk price at the sulfate gate is needed and is **OPEN**.
- **If the dust is a waste** the smelter would otherwise pay to dispose of, [§3](../system-model.md#3-wastes-recyclables-and-energy-recovery) lets it enter without smelting burdens. Decide this together with #1063 and #773, not here.

## Toxicity and controls

Thallium and its compounds are highly toxic and enter the body through skin, mouth and lungs (S1). Controls are part of the process boundary, not an add-on.

- **Workplace.** The United States limit for soluble compounds is 0.1 mg/m³ as Tl, with a skin notation (S11). Handle dust enclosed, wetted and under extraction. Keep metal under water (S6, p. 2, col. 1, lines 23–25).
- **Effluent.** Lime neutralisation does not remove thallous ions (S12, col. 3, lines 61–65). A dedicated step is needed. In S12, Table 1, 5 g/L of manganese dioxide sludge from zinc electrolysis lowered 13.8 mg/L to 0.5 mg/L in 30 min at 80 °C and pH 4. For scale, the United States land-disposal treatment standard is 1.4 mg/L in wastewater (S11) and the drinking water limit is 2 ppb (S1). Return the loaded sludge to the leach.
- **Dust and gas.** Bag filtration of roaster gas, with arsenic trioxide captured separately ([#1584 brief](1584-arsenic-trioxide.md)). Scrub the H₂S from step 4 with caustic. Recycling the sulfide formed is an option to test.
- **Residues.** Thallium(I) sulfate discarded as a commercial product is United States hazardous waste P115, and the treatment standard for residues is 0.20 mg/L in the TCLP leach test (S11).
- **European reference.** The non-ferrous metals BAT conclusions (S5) name thallium for air monitoring only under ferro-alloys, in BAT 10. They set no thallium limit for lead or zinc plants. Local permits must fill the gap.

## Overlap

Checked on 2026-12-28. No thallium entry exists in `coverage.yaml`, `processes/`, the chemicals registry or `lci/open/`.

| Item | Relation |
|---|---|
| #1063 lead, #1169 zinc, #773 cadmium | Host circuits. #773 already covers cadmium from the same residues and shares steps 2 and 3 |
| #1043 indium, #796 selenium, #797 tellurium | Sister by-products. S3 lists indium, tellurium and thallium in one rare-metals section, so a shared unit is plausible |
| [Arsenic trioxide](1584-arsenic-trioxide.md) | Takes the arsenic from the sulfating roast |
| [Waelz oxide](1714-waelz-oxide.md) | Another volatile-metal fume. Its thallium content is not known here |
| [Secondary lead](../processes/1608-secondary-lead.md) | Battery scrap, a different feed. No thallium source identified |
| `copper-sx-ew-1` | Leach route without smelter dust, so no feed. Its electrowinning cell is a modelling pattern only |
| `iron-steel-1` | Dust accounting pattern only |

## Next decision

Close #1690 as **documented, no entry**, or keep it parked. Open a process folder only if:

1. a producer or a public permit confirms a running thallium line, with a year and an output; **or**
2. #773 or #1063 becomes a process and its dust or residue has a measured thallium assay; **or**
3. a user needs a thallium dataset, in which case start with an estimate and state its allocation.

If it is reopened, the first deliverable is a block flow diagram from dust to the sulfate gate, drawn together with #773. It must first settle the feed conditioning between leach and cadmium split, or choose another split.

**Open questions.** Does the Ust-Kamenogorsk line still run? Who produces in China and Russia? Which conditioning or alternative split makes a leach with Tl/Cd above 0.10 workable, and is the S6 limit by mass or by mole? What are the thallium assays of present-day dusts, the recovery per step and the bulk price? For a model, an aqueous electrolyte property method and solubilities of Tl₂SO₄, TlCl, Tl₂S and Tl₂CO₃ are also needed. No kinetics, equipment sizing or 3D work is proposed.

## Sources

Facts and single values only, in our own words. The Ullmann chapter named in the issue ([10.1002/14356007.a26_607](https://doi.org/10.1002/14356007.a26_607)) was used only through the issue's scope notes. It was not opened, and no value comes from it.

| ID | Source | Access and reuse |
|---|---|---|
| S1 | USGS, *Mineral Commodity Summaries*, Thallium, [2026](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-thallium.pdf). Earlier editions [2016](https://web.archive.org/web/2018id_/https://minerals.usgs.gov/minerals/pubs/commodity/thallium/mcs-2016-thall.pdf), [2017](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/thallium/mcs-2017-thall.pdf), [2020](https://pubs.usgs.gov/periodicals/mcs2020/mcs2020-thallium.pdf), [2022](https://pubs.usgs.gov/periodicals/mcs2022/mcs2022-thallium.pdf) | Read. US public domain. The Minerals Yearbook chapters could not be retrieved |
| S2 | Kazzinc, thallium page, [archived 2025-11-18](https://web.archive.org/web/20251118224836/https://www.kazzinc.com/eng/o-proizvodstve/vidy-produktsii/tallij), and product list archived [2025-09-08](https://web.archive.org/web/20250908031215/https://www.kazzinc.com/eng/o-proizvodstve/vidy-produktsii), [2026-01-21](https://web.archive.org/web/20260121161724/https://www.kazzinc.com/eng/o-proizvodstve/vidy-produktsii) and [2026-05-14](https://web.archive.org/web/20260514200107/https://www.kazzinc.com/eng/o-proizvodstve/vidy-produktsii) | Read. No open licence. Evidence of operation only, no design value or calculation uses it |
| S3 | Kazzinc, non-technical summary of the 2026–2035 emission limits for the Ust-Kamenogorsk site, [public hearing file 260145](https://hearings.ndbecology.gov.kz/Public/PubHearings/LoadFile/260145) (Russian), PDF pp. 5 and 11–12 | Read in part. No open licence established. Evidence of equipment only |
| S4 | Twidwell and Williams-Beam, *Eur. J. Miner. Process. Environ. Prot.* 2 (2002) 1–10, [§2.7, p. 6](https://www.911metallurgist.com/wp-content/uploads/2015/12/Potential-Technologies-for-Removing-Thallium-from-Mine-and-Process-Wastewater.pdf) | Section read. No open licence, so no numbers taken. The 1990 paper it cites was not read |
| S5 | European Commission, *Study on the Critical Raw Materials for the EU 2023*, [Table 1](https://westernbalkans-infohub.eu/wp-content/uploads/2024/05/study-on-the-critical-raw-materials-for-the-eu-2023-ET0723116ENN.pdf), and [Decision (EU) 2016/1032](https://eur-lex.europa.eu/eli/dec_impl/2016/1032/oj), BAT 10 | Searched for thallium. EU documents, reuse with acknowledgement |
| S6 | [US 2,011,882](https://patents.google.com/patent/US2011882A/en), ASARCO, 1935 | Read, page scan. US patent text |
| S7 | [US 5,171,550](https://patents.google.com/patent/US5171550A/en), 1992 | Read, page scan. US patent text |
| S8 | [US 7,645,372 B2](https://patents.google.com/patent/US7645372B2/en), 2010 | Cols. 1–2 read. US patent text |
| S9 | [US 2,676,096](https://patents.google.com/patent/US2676096A/en), Duisburger Kupferhütte, 1954 | Description read, page scan. US patent text |
| S10 | USGS, *Mineral Commodity Summaries 2026*, [Cadmium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-cadmium.pdf) | Price table read. US public domain |
| S11 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1; [40 CFR 261.33](https://www.ecfr.gov/current/title-40/section-261.33); [40 CFR 268.48](https://www.ecfr.gov/current/title-40/section-268.48) | Thallium entries read. US public domain |
| S12 | [US 5,419,882](https://patents.google.com/patent/US5419882A/en), 1995 | Cols. 3–4 read, page scan. US patent text |
