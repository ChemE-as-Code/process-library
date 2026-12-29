# Benzene from coke-oven crude benzole by hydrorefining

**Reference case proposed for [#866](https://github.com/ChemE-as-Code/process-library/issues/866)**: 1 t of
high-purity benzene from the light oil (crude benzole) of by-product coke ovens, by catalytic hydrorefining
and extractive distillation. The parent tracker is
[#174](https://github.com/ChemE-as-Code/process-library/issues/174).

This is an **unreviewed** brief. **Maturity is not assessed and no process ID is reserved.** Numbers in
parentheses such as (1) point to the [source register](#source-register). Every value without a source is
**ASSUMED**, *calculated* here, or **OPEN**.

**Main results:**

- **The gap is crude benzole.** The library already has a process for the four other routes. `coke-oven-1`
  makes crude benzole, but nothing refines it.
- **The route runs at scale**: ten hydrorefining units of 50,000 to 200,000 t/a of feed were completed
  between 2007 and 2010 (1, p. 35).
- **About 1.68 t of light oil and at least 3.6 kg of hydrogen per tonne of benzene**, with 372 kg of toluene,
  170 kg of C8 aromatics, 43 kg of C9+ and 54 kg of non-aromatic raffinate.
- **Sulfur sets the design.** The feed carries 0.55 wt% sulfur. Meeting 1 ppm of thiophene needs about
  99.996% conversion.
- **One coke plant is too small.** The smallest listed unit needs the benzole of at least 3.2 plants the size
  of `coke-oven-1`, about 4.5 Mt/a of coke.

## Routes, library coverage and scale

| Route | Library coverage (all concept, unreviewed) | Demonstrated scale |
| --- | --- | --- |
| Extraction from catalytic reformate | `btx-1`: sulfolane liquid-liquid extraction, 100 t/h of reformate | 140,000 t/a of benzene, Al-Jubail, 2012 (1, p. 34). About 45% of US benzene in the early 1990s (2, p. 3-5) |
| Pyrolysis gasoline | `pygas-hydrotreating-1`: two hydrogenation stages to a C6–C8 cut, 100 t/h. Extraction from that cut is not covered | 733,000 t/a of hydrogenation feed and 210,000 t/a of benzene, Singapore, 2010 (1, pp. 34–35) |
| Toluene hydrodealkylation | `hda-1`: thermal, 100 kt/a of benzene | About 397 kt/a (454 million L) of benzene "from toluene", Plaquemine, listed for January 1993 (2, p. 4-3). The table does not separate this route from the next, so its **own scale is OPEN** |
| Toluene disproportionation | `toluene-disproportionation-1`: mordenite, 9.21 t/h of toluene | A selective unit ran a full 500-day cycle at the Gela refinery, Italy (3). **Capacity OPEN** |
| **Crude benzole** | **Feed only**, from `coke-oven-1`. **No refining process** | **Units of 50,000–200,000 t/a of feed** (1, p. 35); details below |

Litres are converted with 0.875 kg/L (13). In `coverage.yaml` the entry `btx` lists the variants
`reformate`, `pygas` and `hda`. Crude benzole is not among them.

**Evidence for crude benzole:**

- **China, 2007–2010:** ten hydrorefining units: two of 50,000, five of 100,000, one of 150,000 and two of
  200,000 t/a of feed. The licensor's list also gives the matching extractive distillation plants (1, pp. 34–35).
- **Gelsenkirchen, Germany:** a site that distils and processes crude benzene, about 300,000 t/a of benzene,
  toluene and xylenes according to trade press of 30 November 2026 (4).
- **USA:** coke-oven light oil plants at Clairton (170 million L/a, about 149 kt/a) and Catlettsburg (208 million
  L/a, about 182 kt/a), listed for January 1993 (2, p. 4-2). Present status is **OPEN**.
- **Share:** about 3% of US benzene in the early 1990s (2, p. 3-5) and about 5% of world benzene (1, p. 6; year
  **OPEN**).

These are capacities and licensor or press statements, not measured production.

**Two ways to refine crude benzole:**

| Option | What it does | Decision |
| --- | --- | --- |
| **Hydrorefining at about 340–350 °C, then extractive distillation** | Removes sulfur and saturates olefins; toluene and xylenes stay as products | **Reference.** The listed plants use this type (1, pp. 15, 19) |
| Single high-temperature stage over chromia-alumina, about 620 °C | Also cracks the non-aromatics and dealkylates part of the toluene and xylenes, so no extraction is needed | Variant. In (5, Example V) benzene rises from about 59 to 65 kg per 100 kg of reactor feed, *calculated* from the assay and liquid yield, reading the liquid analysis as wt% (**ASSUMED**) |

The older acid wash does not remove thiophene effectively and loses benzene (6, col. 1, l. 36–40).

## Product, feed and outlet

**Product: high-purity benzene, 99.9 mol%, thiophene at most 1 ppm by weight.**

| Item | Value | Source |
| --- | --- | --- |
| Commercial purity | 99.8 to 99.95% | (7), section 4.2.2.2, p. 199 |
| Thiophene limit | At most 1 ppm by weight, named as the industrial specification | (8), col. 1, l. 30–33 |
| Reached from light oil | 99.90 mol% benzene, 0.89 ppm thiophene | (5), Example V, col. 14, l. 15–20 |
| Bromine index | Below 1 after clay treatment | (5), Example V, col. 14, l. 22–23 |
| Non-aromatics, toluene, total sulfur, nitrogen, chloride | **OPEN** | The grade standards are not open; `hda-1` DESIGN.md D-002 names them |

**Feed: coke-oven light oil boiling from about 60 to 150 °C** (5, Example V, col. 13, l. 56–71). The stated assay
adds up to 100.0 vol%.

| Component | Stated, vol% | Used here, wt% |
| --- | ---: | ---: |
| Benzene | 60.3 | 60.5 |
| Toluene | 22.6 | 22.5 |
| C8 aromatics | 7.9 | 7.8 |
| C9 aromatics | 1.3 | 1.3 |
| Indene | 0.4 | 0.4 |
| Indane | 0.8 | 0.9 |
| Paraffins | 1.5 | 1.2 |
| Olefins, naphthenes and thiophenes together | 5.2 | 5.4, split below |
| **Total sulfur** | — | **0.55** (stated as wt%) |

*Calculated* split of the last group:

- **Thiophene 1.44 wt%** (1.13 vol%), taking all sulfur as thiophene (**ASSUMED**): 0.55 × 84.14 / 32.06.
  Two other light oils in the same patent hold 1.0 and 1.1 vol% (5, col. 6, l. 31 and 73), and three in (9)
  hold 1.01 to 1.13 vol% (Table 1, col. 5, sum of the thiophene rows).
- **Styrene 2.4 wt%** (2.29 vol%), **ASSUMED** equal to run 1 of (9, Table 1, col. 5), whose benzene, toluene
  and C8 contents are close to this feed.
- **The remaining 1.8 vol%** is counted as half cyclohexene and half cyclohexane (**ASSUMED**).

This feed is a **cut** of crude benzole. Its forerunnings (carbon disulfide, cyclopentadiene) and heavy ends
are already gone. The yield of the cut from raw benzole is **OPEN**.

**Outlet:** dry benzene from the product column at the plant fence. Toluene, C8 aromatics, C9+ aromatics and
raffinate leave as separate liquids.

### What a real feed changes in `coke-oven-1`

`coke-oven-1` carries its crude benzole **as pure benzene**: 11.15 kg per t of coke (DESIGN.md D-009), or 15.6 kt/a at
160 t/h and 8,760 h/a.

| Quantity, *calculated* for 15.6 kt/a | As pure benzene | With the feed above |
| --- | ---: | ---: |
| Benzene that can be sold, kt/a | 15.6 | 9.3 |
| Sulfur in the benzole, t/a | 0 | 86 |
| Hydrogen consumed in refining, t/a | 0 | at least 33 |

A process fed with the proxy would need no refining at all and would overstate benzene by about two thirds. The
real benzole also holds 0.061 kg of sulfur per t of coke, about 3% of the 1.92 kg that `coke-oven-1` recovers.
That model carries no organic sulfur (its limitation L-2).

## Boundary and steps

**Functional unit:** 1 t of benzene in the product above. **Reference size (ASSUMED):** 100,000 t/a of feed, the
most frequent size in (1, p. 35), which gives about 59,600 t/a of benzene.

**Inside:** receipt of the light-oil cut, hydrorefining with its gas loop, stabiliser, extractive distillation,
clay treatment and product columns. **Outside:** coking and benzole recovery (`coke-oven-1`), removal of
forerunnings and heavy ends, hydrogen production, and treatment of the acid gas. If the plant receives raw
benzole, the prefractionation moves inside.

```text
light oil ─> evaporator ─> pre-reactor ─> heater ─> main reactor ─> separator ─> stabiliser ─> deheptaniser
hydrogen ──────^   │           Ni-Mo                    Co-Mo         │ gas           │              │       │
                   v                                                  └─> recycle     v           C7 and     C8+
             heavy residue                                             and purge   H2S, gas       lighter     │
                                                                                                    v         v
          raffinate <── extractive distillation (N-formylmorpholine) <──────────────────────────────┘   C8 column
                                  │                                                                      │    │
                                  └─> benzene/toluene column ─> BENZENE, toluene                         C8  C9+
```

| Step | Reported operation | Source |
| --- | --- | --- |
| Evaporation in hydrogen | Styrene, indene and dienes polymerise on hot surfaces. The high-boiling residue can be held to 0.5–1% of the feed | (10), col. 1, l. 50–58; col. 6, l. 29–32 |
| Catalysts | Nickel-molybdenum in the pre-reactor, cobalt-molybdenum in the main reactor, gas phase | (1), p. 19 |
| Main reaction, example A | 8 t/h of crude benzene, 100 atm, 340 °C, molybdenum catalyst; 0.5 wt% residue; "up to 99.0%" yield; product with less than 1% non-aromatics | (11), col. 4, l. 12–42 |
| Main reaction, example B | 60 atm with at least 20 atm of hydrogen, 350 °C, cobalt molybdate on alumina | (12), Example 3, col. 2, l. 55–71 |
| Pre-hydrogenation | 208, 307 and 366 °C at 600 psig and 8.1 h⁻¹: styrene and indene 96–100% converted, thiophenes only 52–80% | (9), col. 4, l. 55–59; Table 1, col. 5 |
| Arsenic | 150–200 ppb in the feed; without a guard bed the desulfurisation catalyst has an impractically short life | (5), col. 6, l. 60–64 and 74 |
| Extractive distillation | 2.0–3.5 kg of solvent per kg of feed; 0.1–1.0% of the benzene lost to the raffinate. Measured on a **reformer** cut, not on benzole | (14), col. 4, l. 64–66; col. 5, l. 13–14 |

**Why not the sulfolane step of `btx-1`?** Liquid-liquid extraction stops being effective above about 50% aromatics (14,
col. 1, l. 28–31). The hydrorefined liquid here is about 97% aromatic (*calculated*).

In (9, Table 1) the printed 77% thiophene conversion of run 3 does not follow from its own rows, which give 68%.
Runs 1 and 2 do reproduce. The balance does not use these conversions.

## Screening mass balance

### Reactions

| No. | Reaction | H₂, kg/t benzene |
| --- | --- | ---: |
| R1, sulfur | C₄H₄S (thiophene) + 4 H₂ → C₄H₁₀ + H₂S | 2.32 |
| R2 | C₈H₈ (styrene) + H₂ → C₈H₁₀ (ethylbenzene) | 0.77 |
| R3 | C₆H₁₀ (cyclohexene) + H₂ → C₆H₁₂ | 0.35 |
| R4 | C₉H₈ (indene) + H₂ → C₉H₁₀ (indane) | 0.13 |
| **Total** | | **3.56** |

Raw benzole would add **R5: CS₂ + 4 H₂ → CH₄ + 2 H₂S**. R5 is not counted because this feed starts at about 60 °C and
carbon disulfide boils at about 46 °C (17, table, cols. 7–8). Nitrogen and oxygen compounds (to ammonia and water) are **OPEN**.

### Arithmetic

1. Volume percent is converted to mass with liquid densities at 20 °C (13); the mixture is 0.872 kg/L.
2. Hydrorefining keeps **99.0%** of every hydrocarbon product (**ASSUMED**, the upper end stated in (11)). The 1.0% lost is
   split into residue, 0.5% of the feed as in (11), and off-gas for the rest (**ASSUMED**).
3. Extractive distillation recovers **99.5%** of the benzene and toluene (**ASSUMED**, inside the 0.1–1.0% loss of (14)).
4. Benzene recovery = 0.990 × 0.995 = 0.985.
   **Feed = 1,000 / (0.6047 × 0.985) = 1,679 kg.**
5. Thiophene = 1,678.8 × 0.01443 = 24.2 kg, or 0.288 kmol. R1 then gives 9.8 kg of H₂S, 16.7 kg of butane and
   uses 0.288 × 4 × 2.016 = 2.32 kg of H₂.
6. C8 product = 0.99 × (131.1 + 39.6 × 106.165 / 104.149) = 169.8 kg.

| In | kg/t | Out | kg/t |
| --- | ---: | --- | ---: |
| Light oil | 1,678.8 | **Benzene** | **1,000.0** |
| Hydrogen, reacted only | 3.6 | Toluene | 372.2 |
| | | C8 aromatics (xylenes, ethylbenzene) | 169.8 |
| | | C9+ aromatics, with indane | 43.4 |
| | | Raffinate: 47.0 non-aromatics, 5.0 benzene, 1.9 toluene | 53.9 |
| | | Hydrogen sulfide (9.2 as sulfur) | 9.8 |
| | | Butane from R1, to off-gas | 16.7 |
| | | Lost hydrocarbons: 8.4 residue, 8.2 off-gas | 16.6 |
| **Total** | **1,682.4** | **Total** | **1,682.4** |

**Closure residual: 0.0 kg/t, by construction.** Every outlet is computed from the feed and the reactions, so this tests
the arithmetic, not a plant. Sulfur also closes: 9.2 kg in and out. The 0.1% of impurities in the product is neglected.

### Independent checks

| Check | Result |
| --- | --- |
| **Product per feed against listed plants** (1, pp. 34–35) | Benzene, toluene and C8 are 91.9% of the feed here. The capacities of nine plants with both figures give 85 to 94%; Baoshan, for benzene and toluene only, gives 80.8% against 81.7% here. These are nameplate ratios, not yields |
| **Aromatics kept in mild treatment** | (5), Example I: 2,653 gal/h of products from 2,885 gal/h at 92.1% aromatics = 99.8% by volume (col. 3, l. 2–6; col. 3, l. 74 to col. 4, l. 2). Example II of the same patent reports only about 95.5% (col. 6, l. 54–57) |
| **Thiophene conversion needed** | 24.2 kg of thiophene per 1,015 kg of benzene is 23,900 ppm. Reaching 1 ppm in the product needs 99.996%, if none is removed elsewhere |

### Hydrogen

The 3.6 kg is a **lower bound**: it leaves out dissolved gas, the purge and ring hydrogenation. Example B (12, col. 2, l.
46 and 55–58) feeds 235 L of coke-oven gas with 54% hydrogen per kg of crude benzene. That is 127 L of hydrogen per kg,
or 19 kg per t of benzene, more than five times the reacted amount. The rest goes to the purge and to reactions of the gas's
own carbon monoxide and olefins. **Make-up may therefore lie anywhere from about 4 to 19 kg/t**; the actual figure is **OPEN**.

Coke-oven gas could supply it. (10, col. 1, l. 44–47) names it as a hydrogen source, and `coke-oven-1` exports gas with 61.5 vol%
hydrogen. Whether the plant uses this gas directly or purified hydrogen is **OPEN**.

### Sensitivity

| Case | Light oil, kg/t | H₂ reacted, kg/t | Raffinate, kg/t |
| --- | ---: | ---: | ---: |
| **Reference** | **1,679** | **3.56** | **54** |
| Sulfur 0.30 / 0.80 wt% (**ASSUMED** range) | 1,676 / 1,682 | 2.61 / 4.52 | 62 / 46 |
| Styrene 1.70 / 3.20 vol%, runs 2 and 3 of (9) | 1,678 / 1,680 | 3.48 / 3.69 | 63 / 40 |
| Hydrorefining keeps 95.5%, as in Example II of (5) | 1,740 | 3.69 | 54 |
| Benzene and toluene loss to raffinate 0.1 / 1.0% | 1,672 / 1,687 | 3.55 / 3.58 | 48 / 61 |
| Other assay: Example II of (5), 66.8 vol% benzene (col. 6, l. 22–33) | 1,517 | 2.77 | 31 |

The last row counts only the thiophenes that assay lists (0.48 wt% sulfur). It states 0.75 wt% in total, so about 0.27 wt%
is unidentified. **The benzene content of the feed matters most.**

## Co-products, wastes and allocation

| Stream | Destination |
| --- | --- |
| Toluene, C8 aromatics | Products. The C8 stream holds the ethylbenzene from styrene, so it is not a pure xylenes grade |
| C9+ aromatics, raffinate | Solvent, fuel or cracker feed: **OPEN** |
| Acid gas, 9.2 kg of sulfur per t of benzene | Sulfur recovery. One option is the Claus plant of the coke works |
| Off-gas | Fuel for the heaters, after H₂S removal (**ASSUMED**) |
| Heavy residue, spent catalyst, clay and solvent residue | Amounts **OPEN** apart from the residue. In the USA, light-oil refining sump residues are listed hazardous waste K144 (15) |
| Alkaline wash and water, used in example A (11, col. 4, l. 33–36) | **OPEN** |

**Proposed allocation: by mass over the five liquid products**: benzene 61.0%, toluene 22.7%, C8 aromatics 10.4%, raffinate
3.3%, C9+ 2.6%. The [system model](../system-model.md), section 2, step 3, uses mass when the highest price per kg is at
most five times the lowest. **The prices are not sourced, so the choice stays OPEN.** Two points need care:

- If the raffinate or C9+ is sold as fuel, its share needs a separate decision.
- The feed arrives with the energy-based share that `coke-oven-1` gives its benzole (0.0129 of the coke plant, DESIGN.md
  D-011). That burden scales with the feed mass, so the pure-benzene proxy understates it per tonne of benzene.

## Feed pooling

*Calculated* with 11.15 kg of benzole per t of coke and 1.40 Mt/a of coke from `coke-oven-1`, both at 8,760 h/a.

| Hydrorefining feed, t/a | Coke needed, Mt/a | Plants like `coke-oven-1` | Benzene, kt/a |
| ---: | ---: | ---: | ---: |
| 50,000, smallest listed | 4.5 | 3.2 | 30 |
| **100,000, reference** | **9.0** | **6.4** | **60** |
| 200,000, largest listed | 17.9 | 12.8 | 119 |

- `coke-oven-1` DESIGN.md D-009 quotes a benzole range of 9.1 to 14 kg per t of coke. At those ends the smallest unit needs
  5.5 or 3.6 Mt/a of coke.
- **These are minimum values.** They treat all crude benzole as usable feed; the part lost as forerunnings and heavy ends is
  **OPEN**.
- A process entry therefore needs a **merchant or pooled feed**, with transport of a benzene-rich liquid, instead of a one-to-one
  link to `coke-oven-1`.

## Hazards

**Not assessed.** What the sources state:

- US rules limit benzene in workplace air to 1 ppm over 8 hours and 5 ppm over 15 minutes (16).
- The process handles hydrogen at tens of bar, hydrogen sulfide and flammable liquids near 350 °C.
- Polymer fouling of the evaporator forces shutdowns. (10, col. 6, l. 35–37) reports intervals above one year.

**OPEN:** storage and transport emissions of the pooled feed, high-temperature hydrogen and sulfide corrosion, catalyst
unloading, and relief and acid-gas release cases.

## Open questions

**These block a Tier 1 entry:**

1. **Hydrogen make-up and purge**, and the hydrogen source.
2. **Steam, fuel and electricity.** No open figure was found for this route. The BREF chapter excludes coke-oven feedstock (7,
   p. 192). Its ranges for pyrolysis gasoline, 418–462 kWh/t for hydrofining and 633–1,564 kWh/t for extraction (7, Table 4.3,
   p. 217), show the order of magnitude only.
3. **Raw benzole assay** with forerunnings, heavy ends, nitrogen and oxygen, and the yield of the 60–150 °C cut.
4. **Prices** of the five liquid products, for the allocation.
5. **Feed pooling:** how many coke plants, and the transport between them.

**These also block a Tier 2 entry:**

6. **Desulfurisation kinetics** down to 1 ppm of thiophene, and the extent of benzene ring hydrogenation.
7. **Phase equilibria** of benzene, toluene and C6–C7 non-aromatics with N-formylmorpholine, and solvent loss.
8. **Extractive distillation data on hydrorefined benzole.** The source used here ran a reformer cut.
9. **Catalyst life**, arsenic guard and clay consumption.
10. **A current, openly readable benzene specification.**

**Library work a later change would need:** a variant under `btx` in `coverage.yaml` (a maintainer's decision), a composition for the
slug `crude-benzole`, and slugs for thiophene and N-formylmorpholine, which `chemicals/chemicals.yaml` does not have.

**Related issues:** [#970](https://github.com/ChemE-as-Code/process-library/issues/970) (coke-oven gas recovery),
[#1253](https://github.com/ChemE-as-Code/process-library/issues/1253) (coal tar),
[#1102](https://github.com/ChemE-as-Code/process-library/issues/1102) (para-xylene). The [thiophene brief](1683-thiophene.md)
covers a synthetic route, not recovery from benzole.

## Source register

Accessed 2026-12-29. A patent example shows what was tried, not what a plant runs. US patent text is typically free of
copyright under the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites). Patents are cited by the printed
column and line, which may be off by one line.

| No. | Source | Used for | Access and reuse |
| ---: | --- | --- | --- |
| 1 | ThyssenKrupp Industrial Solutions, [*Aromatics* brochure](https://ucpcdn.thyssenkrupp.com/_legacy/UCPthyssenkruppBAIS/assets.files/products___services/chemical_plants___processes/tkis_aromatics.pdf), undated | Plant capacities, process sequence, catalysts | Free to read, company copyright, no open licence. Single facts restated; no balance input |
| 2 | US EPA (1998), [*Locating and Estimating Air Emissions from Sources of Benzene*](https://www.epa.gov/sites/default/files/2020-11/documents/benzene_pt1.pdf), EPA-454/R-98-011 | Shares and US capacities in the 1990s | US government report. Table 4-1 rests on a commercial directory, so only three capacities are restated |
| 3 | F. Gorra, L. L. Breckenridge, W. M. Guy and R. A. Sailor (1992), *Selective toluene disproportionation process proven at Italian refinery*, Oil & Gas Journal 90 (41), [OSTI record](https://www.osti.gov/biblio/6994111) | Demonstration of disproportionation | Abstract only was read; article under copyright |
| 4 | ChemXplore, [*Rain Carbon to acquire Arsol Aromatics assets*](https://chemxplore.com/news/rain-carbon-acquires-arsol-aromatics), 30 November 2026 | Gelsenkirchen capacity | Trade press, copyright; one figure restated |
| 5 | [US 3,081,259](https://patentimages.storage.googleapis.com/pdfs/US3081259.pdf), *Coke oven light oil purification*, J. J. Donovan and A. H. Weiss, Air Products and Chemicals, 1963 | **Reference feed**, product analysis, aromatics recovery, one-stage variant | US patent |
| 6 | [US 2,951,886](https://patentimages.storage.googleapis.com/pdfs/US2951886.pdf), *Recovery and purification of benzene*, T. H. Paulsen, Ashland Oil & Refining, 1960 | Limits of the acid wash | US patent |
| 7 | European Commission, JRC (2017), *BAT Reference Document for the Production of Large Volume Organic Chemicals*, JRC109279, [archived PDF](https://web.archive.org/web/2020id_/https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/JRC109279_LVOC_Bref.pdf) | Purity range, scope, energy ranges of related units | EU document, reuse with acknowledgement; single figures restated |
| 8 | [US 4,463,206](https://patentimages.storage.googleapis.com/pdfs/US4463206.pdf), *Process for producing benzene by hydrodealkylation of a hydrocarbon fraction comprising alkyl-aromatic hydrocarbons, olefinic hydrocarbons and sulfur compounds*, M. Derrien and J. Cosyns, Institut Français du Pétrole, 1984 | Thiophene limit | US patent |
| 9 | [US 3,207,802](https://patentimages.storage.googleapis.com/pdfs/US3207802.pdf), *Purification of coke-oven light oil*, J. B. Maerker, H. Shalit and A. H. Weiss, Air Products and Chemicals, 1965 | Styrene and thiophene contents, pre-hydrogenation | US patent |
| 10 | [US 5,767,332](https://patentimages.storage.googleapis.com/pdfs/US5767332.pdf), *Process and apparatus for producing aromatic hydrocarbon composition*, H.-J. Vollmer, U. Ranke, R. Wieczorkowski and T. R. Narasimhan, Krupp Koppers, 1998 | Evaporation, residue, fouling | US patent |
| 11 | [US 2,701,267](https://patentimages.storage.googleapis.com/pdfs/US2701267.pdf), *Process for refining oils containing benzene and/or benzene hydrocarbons*, W. Urban and H. Stärker, Scholven-Chemie, 1955 | **Hydrorefining yield and residue** | US patent |
| 12 | [US 2,957,925](https://patentimages.storage.googleapis.com/pdfs/US2957925.pdf), *Method of treating a crude benzene with purified coke oven gas*, W. Oettinger, BASF, 1960 | Conditions, hydrogen supply | US patent |
| 13 | [`chemicals` 1.5.2](https://pypi.org/project/chemicals/1.5.2/), Python package, C. Bell: `MW` for molar masses, `COSTALD` (Hankinson and Thomson 1979, not read here) for liquid densities | Molar masses, densities at 20 °C. C8 as m-xylene, C9 as 1,2,4-trimethylbenzene, paraffins as n-heptane (**ASSUMED**) | MIT |
| 14 | [US 5,401,365](https://patentimages.storage.googleapis.com/pdfs/US5401365.pdf), *High purity benzene production using extractive distillation*, G. T. Chen, B. M. Balaban, G. Emmrich and B. Firnhaber, 1995 | **Extractive distillation loss**, solvent ratio, limit of liquid extraction | US patent |
| 15 | [40 CFR 261.32](https://www.ecfr.gov/current/title-40/section-261.32), hazardous wastes from specific sources | Waste listing K144 | US regulation, public domain |
| 16 | [29 CFR 1910.1028](https://www.ecfr.gov/current/title-29/section-1910.1028), benzene, paragraph (c) | Exposure limits | US regulation, public domain |
| 17 | [US 3,449,460](https://patentimages.storage.googleapis.com/pdfs/US3449460.pdf), *Upgrading of coke oven light oils*, M. O. Tarhan, Bethlehem Steel, 1969 | Boiling points of the forerunnings | US patent |

**Not consulted:** the Ullmann and Kirk-Othmer articles and the inventory databases named in #866. No value comes from them.
