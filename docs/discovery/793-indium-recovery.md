# Indium recovery and refining

**Unreviewed discovery brief for [#793](https://github.com/ChemE-as-Code/process-library/issues/793) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** P2 candidate. No process ID is reserved. Maturity is **not assessed**. Sources S1–S12 are in the [register](#source-register).

**Proposal.** Recover indium from the Waelz oxide that a zinc plant makes from its own leach residue, and refine it to 99.99% metal. Three findings shape the next step:

- **It is a side stream of a zinc circuit.** About 3.9 t of dry oxide, carrying about 1.9 t of zinc, passes through for each kilogram of indium.
- **The best open balance does not close.** The source reports a 76% yield, but its own stream table puts 65% of the indium in the product liquor and leaves 15% unlocated.
- **The allocation rule decides the footprint.** Indium takes about 0.06% of the shared burden by mass and 6.4% by economic value, a factor of about 114.

## Boundary

| Decision | Reference case |
| --- | --- |
| Host residue | Iron-rich residue from the neutral leach of roasted zinc concentrate. It holds the indium with zinc ferrite (S1, [0002]; S2, col. 1, background) |
| Feed at the gate | **Waelz oxide fumed from that residue in the zinc plant's own kiln**, 0.04% In, dry basis (S1, Attachment 2). The same patent's examples give 0.038% and 0.051% ([0059], [0065]) |
| Product | Indium ingot, at least 99.99% In (S1, [0045]) |
| Functional unit | **1 kg of indium contained in 99.99% ingot**, so 1.0001 kg of ingot at the grade limit (*calculated*) |
| Inside | Oxide leach, indium–iron precipitation, releach, iron reduction, zinc cementation, two-stage cement leach, reprecipitation, solvent extraction, aluminium cementation, caustic melting, casting |
| Outside | Mining, roasting, neutral leach, Waelz kiln, zinc purification and electrowinning, lead smelting of the residues, electrorefining, 5N and purer grades, indium compounds |
| Scale | **15 t/a, ASSUMED.** This is the S1 flow (Attachment 2) at an **ASSUMED** 8,000 h/a. For comparison, S3 (p. 99) estimates 21 t for France and 40 t for Canada in 2025 |

**Other elements in the feed.** S1 gives only the indium assay. The BREF gives a typical range for Waelz oxide from zinc leach residue: 45–52% Zn, 15–21% Pb, 2–5% Fe, 0.6–1.2% Cd and 0.15–0.25% As (S4, Table 6.36, p. 677). It describes the Polish plant ZGH Bolesław and lists no indium. Combining the two assays is **ASSUMED**. One matched assay is needed.

**Not the same as #1714.** The [Waelz oxide brief](1714-waelz-oxide.md) covers oxide from steelworks dust. Neither that brief nor S4 gives an indium content for it, so it cannot supply this case without an assay.

## Industrial evidence

| Plant | What the source shows | Fit with the reference |
| --- | --- | --- |
| **Trail, Canada** (Teck) | Lead smelter fume with 0.05–0.2% "In or Ge" is leached. Ferric iron and more fume then precipitate the indium. The precipitate is releached and goes to solvent extraction. About 36 t/a at 99.998% and 99.9999% (S5, §3.4.2, p. 19) | **Same sequence, different fume.** Germanium is recovered too |
| **Kidd Creek, Canada** (Falconbridge) | Indium from the zinc plant leachate by solvent extraction, sent to the United States for refining (S5, p. 19). 20–24 t/a in 1997–2001 (S5, Table 4, p. 27) | Supports solvent extraction, and a gate at crude product. Historical |
| **Auby, France** (Nyrstar) | Roast–leach–electrolysis zinc plant (S10). It sold a 25% indium concentrate before it began making 99.998% metal in 2012 (S6, p. 35.3). Capacity 70 t/a, output 29.8 t in 2017 (S7, Indium section) | Confirms integration in a zinc plant. Its indium flowsheet is not published |
| **Hoboken, Belgium** (Umicore) | Indium from dusts and residues of the lead refinery (S6, p. 35.3) | A lead–copper host, so a separate case |

S1 is a patent application by Votorantim, a zinc producer. It calls Attachment 2 a simulation of the industrial flow for October 2006. Whether a plant ran this flowsheet is **OPEN**. The BREF confirms that such units exist and that many are commercially confidential (S4, §6.1.4.3, p. 633).

World refinery output was about 1,100 t in 2025, with China at 760 t (S3, p. 99, estimates).

## Route selection

| Route for zinc leach residue | Decision |
| --- | --- |
| **Fume, leach the oxide, precipitate indium with iron, releach, extract with a dialkylphosphoric acid** (S1) | **Reference.** The kiln leaves most iron in the slag, the source has a stream table, and Trail uses the same core sequence |
| Extract indium directly from the leach liquor (S8) | Alternative, with fewer steps. About 90% was extracted per contact from 0.035 g/L In (S8, col. 4, Example 1), but the whole zinc liquor must pass the extraction unit. Laboratory evidence |
| Leach concentrate without roasting, then precipitate indium with Waelz oxide (S2) | Alternative for direct-leach plants. Laboratory yields of 93% for precipitation and 88% for releach, about 82% overall (S2, cols. 5–6, Example 1) |
| Leave indium in jarosite or goethite | No recovery. These iron precipitates usually carry the indium out of the circuit (S8, col. 1) |

For final refining:

- **Aluminium cementation, caustic melting and an ammonium chloride treatment** are the reference. S1 reports 99.992% and 99.993% metal by this route ([0063], [0069]).
- **Electrorefining** is an option for 99.995% ([0047]–[0057]). The reference grade does not need it.

### Steps and conditions

All values are from S1. They are patent conditions, not plant records.

| Step | Condition | Paragraph |
| --- | --- | --- |
| 1. Oxide leach | 70–80 °C, 50–70 g/L free H₂SO₄, 2–4 h. Lead stays in the solid | [0022] |
| 2. Pre-neutralisation | 60–80 °C, about 1 h, to 10–15 g/L acid | [0022] |
| 3. Precipitation with iron | 70–80 °C, about 1 h. Solid with 0.2–0.5% In. Zinc sulfate solution returns to the zinc plant | [0023] |
| 4. Releach | About 400 g/L acid, 60–90 °C, 3 h | [0025] |
| 5. Second neutralisation | 60–70 °C, about 1 h, to 15–20 g/L acid | [0026] |
| 6. Ferric reduction | Sulfide concentrate, 90–95 °C, 2 h | [0027] |
| 7. Zinc cementation | 60–70 °C, 2 h, final pH 4.0–4.2 | [0027] |
| 8. Cement leach, countercurrent | 90 °C, weak then strong acid. Leaves a copper-rich solid | [0028] |
| 9. Reprecipitation and releach | pH 4–4.5, then 60–80 °C, giving 1.5–5 g/L In | [0029]–[0031] |
| 10. Solvent extraction | 25% "DEPA" in kerosene, organic to aqueous 1:7.5. Strip with 6 M HCl at 3:1 | [0034]–[0036] |
| 11. Aluminium cementation | Up to 24 h, or down to 0.02 g/L In | [0040] |
| 12. Melting and casting | 260 °C under NaOH, optional NH₄Cl | [0042]–[0044] |

"DEPA" is **ASSUMED** to mean di(2-ethylhexyl) phosphoric acid, D2EHPA. S8 uses that extractant by name.

## Screening indium balance

**Basis: 1 kg of indium in ingot.** Steps 1–9 use the hourly indium flows of S1, Attachment 2, scaled by 1 / (1.9573 × 0.9602) = 0.5321. Attachment 2 stops at the extraction feed, so steps 10–12 are **ASSUMED**:

- extraction and stripping recover 98%
- cementation recovers 99.98%, *calculated* from 97 g/L falling to 0.02 g/L (S1, [0040], [0068]) at constant volume
- melting and casting recover 98%, with the rest in the dross.

Together these three give 96.02%.

| Indium in | kg | Indium out | kg |
| --- | ---: | --- | ---: |
| Waelz oxide to step 1 | 1.0337 | **Refined ingot** | **1.0000** |
| Waelz oxide to step 2 | 0.3720 | Zinc sulfate solution, *returned to zinc plant* | 0.0575 |
| Waelz oxide to step 3 | 0.1215 | Zinc–ferrous solution, *returned to zinc plant* | 0.0741 |
| Waelz oxide to step 5 | 0.0346 | Lead solids, steps 1, 2 and 4 | 0.0739 |
| Sulfide concentrate to step 6 | 0.0440 | Lead–zinc sulfide solids, step 6 | 0.0409 |
| | | Copper–arsenic solid, step 8 | 0.0101 |
| | | Solution to effluent treatment, step 9 | 0.0113 |
| | | Gypsum, step 9 | 0.0532 |
| | | Raffinate and strip losses, step 10 | 0.0208 |
| | | Spent cementation liquor, step 11 | 0.0002 |
| | | Dross, step 12 | 0.0204 |
| | | **Unlocated in the source** | **0.2434** |
| **Total** | **1.6058** | **Total** | **1.6058** |

The balance closes only because the unlocated indium has its own line. **Do not book that line as an emission or as product.** The acid liquor from the strong leach is an internal return, so it is not in the table.

Overall recovery is 1 / 1.6058 = **62.3%** (*calculated*).

### Why the reported yield is not used

All flows here are kg/h of indium from Attachment 2 and all results are *calculated*.

- **In** — 2.9353 with the oxide and 0.0827 with the sulfide concentrate, 3.0180 in total.
- **Out** — 1.9573 in the extraction feed and 0.6032 in the listed outlets. The remaining 0.4575 (15.2%) is unlocated.
- **Recovery to the extraction feed** — 64.9% by the product flow, or 80.0% if only listed losses count. The attachment prints 76.11%, and Example 2 gives 78% in total ([0070]). S1 does not define its yield.
- **Largest gap** — 0.387 at the weak leach of the cement. Cement (2.5603) and returned acid liquor (0.277) enter, while solution (2.159) and residue (0.291) leave.
- **Second gap** — 0.285 at the ferric reduction. The printed 2.519 does not match its own volume and strength, 8.57 m³ × 0.328 g/L = 2.811. Using 2.811 closes that step and moves a gap of 0.111 to the cementation. The overall gap stays the same.

Attachment 1, with a second indium-bearing liquor, does not help. It lists 4.493 in, but 4.107 in the extraction feed plus 1.472 in losses, so 24% more indium leaves than enters. It omits the indium in the sulfide concentrate.

| Recovery to extraction feed | Overall recovery | Dry Waelz oxide per kg In |
| --- | ---: | ---: |
| **64.9%, product flow (reference)** | 62.3% | **3,905 kg** |
| 76.1%, printed yield | 73.1% | 3,327 kg |
| 80.0%, listed losses only | 76.8% | 3,165 kg |

A secondary estimate puts recovery at about 50% from concentrate to impure indium and about 80% in refining (S9, p. 22). The boundaries differ, so it is no check on this table.

### What comes with the indium

*Calculated* for 3,905 kg of dry oxide with the ranges of S4, Table 6.36:

| Element | kg per kg In |
| --- | ---: |
| Zinc | 1,757–2,030, midpoint 1,894 |
| Lead | 586–820, midpoint 703 |
| Cadmium | 23–47 |
| Arsenic | 6–10 |

**Size of the host.** At 15 t/a of indium this is about 59 kt/a of oxide with 28 kt/a of zinc. At ZGH Bolesław about 90% of the zinc already dissolves in the neutral leach, and the kiln recovers 85–87% of the zinc fed to it (S4, pp. 676–677). On those figures the host would treat about 330 kt/a of zinc (*calculated*, 28 / (0.10 × 0.86)).

That is twice the size of Auby, which made 155 kt of zinc and an estimated 40 t of indium in 2018 (S7, Table 1). Auby therefore had more indium per tonne of zinc than this feed. **The 0.04% assay is a lean case**, and a scale of 40 t/a would need a richer feed or several hosts.

## Reagents, residues and utilities

Solids are scaled from S1, Attachment 2, per kg In in ingot.

| Item | Amount | Status |
| --- | ---: | --- |
| Sulfide concentrate, dry | 293 kg | Scaled. Most returns as 338 kg of lead–zinc sulfide solids |
| Lime | 53 kg | Scaled, step 9 only. Lime type not stated |
| Zinc scrap and powder | 99 kg or 22 kg | **OPEN.** The attachment prints 186 kg/h wet and 41 kg/h dry at 0% water. Stoichiometry for indium alone needs 1.16 kg (*calculated*): the cement carries 2.5603 × 0.5321 = 1.362 kg In per kg In in ingot, at 0.854 kg Zn per kg In cemented (3 Zn + 2 In³⁺ → 3 Zn²⁺ + 2 In) |
| Hydrochloric acid, as HCl | 2.3 or 5.4 kg | *Calculated* for the two strip cases, see the check below |
| Aluminium | 0.24–1.32 kg | *Calculated*. Lower value: Al + In³⁺ → In + Al³⁺. Upper value: all free acid in the strip liquor is also consumed, at the stated phase ratios. With the 97 g/L liquor the upper value is 0.57 kg |
| Sulfuric acid | **OPEN** | Leach strengths are given, make-up is not. Spent zinc electrolyte may supply it |
| Extractant and kerosene losses, NaOH, NH₄Cl, water | **OPEN** | Not in S1 |
| Lead solids, dry | 1,061 kg | Scaled: 553 + 51 + 458 kg from steps 1, 2 and 4 |
| Gypsum, dry | 106 kg | Scaled |
| Copper–arsenic solid, dry | 11 kg | Scaled |
| Heat for step 6 | about 146 kWh | *Calculated* for 4.56 m³ heated by 27.5 K, the difference of the midpoints of steps 5 and 6. **ASSUMED** water properties and no heat recovery |
| All other heat, all electricity | **OPEN** | No open plant data found |

**Solvent extraction check (*calculated*).** Example 1 pairs a 1.85 g/L feed with a 93 g/L strip liquor ([0061], [0062]), a concentration factor of 50. The stated phase ratios give only 7.5 × 3 = 22.5, or 42 g/L. The strip acid may be recirculated, but S1 does not say so. The reagent table covers both cases. The organic would carry 13.9 g/L In. In S8, 20% D2EHPA held at most 11.9 g/L (col. 4, Example 2), so loading at 25% needs an isotherm test.

**Strip acid and aluminium (*calculated*).** Per kg In in ingot, 1.0206 kg of indium reaches the strip liquor. Aluminium first replaces the indium (0.24 kg in both cases), then can dissolve in the free acid as Al + 3 H⁺ → Al³⁺ + 1.5 H₂. The upper bound assumes that all HCl ends as AlCl₃, one mole of aluminium per three of HCl:

| Strip case | 6 M HCl | HCl | Aluminium, upper bound |
| --- | ---: | ---: | ---: |
| 97 g/L In, as in Example 2 ([0068]) | 10.5 L | 2.30 kg | 0.57 kg |
| 42 g/L In, at the stated phase ratios | 24.5 L | 5.36 kg | **1.32 kg** |

**Electrorefining option.** S1 gives 0.02–0.03 A/m² ([0054]). Indium needs 700 Ah/kg, so the reference 1.88 kg/h would need over 40,000 m² of cathode (*calculated*). The unit is probably wrong. Another patent gives 15–25 A/m² at 0.12–0.18 V (S11), which means 53–88 m² and 0.08–0.13 kWh/kg at 100% current efficiency. Rectifier losses, pumping and real efficiency are **OPEN**.

## Hazards

**Not assessed.** What the balance shows for the next review:

- **Arsine.** Arsenic, metallic zinc and acid meet in step 7, and aluminium meets strong acid in step 11. Hydrogen forms in both. If zinc metal alone neutralised 12.5 g/L of acid in step 7, about 1.2 kg of hydrogen would form per kg In (*calculated*, **ASSUMED** upper case). S1 does not mention arsine. Arsenic in both liquors, gas detection and scrubbing are **OPEN**.
- **Toxic solids.** Lead, cadmium and arsenic are present in kilograms to hundreds of kilograms per kg In. Their split over the outlets, and the outlet for the copper–arsenic solid, are **OPEN**.
- **Other.** Hydrogen and kerosene as fuels, hot caustic melt, H₂S if used for liquor purification (S1, [0037]), and indium dust and fume exposure.

## Host zinc plant and allocation

Apply [system model §2](../system-model.md#2-multi-functionality).

1. **Subdivide.** Steps 4–12 exist for indium and carry their own burden. Steps 1–3 are shared, because they also dissolve the zinc and separate the lead. S5 (§2.1, pp. 4–6) draws a similar line: upstream burden goes to zinc until the indium-rich residue is deliberately processed.
2. **Shared part.** Steps 1–3 yield zinc sulfate solution, lead solids and the indium pre-concentrate. No clear physical relationship was found, so §2 step 3 applies.
3. **The rule as written gives mass allocation.** Indium is far below 1% of the output mass, so it does not enter the price test. Zinc and lead remain, with a price ratio of 1.4, below the threshold of 5.

*Calculated* on **contained metal leaving step 3**, the split between the shared and the indium-only steps. The basis is 1 kg of indium in ingot:

- **Oxide.** Steps 1–3 take 3,818 kg of the 3,905 kg. The other 87 kg neutralises step 5, so its burden goes to indium in full.
- **Indium.** The pre-concentrate holds 1.429 kg (2.6859 kg/h in S1, Attachment 2, scaled by 0.5321). The 1 kg in the ingot is not used here, because the later losses occur after the split.
- **Zinc and lead.** 1,852 kg and 687 kg at the midpoint assays. S1 does not split them over the outlets, so all of both is **ASSUMED** to be co-product, including the lead that leaves only at step 4.

The 2025 prices are 370 USD/kg In, 149 ¢/lb Zn and 106 ¢/lb Pb (S3, pp. 98, 212 and 114):

| Method | Indium share of shared burden |
| --- | ---: |
| Mass, the rule as written | 0.056% |
| Economic, sensitivity | 6.4% |

Counting all 1.527 kg of indium in the shared oxide, as is done for zinc and lead, gives 0.060% and 6.8%. The factor between the methods stays at about 114.

Refined metal prices overstate the value of metal in solution or in residue, for all three metals. Prices at the split are **OPEN**. Keep mass allocation unless a maintainer records a `deviation`.

**Returned and leaving streams**

- **Zinc sulfate and zinc–ferrous solutions** return to the zinc plant. Zinc and iron in them are a transfer, not waste and not a credit. Indium in them may come back through the leach residue and the kiln. The balance gives no credit for it.
- **Lead solids** go to a lead smelter if one accepts them. The solids from steps 1 and 2 are a co-product of the shared part. The solid from step 4 is over 50% lead (S1, [0025]). It leaves after the split, but its lead is counted as co-product in the shares above. Without a buyer they need treatment, with the burden kept here.
- **Lead–zinc sulfide solids** go back to the roaster, **ASSUMED**.
- **Copper–arsenic solid, gypsum and effluent** stay with this process as wastes until an outlet is documented ([§3](../system-model.md#3-wastes-recyclables-and-energy-recovery)).
- **Waelz oxide** is an intermediate of the zinc plant, not a waste. It does not enter free of burden.

**No zinc smelter exists in this library.** The only zinc supply is the open activity `zinc` in `lci/open/chemicals-feeds-w7.yaml`, a single climate figure for refined metal. It cannot represent Waelz oxide or zinc in solution. The host belongs to [#1169](https://github.com/ChemE-as-Code/process-library/issues/1169).

## Recycling: a separate scope

Secondary indium comes almost entirely from manufacturing scrap, mainly spent indium tin oxide sputtering targets (S12, pp. 21–22). It has its own feed, impurities, boundary and yields, and mostly returns to target makers.

It would need its own brief. **No recycling yield is used in this primary case.** End-of-life displays are a further scope.

## Library interfaces checked

Checked on 2026-12-28. `coverage.yaml`, `processes/` and the chemicals registry have no indium entry.

| Item | Relation |
| --- | --- |
| `lci/open/metals-alloys.yaml`, `indium` | One published climate figure, cradle to gate. A process entry could replace it. Not used as a check here, because its allocation differs |
| `sulfuric-acid-1` | Leach acid, if spent electrolyte is not used |
| `hydrated-lime-1`, `lime-1` | Neutralisation. The lime type is OPEN |
| `hydrogen-chloride-1`, `chlor-alkali-1`, `aluminium-1` | HCl, NaOH and aluminium for steps 10–12 |
| `copper-sx-ew-1` | Modelling pattern for mixer-settlers and organic losses only. Different extractant |
| [Waelz oxide](1714-waelz-oxide.md) | Kiln model pattern. Different residue |
| [Cobalt refining](776-cobalt-refining.md) | Also proposes D2EHPA. Share the extractant data |
| [Gallium](789-gallium.md), [thallium](1690-thallium-recovery.md) | Sister by-products. Gallium from zinc residue needs its own case |
| [Thin-film photovoltaics](1660-thin-film-pv-modules.md) | Uses indium in its CIGS variant only |
| [#1043](https://github.com/ChemE-as-Code/process-library/issues/1043), [#790](https://github.com/ChemE-as-Code/process-library/issues/790), [#1063](https://github.com/ChemE-as-Code/process-library/issues/1063) | Indium products and compounds, germanium, lead host |

Registry slugs present: `sulfuric-acid`, `hydrogen-chloride`, `sodium-hydroxide`, `ammonium-chloride`, `aluminium`, `kerosene`, `zinc-sulfate-solution`. Missing: `indium`, zinc metal, D2EHPA and the residues.

## Open points

1. A measured plant balance for indium, first around the cement leach where the source loses most.
2. One matched assay of the oxide, preferably from a plant with more indium, giving In, Zn, Pb, Fe, Cd, As, Sn, Tl, Ge, Cl and F.
3. Confirmation that a plant runs, or ran, the S1 flowsheet, and with what output.
4. Outlets of As, Cd, Sn and Tl, and the arsine risk.
5. Extraction isotherm, strip recycle, iron build-up and organic losses.
6. Zinc, acid and caustic use, electricity and heat.
7. Prices at the split and an allocation decision, taken together with #1169.
8. Patent status. Freedom to operate was not checked.

**Next deliverable:** a block flow diagram with a stream list for steps 1–12, carrying In, Zn, Pb, Fe and As, in which each unlocated amount is shown at its own step. Seek an environmental permit file or operating data for a named plant first. Do not open a process folder until the indium gap is explained or bounded by a second source.

## Source register

All sources were accessed on 2026-12-28. Only facts restated in our own words are used.

| ID | Source | Read | Reuse |
| --- | --- | --- | --- |
| S1 | [US 2010/0167077 A1](https://patentimages.storage.googleapis.com/pdfs/US20100167077.pdf), Votorantim Metais Zinco, 2010 | Full text. Attachments 1 and 2 (pp. 4–5) read on the page scan | US patent text, typically free of copyright (USPTO terms) |
| S2 | [US 7,811,357 B2](https://patentimages.storage.googleapis.com/pdfs/US7811357.pdf), Outotec, 2010 | Background and Example 1 | As S1 |
| S3 | [USGS, Mineral Commodity Summaries 2026](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026_ver.1.2.pdf#page=102) | Indium pp. 98–99, price lines of lead p. 114 and zinc p. 212. For 2025 the indium chapter gives 370 USD/kg in its table, and 350 and 390 in its text | US public domain |
| S4 | [European Commission JRC, Non-Ferrous Metals BREF, 2017](https://publications.jrc.ec.europa.eu/repository/handle/JRC107041) | §6.1.4.3 and §6.3.1.2.8.1, in the [archived PDF](https://web.archive.org/web/20210525024410/https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf) | EU document, reuse with acknowledgement. Table 6.36 credits the International Zinc Association |
| S5 | [Fthenakis, Kim and Wang, BNL-77919-2007](https://www.osti.gov/servlets/purl/909957), Brookhaven National Laboratory | §2.1, §3.4.2 and Table 4. The generic scheme in §3.4 comes from Ullmann's and is **not used** | US Department of Energy report. Facts only |
| S6 | [USGS Minerals Yearbook 2013, Indium](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/indium/myb1-2013-indiu.pdf) | World review | US public domain |
| S7 | [USGS Minerals Yearbook 2017–2018, France](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/atoms/files/myb3-2017-18-fr.pdf) | Indium section and Table 1 | US public domain |
| S8 | [US 4,372,922](https://patentimages.storage.googleapis.com/pdfs/US4372922.pdf), Fossi and Sambarino, 1983 | Cols. 1–4, column 4 on the page scan | As S1 |
| S9 | [Lokanc, Eggert and Redlinger, NREL/SR-6A20-62409, 2015](https://docs.nlr.gov/docs/fy16osti/62409.pdf) | §3.5. Its Figure 9 follows S5 and Ullmann's and is **not used** | US Department of Energy report. Facts only |
| S10 | [Nyrstar, Auby site page](https://www.nyrstar.com/operations/metals-processing/nyrstar-auby) | Read | No open licence. Qualitative plant evidence only |
| S11 | [CN 101892495 A](https://patents.google.com/patent/CN101892495A/en), Huludao Zinc Industry, 2010 | Abstract and description, machine translation | No open licence established. Electrorefining option only, no reference value depends on it |
| S12 | [SCRREEN2 indium factsheet](https://scrreen.eu/wp-content/uploads/2023/12/SCRREEN2_factsheets_INDIUM-update-.pdf), EU Horizon 2020, 2023 | pp. 18–22 | Reuse terms not found. Qualitative use only |
| – | [Ullmann's, Indium and Indium Compounds](https://doi.org/10.1002/14356007.a14_157) | **Not read.** Known only through the scope note in #793 | Discovery pointer, no data used |

Molar masses (g/mol) in the calculations: In 114.82, Al 26.98, Zn 65.38, HCl 36.46, H₂SO₄ 98.08. The lead and zinc prices convert at 2.2046 lb/kg.
