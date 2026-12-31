# Chemicals from brine: borax pentahydrate and its co-products at Searles Lake

Discovery brief for [#1301](https://github.com/ChemE-as-Code/process-library/issues/1301) · P3 ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

"Chemicals from brine" is a group of plants, not one product. Most of its products already have a
library entry or a brief. This brief selects one case they leave open: **the Westend plant at
Searles Lake, California, which makes borax pentahydrate from a carbonate-sulfate-borate brine,
with sodium sulfate and sodium bicarbonate as co-products**.

The brief is unreviewed, its maturity is not assessed and no process ID is reserved.
**ASSUMED** marks a screening choice, **OPEN** a missing fact and *calculated* a result worked out
here. Numbers in square brackets refer to the [source register](#source-register).

**In short**

- Westend is running, but its owner changed on 1 October 2026 and its carbonation unit was idle
  when last reported [1, 2].
- A 1929 patent from the same site gives enough data for a first balance: 1,000 kg of brine yields
  about 7.4 kg of borax pentahydrate and 37.8 kg of sodium bicarbonate.
- Bicarbonate is the largest product by mass **in this screening case**, which carbonates 57% of the
  brine. That share can vary and its present value is **OPEN**, so the ranking may not hold for the
  plant today.
- How to share burdens between the products is the main method question.
- Present-day boron recovery, energy use and reagent use are all **OPEN**.

## What the library already covers

| Brine product | Existing work | Feed it uses |
| --- | --- | --- |
| Bromine | `bromine-1` | Smackover-type bromide brine |
| Iodine | `iodine-1` | Oklahoma-type iodide brine |
| Potassium chloride | `potassium-chloride-1` | Mined sylvinite, not lake brine |
| Soda ash | `soda-ash-trona-1` | Mined trona. Its README excludes lake brines |
| Refined sodium bicarbonate | `sodium-bicarbonate-1` | Purchased soda ash |
| Calcium chloride | [Brief #741](741-calcium-chloride.md) | Calcium–magnesium chloride brine |
| Boric acid | [Brief #772](772-boric-acid.md) | Colemanite. Searles Lake extraction is its variant 3 |
| Lithium carbonate | [Brief #794](794-lithium-recovery.md) | Silver Peak brine |
| Magnesia | [Brief #1074](1074-magnesium-compounds.md) | Solution-mined brine and dolime |
| Salt | [Brief #1157](1157-sodium-chloride.md) | Solution-mined brine |
| Sodium sulfate | [Brief #1364](1364-sodium-sulfate-sodium-sulfide.md) | By-product Glauber's salt. Natural brine is its variant |
| Potassium sulfate | [Brief #1670](1670-potassium-sulfate.md) | Mannheim route from potassium chloride |
| **Borax pentahydrate** | **None.** Only a boron-content estimate, `borax-pentahydrate-by-its-boron` | **This brief** |

No entry or brief above takes several salts from one brine as its reference case, which is another
reason for this selection. The Dead Sea and Great Salt Lake would mostly repeat potassium
products.

## Site and scale

| Item | Value | Source |
| --- | --- | --- |
| Operator | 5E Advanced Materials, through 5E SVM, LLC. Bought from Searles Valley Minerals in a bankruptcy sale that closed on 1 October 2026 | [1] |
| Borax pentahydrate, nameplate | 135,000 short tons/y, *calculated* 122,500 t/y | [1] |
| Borax pentahydrate, recent rate | About 82,000 short tons/y, *calculated* 74,400 t/y | [3] |
| Sodium sulfate, capacity | About 140,000 short tons/y, *calculated* 127,000 t/y | [2] |
| Sodium bicarbonate | **OPEN**. Expected as a by-product when the carbonation unit restarts | [2, 3] |
| Salt | Recovered from solar ponds. Tonnage **OPEN** | [1] |

**What runs today.** The site has three plants. Westend operates; Argus and Trona were idle at the
bankruptcy filing [4]. Argus stopped making soda ash in February 2026 [4]. It also houses the
"SAC" unit, which carbonates brine for Westend [4]. In October 2026 the new owner planned to
restart SAC by the end of the quarter, adding 20,000 short tons/y of borax pentahydrate [2]. In
December its technical report still recommended a trade-off study on the restart [1]. Whether SAC
runs is **OPEN**.

**Status:** commercial production of borax pentahydrate and sodium sulfate at Westend is
documented. The full flowsheet below, with carbonation, is documented historically, not as
running today.

## Products

| Product | Role | Grade |
| --- | --- | --- |
| **Borax pentahydrate**, Na₂B₄O₇·5H₂O | **Main product**: the plant is run and planned around it [3] | 48.5–49.5% B₂O₃; at most 600 ppm chloride, 300 ppm sulfate (as Na₂SO₄) and 15 ppm iron [5, p. 1] |
| Sodium sulfate, anhydrous | Co-product | 99.3% purity can be reached [6, p. 3]. Present specification **OPEN** |
| Sodium bicarbonate | Co-product, only with carbonation | **OPEN** |
| Salt | Pond product, outside the balance | **OPEN** |

The seller's B₂O₃ range lies above the 47.8% of the pure formula [5, pp. 1–2], so the product holds
less water than five H₂O. The balance uses the formula. [Brief #772](772-boric-acid.md) explains
the 4.67 H₂O form.

**Proposed functional unit:** 1,000 kg of borax pentahydrate, unpacked, at the plant gate.

## Brine

The feed is an alkaline sodium-potassium brine with chloride, sulfate, carbonate and borate. It
comes from salt beds under a dry lake. Hot brine is injected, dissolves borax underground and is
pumped back [4].

| Component | wt% | kg in 1,000 kg |
| --- | ---: | ---: |
| Sodium | 11.00 | 110.0 |
| Potassium | 2.63 | 26.3 |
| Carbonate, CO₃ | 2.71 | 27.1 |
| Sulfate, SO₄ | 4.56 | 45.6 |
| Chloride | 12.13 | 121.3 |
| Borate, as B₄O₇ | 1.26 | 12.6 |
| Water and minor components | 65.71, by difference | 657.1 |

Source: analysis 4 in [7, p. 117, Table 22], a brine from the Upper Salt bed published in 1951.

- **Charge check:** 5.457 keq of cations against 5.437 keq of anions, a gap of 0.4%.
- **Is it still typical?** The borate equals 1.63% Na₂B₄O₇ (*calculated*). In December 2026 the
  operator gave a break-even feed of about 1.46% borax and a target of at least 1.8% [1]. We read
  "borax" there as Na₂B₄O₇ (**ASSUMED**). A current analysis is **OPEN**.
- **Minor components** include lithium, sulfide, phosphate, fluoride, bromide, iodide and tungsten
  [7, p. 117]. They return with the spent brine here.

## Processing options

| Option | How it works | Evidence | Decision |
| --- | --- | --- | --- |
| **Carbonation, then cooling** | CO₂ precipitates bicarbonate. Cooling the remaining brine gives borax, then Glauber's salt | Westend's own route [6, p. 3; 8, p. 5]; quantities in [9] | **Selected**: the only one with a yield for each main step |
| Cooling without carbonation | Borax and sulfate from raw lake brine | How Westend must run while SAC is idle (our inference from [2, 4]) | Variant for present operation. Yields **OPEN** |
| Evaporative crystallisation | Boil off water, remove salt, then crystallise potash and borax in turn | Former Trona practice [8, pp. 5, 8] | Not selected: a large steam load, and the plant is idle |
| Solvent extraction | A chelating agent in kerosene takes up borate; dilute sulfuric acid strips it as boric acid | Trona [8, p. 5]. Stopped in 2024 because of chemical and utility costs [4] | Not selected: idle, and a different product |
| Solar ponds with deep cooling | Cool to crystallise sulfate and borax, then evaporate in ponds | Patent [10, col. 1–4]. Test ponds were finished in 1971; the project was inactive in 1978 [7, p. 5] | Not selected: never shown at full scale |

The options trade energy against yield. Carbonation needs CO₂ but no evaporation. According to
[10, col. 3], deep cooling to −15 °C takes out 80% of the boron, but carbonate and sulfate
crystallise with it and must be separated.

## Selected route

| Step | What happens | Evidence |
| --- | --- | --- |
| 1. Carbonate | Part of the brine meets CO₂ gas in towers. Sodium bicarbonate precipitates while borate stays dissolved | [9, p. 3] |
| 2. Filter | Bicarbonate is settled, filtered, washed and dried | [9, p. 3] |
| 3. Mix | Raw brine is added, about 75% of the weight of the carbonated brine. Its alkali turns boric acid back into borax | [9, pp. 2–3] |
| 4. Cool: borax | Borax decahydrate crystallises and is filtered off. EPA describes two borax crops | [9, p. 4; 6, p. 3] |
| 5. Cool: sulfate | Glauber's salt crystallises, then is washed, melted and recrystallised as anhydrous sulfate | [6, p. 3] |
| 6. Refine borax | The decahydrate is dissolved and recrystallised as pentahydrate | [4] |
| 7. Return | Spent brine goes back to the lake | **ASSUMED** for Westend. Stated for Trona [8, p. 5] |

The main reactions are:

- Na₂CO₃ + CO₂ + H₂O → 2 NaHCO₃
- 4 H₃BO₃ + 2 Na₂CO₃ → Na₂B₄O₇ + 2 NaHCO₃ + 5 H₂O

### Gate-to-gate boundary

| | Included | Outside |
| --- | --- | --- |
| **In** | Brine at the plant inlet, CO₂-bearing gas, fresh water, fuel, electricity, refrigerant make-up | Wellfield, injection heat, CO₂ source, power generation |
| **Out: products** | Borax pentahydrate, sodium sulfate, sodium bicarbonate | Packing, rail transport, use |
| **Out: returned** | Spent brine and filter washings | Fate in the lake, solar ponds and pond salt |
| **Out: waste and emissions** | Unabsorbed CO₂, any hydrogen sulfide released from the brine's sulfide, product dust, clarifier overflow, any solids | Off-site treatment |

- **Purchased:** fuel, electricity, water and refrigerant. The brine is the operator's own.
- **Wellfield:** hot injection belongs to the full system. Without heat after the 2019 earthquakes
  the lake cooled and brine strength fell [4]. A cradle-to-gate model must add this heat.
- **Solid waste:** EPA lists only clarifier overflow and filtrate for the sulfate process
  [6, p. 6]. Amounts are **OPEN**.

## Screening balance on 1,000 kg of brine

Atomic masses are IUPAC abridged values. Molar masses in kg/kmol: CO₃ 60.008, SO₄ 96.056,
B₄O₇ 155.233, NaHCO₃ 84.006, Na₂SO₄ 142.036, Na₂B₄O₇·5H₂O 291.288, CO₂ 44.009.

### Recoveries

| Quantity | Value | Basis |
| --- | --- | --- |
| Brine sent to carbonation | 1,000 / 1.75 = 571.4 kg; the other 428.6 kg is added raw | Ratio from [9, p. 3], applied to brine before carbonation (**ASSUMED**) |
| Carbonate removed from that part | (62 − 8) / 62 = 87.1% | Na₂CO₃ in g/L before and after, [9, p. 3] |
| Boron in the borax product | 31.2% of all boron fed | *Calculated* below from [9, pp. 1, 3–4] |
| Sulfate in product | 140/135 = 1.037 kg Na₂SO₄ per kg of borax pentahydrate, or 11.3% of the sulfate | Ratio of capacities [1, 2]. That both lines fill together is **ASSUMED** |
| Losses in washing and refining | None | **ASSUMED** |

**Boron recovery.** The patent recovers about 1 ton of borax from 60 tons of carbonated brine, to
which 45 tons of raw brine were added.

- Boron fed: 105 t × 14.5 g/L B₂O₃ / 1,300 g/L = 1.171 t B₂O₃.
- Boron recovered: 1 t × 0.3651 = 0.365 t B₂O₃, if the borax is decahydrate (**ASSUMED**).
- Recovery: 0.365 / 1.171 = **31.2%**. The brine density uses the specific gravity of 1.30 in
  [7, p. 117].

This is one crop with spray cooling by 10–15 °C in the 1920s [9, p. 4]. The present plant takes
more than one crop, so we treat 31% as a **low estimate**.

### Products

- **Bicarbonate:** 571.4 × 0.0271 × 0.871 / 60.008 = 0.2248 kmol of carbonate converted. Twice that
  × 84.006 = **37.8 kg**. All of it is taken to precipitate (**ASSUMED**).
- **CO₂ bound:** 0.2248 × 44.009 = **9.9 kg**.
- **Borax pentahydrate:** 12.6 × 0.3117 / 155.233 = 0.02530 kmol, or **7.37 kg**.
- **Sodium sulfate:** 7.37 × 1.037 = **7.64 kg**, or 0.0538 kmol.

### Ion balance, kg

| Ion | Brine in | Bicarbonate | Borax | Sulfate | Spent brine |
| --- | ---: | ---: | ---: | ---: | ---: |
| Sodium | 110.0 | 10.33 | 1.16 | 2.47 | 96.03 |
| Potassium | 26.3 | 0 | 0 | 0 | 26.30 |
| Carbonate from the brine | 27.1 | 13.49 | 0 | 0 | 13.61 |
| Sulfate | 45.6 | 0 | 0 | 5.17 | 40.43 |
| Chloride | 121.3 | 0 | 0 | 0 | 121.30 |
| Borate, as B₄O₇ | 12.6 | 0 | 3.93 | 0 | 8.67 |

Traces of mother liquor in the products are ignored. Each salt removed is neutral, so the spent
brine keeps the feed's small charge gap.

### Total mass, kg

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Brine | 1,000.0 | Sodium bicarbonate | 37.8 |
| CO₂ bound | 9.9 | Sodium sulfate | 7.6 |
| | | Borax pentahydrate | 7.4 |
| | | Spent brine, by difference | 957.1 |
| **Total** | **1,009.9** | **Total** | **1,009.9** |

As a check, the ions in the spent brine sum to 306.3 kg. Its water is 657.1 − 4.0 (in bicarbonate)
− 2.3 (in borax) = 650.8 kg. Together that is 957.1 kg. Wash and dissolving water are not counted
and are **OPEN**.

### Do the numbers hold together?

- **Bicarbonate: yes.** The patent reports about 1 ton per 15 tons of brine, or 66.7 kg/t. Its own
  carbonate drop gives 54 / 105.988 × 2 × 84.006 / 1.30 = 65.8 kg/t.
- **CO₂: partly.** The patent uses about 4 tons for 125–150 tons of brine [9, p. 3]. Soda alone
  needs 2.2–2.6 tons. Turning all borate into boric acid raises that to 3.0–3.6 tons. In our
  balance the patent's rate would mean 15–18 kg of CO₂, against 9.9 kg bound.
- **Brine flow: it suggests a higher recovery today.** At 7.37 kg/t, nameplate output needs 16.6 Mt
  of brine a year. All plants on the lake together pumped 19.2 Mt in 1972 [7, p. 116].

| Boron recovery | Borax pentahydrate, kg | Brine per tonne of product, t | Bicarbonate per kg of product, kg |
| --- | ---: | ---: | ---: |
| 31.2% (patent) | 7.4 | 136 | 5.1 |
| 50% (**ASSUMED**) | 11.8 | 85 | 3.2 |
| 70% (**ASSUMED**) | 16.6 | 60 | 2.3 |

**Limit of this balance.** It joins a 1920s yield, a 1951 brine and 2026 capacities. Bicarbonate
output follows the carbonated share, 57% here, which was chosen when the plant also sold soda. The
present share is **OPEN**, and with SAC idle it may be zero. If borax and sulfate output stayed the
same (**ASSUMED**), bicarbonate would fall below sodium sulfate at a share under about 12%:
7.64 / (37.8 / 0.571) = 0.116.

## Energy

No metered data were found, so no energy figure is proposed.

- **Cooling is the load to measure first.** Cooling 1,000 kg of brine by 10–15 °C, at an
  **ASSUMED** 3 kJ/(kg K), removes 30–45 MJ. That is 4–6 GJ per tonne of borax pentahydrate at
  31.2% recovery. The patent sprayed the brine in air, so this is heat removed, not electricity
  used. Crystallisation heat and heat recovery are left out.
- **Other loads:** gas compression, drying three products, recrystallising borax and sulfate, and
  pumping.
- **Supply:** court filings, as summarised in [4], say a coal-fired cogeneration plant met about
  85–90% of the site's electrical and thermal demand. The new owner says it will use gas-fired
  boilers for power generation [2]. The present fuel mix is **OPEN**, and it will affect a carbon
  footprint strongly.

## Allocation question

One brine, one set of pumps and one cooling train serve all three products. The question for a
model is **how to share brine, cooling and common utilities between them**. This brief sets no rule.

- **Subdivision** can separate the drying and refining of each product. It cannot split the brine
  supply or the shared cooling.
- **By mass**, in this screening case, bicarbonate would carry most of the burden: 37.8 of 52.8 kg,
  or 72%. Borax, the reason the plant runs, would carry 14%. These shares change with the carbonated
  share of the brine.
- **By value**, borax gains weight. The operator's assessment uses $724 per short ton for borax
  pentahydrate and $84 for sodium sulfate [1], a ratio of 8.6. A bicarbonate price is **OPEN**.
- **CO₂** is a second question. Carbon bound in bicarbonate is usually released in use, so it must
  not appear as a permanent removal.

The test to apply is in [system model §2](../system-model.md#2-multi-functionality).

## Before a process folder

| Open item | Needed |
| --- | --- |
| Operating mode | Is SAC running? If not, model cooling without carbonation |
| Brine | Current analysis, temperature and flow at the Westend inlet |
| Recoveries | Boron, sulfate and carbonate, by crop |
| Crystallisation | Temperatures and solubilities in this multi-salt brine; a property model that covers borate |
| CO₂ | Source, concentration, and the share absorbed |
| Energy and water | Metered steam, fuel, electricity, refrigeration and wash water |
| Wellfield | Injection heat and flow, and whether it belongs in the foreground |
| Spent brine | Flow, composition, permit limits and the fate of minor elements |
| Co-products | Bicarbonate grade, tonnage and price; sulfate specification |
| Allocation | A decision on the question above |

**Next source to read:** the operator's technical report summary of 18 December 2026 [1]. It is
filed with the SEC, which refused our automated request. A person can download it.

**Recommendation: keep P3, and do not start a process folder yet.** The case fills a real gap,
because borax has no process model, and the site is commercial. But the operating mode is changing
and the key recoveries are about a century old. Raise the priority if the technical report gives a
brine analysis, recoveries and utilities. Borax from mined tincal, which
[brief #772](772-boric-acid.md) names as its best second product, has better data and could come first.

## Source register

Links were read on 2026-12-31. Only facts are used, in our own words. No text, table or figure is
copied, and no licensed database was used.

| Key | Source | Part used | Reuse basis |
| --- | --- | --- | --- |
| 1 | 5E Advanced Materials (22 December 2026), [press release on the Searles Valley initial assessment](https://ca.finance.yahoo.com/news/5e-advanced-materials-publishes-searles-133000688.html) | Highlights, property description, resource notes, recommendations | Copyrighted, facts cited. Company statement |
| 2 | MarketBeat (7 October 2026), [report on the acquisition call](https://finance.yahoo.com/markets/stocks/articles/5e-advanced-materials-buys-searles-060202394.html) | Operating assets; pricing, costs and volume | Copyrighted, facts cited. Secondary report of company statements |
| 3 | 5E Advanced Materials (October 2026), [integration details](https://finance.yahoo.com/markets/stocks/articles/5e-advanced-materials-provides-additional-123000586.html) | Volume recovery and by-products | Copyrighted, facts cited. Company statement |
| 4 | Bondoro (2026), [case summary, Searles Valley Minerals](https://bondoro.com/searles-valley-minerals/) | Operations overview, processing plants, events leading to the filing | Copyrighted, facts cited. Secondary summary of court filings |
| 5 | Searles Valley Minerals (January 2020), [Technical Bulletin 5500, V-BOR](https://incidetechnologies.com/wp-content/uploads/2022/10/V-BOR-Tech-Bulletin-2020.pdf), reseller copy | pp. 1–2 | Copyrighted, single values cited |
| 6 | US EPA, [Identification and Description of Mineral Processing Sectors: Sodium Sulfate](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/id4-sod.pdf) | PDF pp. 3, 6 | US government work |
| 7 | Smith, USGS (1979), [Professional Paper 1043](https://pubs.usgs.gov/pp/1043/report.pdf) | p. 5; pp. 116–117, Table 22 (PDF pp. 12, 123–124) | US government work |
| 8 | US EPA, [Identification and Description of Mineral Processing Sectors: Boron](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/id4-bor.pdf) | PDF pp. 5, 8 | US government work |
| 9 | Hellmers, West End Chemical Company (1929), [US 1,733,537](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/1733537), recovering borax from brine | pp. 1–4 | Expired patent, facts cited |
| 10 | Chemtob and Marcote, Occidental Petroleum (1976), [US 3,977,835](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3977835), cooling process for selective salt crystallisation | col. 1–4 | Expired patent, facts cited |

**Encyclopedia chapters.** The Kirk-Othmer record is Butts, "Chemicals from Brine" (2003),
[doi:10.1002/0471238961.0308051302212020.a01.pub2](https://doi.org/10.1002/0471238961.0308051302212020.a01.pub2).
Only its Crossref metadata was read. Ullmann's "Potassium Compounds", named in the issue, was not
read either. No value here comes from them, and their relevant sections are **OPEN**.

**Not reached.** These requests were refused or failed and were not retried:

- SEC EDGAR: the operator's 2026 filings, including the technical report summary.
- Mojave Desert Air Quality Management District: the operating permit for the three plants. Its
  equipment and emission limits are **OPEN**.
- EPA AP-42 section 8.12 on sodium carbonate, at the address we tried.
- Nasdaq and PR-Inside copies of the operator's press releases. Yahoo Finance carried the
  December release.
