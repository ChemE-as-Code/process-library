# Friction matches: from aspen logs to packed boxes

[Issue #1650](https://github.com/ChemE-as-Code/process-library/issues/1650) ·
Trackers [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3.
Unreviewed discovery brief, maturity not assessed. The candidate ID `matches-1` is **not** a committed process ID.

**Recommendation: model an integrated safety-match plant that peels aspen logs, uses printed board boxes and burns
its own wood residues.** The splint dryer is the unit to model first.

Per **1 million matches**, which is 25,000 boxes or about 176 kg packed:

- The plant needs about **0.68 m³ of aspen logs**. Only about a quarter of that volume ends up as match sticks.
- The splint dryer removes about **112 kg of water**. That takes at least 0.29 GJ, and probably 0.5–0.8 GJ in a real dryer.
  Raising the steam for that takes 0.5–0.9 GJ in the boiler.
- The wood residues could raise about **2.2 GJ of steam**, against an estimated need of 1.1–1.4 GJ. The surplus is not
  proven: one real plant sometimes runs short of wood fuel [1].

**This brief gives no formulation for the match head or the striking surface.** Both are treated as purchased or
blended inputs, by total mass and function only. Ingredients, ratios and mixing conditions are left out on purpose.

**ASSUMED** marks our own choices, *Calculated* marks arithmetic on this page, and **OPEN** marks what we could not
source. Numbers in brackets point to the [sources](#sources). "p." is the page of the PDF file.

## Product, basis and boundary

| Item | Basis | Status |
|---|---|---|
| Reference product | Safety matches 41.5 × 2.0 × 2.0 mm, 40 per box, board box 50.5 × 37.5 × 12.5 mm [2] | Sourced |
| Packed mass | 7.0–7.1 kg net per 1,000 boxes; 7.05 kg used. The shipping carton adds 0.3 kg [2] | Sourced |
| Functional unit | **1 million packed matches** = 25,000 boxes = 176 kg net | *Calculated* |
| Conversion | 1 t of packed matches = 5.67 million matches = 141,800 boxes | *Calculated* |
| Capacity | One match line: 175 million boxes/a in two shifts [3, p. 7], so 7.0 billion matches or 1,230 t/a | *Calculated* |
| Geography | Northern Europe, aspen | **ASSUMED** |

At 2.5 million matches per hour, the rate quoted for a modern machine [4], this capacity takes 2,800 h/a.

| Block | In or out | Notes |
|---|---|---|
| Splint plant | In | Logs to dry, sorted splints |
| Box plant | In | Printed board to inner and outer boxes |
| Composition mixing | In, as a black box | Purchased chemicals, glue and water in; two coatings out |
| Assembly line | In | Wax, head, drying, box filling, striking surface, packing |
| Wood-residue boiler | In | Steam for the dryers, wax and paste |
| Forestry; board, wax, glue and chemical manufacture; use and disposal | Out | Upstream or downstream inventories |
| Board printing, water treatment, fuel pellets | Out | Named only; data **OPEN** |

### Variants

- **Bought-in splints.** The boundary starts at dry splints. The logs, the splint dryer and the wood fuel all drop out, so
  the remaining steam needs another fuel. This trade is real: UNIDO saw imported splints at Asmara [5, p. 57], and the
  Cherepovets plant sells splints [1, 2].
- **Strike-anywhere matches.** These light on any solid surface, while safety matches need a prepared one [6]. The wood, wax
  and drying steps are treated as the same. The head is a different purchased input, and US transport rules set stricter packing [6]. Mass data are **OPEN**.
- **Veneer boxes.** Older plants peel box veneer as well. This raises log use and adds a box dryer, so it is not selected.

### Library links

No existing library process or discovery brief covers matches. Upstream links are
[red phosphorus](1664-red-phosphorus.md), #1167 (phosphorus chemicals), #1017 (gelatin and animal glue),
#1267 (waxes) and #1136 (paper and board).
[`utility-steam-ng-boiler`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/utility-steam-ng-boiler)
could supply back-up steam. It does not describe a wood boiler.

## Routes

| Choice | Evidence | Decision |
|---|---|---|
| **Integrated plant, logs to boxes** | Cherepovets: about 6,000 m³ of aspen a month, 80,000–100,000 cases of 1,000 boxes, own wood boilers [1] | **Reference** |
| Bought-in splints | Seen at Asmara, Ethiopia [5, p. 57] | Variant |
| Hand dipping and filling | Most of India's output in the 1980s; splints dried in the open [7, §4.4] | Not selected |
| **Belt dryer, 15 cm bed** | Three zones at 80–90, 90–100 and 80–90 °C, 20–45 min [8, p. 1] | **Reference** |
| Filtration dryer, air drawn through the bed | Laboratory only: 68–142 min at 40–80 °C with beds of 15–35 cm [8, p. 4] | Later option |
| **Printed board boxes** | Sweden uses only recycled board [4]; Cherepovets replaced veneer with board [1] | **Reference** |

## Process steps

1. **Prepare logs.** Warm them in hot water, remove the bark and cut them into 660 mm blocks [1].
2. **Peel and chop.** Peel the blocks to veneer about 2 mm thick, then chop it into splints. The remaining core can be peeled down to 40 mm
   on a second lathe [1]. An older small plant stopped at 80 mm [9, p. 45].
3. **Impregnate.** A short dip in a dilute phosphate solution stops the stick from glowing after the flame is out.
4. **Dry** on the belt dryer to below 6 % moisture [8, p. 1].
5. **Polish and sort.** Tumble the splints in drums, then remove short, thick and broken ones.
6. **Make boxes.** Cut, crease and glue the printed board into sleeves and trays.
7. **Assemble.** A conveyor holds the splints, warms them, dips them in wax, applies the head and dries it for about 40 min [1].
   The machine then fills the boxes, coats the striking surface and packs.

## Balance per million matches

### Logs

Independent sources, all converted to 1 million matches (*Calculated*):

| Source | Original figure | m³ per million |
|---|---|---:|
| **Soviet planning norm** [10, worked example] | 0.034 m³ per 1,000 boxes of 50 [case size: 11] | **0.68** |
| Swedish Match, one log [12] | 400,000 splints from a log 32 cm across the top and 3.10 m long | 0.62 |
| Swedish Match, one delivery [12] | 7 m³ is about 25–30 logs | 0.58–0.70 |
| India, splints only [7, §4.4.1] | 0.11 m³ per 360,000 splints | 0.31, or 0.50 corrected |
| Cherepovets, whole plant [1] | 6,000 m³ for 80,000–100,000 cases a month, at 40 per box | 1.5–1.9 |

- **0.68 m³ is the reference.** Swedish data agree with it.
- **The Swedish log figure is a cylinder of the top diameter.** Real logs taper, so the true volume is higher.
- **The Indian figure appears to use an inverted unit conversion.** A log measured in hoppus units reads 4/π = 1.27 times
  *less* than its true volume, so the figure must be multiplied by 1.27. The source divides. The corrected value is 0.14 × 1.273 / 0.36 = 0.50.
- **The Cherepovets figure also covers splints sold for export.** The amount is not given, so it is not a
  yield for matches.

### Where the wood goes

Aspen stem wood has 393 kg of dry matter per m³ of green wood [13]. Good splints take 41.5 × 2 × 2 mm = 0.166 m³ per
million. The norm gives the losses at peeling and cutting [10, Table 7 and worked example]. We add 10 % loss of dry splints in sorting and
charging (**ASSUMED**). UNIDO saw 10 % at the charging station of one badly kept machine [5, p. 59].

| Dry wood | Share of log | m³ | kg |
|---|---:|---:|---:|
| Good splints | 24.4 % | 0.166 | 65.2 |
| Dry splint rejects | 2.7 % | 0.018 | 7.2 |
| Peeler cores | 13.5 % | 0.092 | 36.1 |
| Veneer offcuts | 41.0 % | 0.279 | 109.6 |
| Sawdust | 2.0 % | 0.014 | 5.3 |
| **Not explained** | **16.4 %** | **0.111** | **43.8** |
| **Logs, without bark** | **100 %** | **0.680** | **267.2** |

**The balance does not close.** The norm leaves 43.5 % of the log as product, but the good and rejected splints fill only 27.1 %.
Thicker splints, polishing dust, shrinkage and higher sorting losses could explain the gap. We do not count
it as fuel. Cherepovets reports about 40 % of its wood as residue [1], less than the 56.5 % in the norm.

**Bark** comes on top. We use 10 % of the dry wood, or 26.7 kg (**ASSUMED**). Young hybrid aspen has 15 %, and
the share falls as trees get larger [14].

### Packed product

| Component | kg | Basis |
|---|---:|---|
| Splints at 6 % moisture | 69.2 | *Calculated*, moisture on dry wood |
| Board in boxes | 75.0 | *Calculated*: 0.0100 m² per box from the box size with **ASSUMED** flaps, at 300 g/m². Swedish Match tested both 300 and 350 g/m² board for Ethiopia [5, p. 30] |
| Wax | 15 | 15 mg per cm of coated stick [15, col. 3, ll. 46–50], over 1 cm (**ASSUMED**; the patent gives 1–2 cm [15, col. 3, ll. 61–63] and UNIDO saw about 10 mm [5, p. 57]) |
| Match head, dry, total | 12 | **ASSUMED**; checked below |
| Striking surface, dry, total | 1.3 | *Calculated*: 40 g/m² [5, p. 54] on two box sides |
| Glue, impregnation salt, wrapping | 3.8 | Difference, not a measured value |
| **Total** | **176.3** | Net mass from [2] |

- **Per 1,000 matches:** 15 g wax and 12 g head.
- **Per 1,000 boxes:** 3.0 kg board in the product, or 3.2 kg bought with 5 % waste (**ASSUMED**). UNIDO gives about 1 % for punching strips alone [5, p. 29].
  Glue is **OPEN**. On these assumptions it is below 0.15 kg, the whole difference in the table.
- **Head mass has two rough limits.** A safety data sheet says about 10 mg of each match dissolves in water [16].
  The packed mass leaves at most 16 mg. This limit moves with the board: at 350 g/m² it falls to about 3 mg, which conflicts with
  the data sheet, and at 250 g/m² it rises to 28 mg.
- **Wax could be 5–40 mg per cm** [15, col. 4, ll. 45–49]. The patent coats the stick with a mixture of wax and filler, not plain
  wax, so a plant value is needed.

## Drying

### Splint dryer

| Quantity | Value | Origin |
|---|---:|---|
| Dry wood fed | 72.5 kg | 65.2 / 0.90 |
| Moisture in | 1.6 kg/kg dry wood | Measured on aspen splints from a factory line, before impregnation [8, p. 3] |
| Moisture out | 0.06 kg/kg dry wood | "Less than 6 %" [8, p. 1]; dry basis **ASSUMED** |
| **Water evaporated** | **111.6 kg** | 72.5 × 1.54 |
| Latent heat at 60 °C, saturated | 2,358 kJ/kg | 2,608.8 − 251.2 [17]; temperature **ASSUMED** |
| Heat to evaporate | 263 MJ | |
| Heat to warm wet wood from 20 to 60 °C | 24 MJ | 4.18 kJ/(kg·K) for water, 1.5 for wood (**ASSUMED**) |
| **Minimum duty** | **287 MJ** | No air or wall losses |

**Two sources put the real duty higher:**

- UNIDO estimated 9.5 kg of steam per 1,000 boxes of 50 for the splint dryer [9, p. 20]. Scaled to our splint, this is
  **219 kg of steam, or 458 MJ** of latent heat at 5 bar gauge (2,088 kJ/kg [17]). The scaling is shown below.
- Lviv Polytechnic states that drying takes 2.5–3 times the heat of evaporation [8, pp. 1–2]. This general
  figure gives **658–789 MJ** delivered to the dryer, which is 315–378 kg of the same steam.

**How the UNIDO figure is scaled** (*Calculated*):

| Step | Calculation | Result |
|---|---|---:|
| Steam per million UNIDO splints | 9.5 kg / (1,000 × 50) × 1,000,000 | 190 kg |
| UNIDO splint, 42.0 × 1.85 × 1.85 mm [9, p. 39] | Volume per million | 0.1437 m³ |
| Our splint, 41.5 × 2.0 × 2.0 mm [2] | Volume per million | 0.1660 m³ |
| Volume ratio | 0.1660 / 0.1437 | 1.155 |
| **Steam per million of our splints** | 190 × 1.155 | **219 kg** |

Dryer steam follows the water removed, so we scale it with wood volume. This assumes that both plants have the same wood density,
moisture in and out, reject rate and dryer efficiency (all **ASSUMED**). UNIDO does not give the moisture or the reject rate behind
its figure. With our values it means 1.97 kg of steam per kg of water. Without the volume correction, the dryer would need 190 kg.

**Inlet moisture matters most, and the sources do not agree.** The Lviv paper gives about 50 % after chopping and 70 % after
impregnation without stating a basis [8, p. 1].

| Inlet moisture | kg/kg dry | Water, kg | Minimum duty, MJ |
|---|---:|---:|---:|
| 70 % read as dry basis | 0.70 | 46 | 122 |
| Fresh hybrid aspen, 55 % wet basis [14] | 1.22 | 84 | 218 |
| **Reference** | **1.60** | **112** | **287** |
| 70 % read as wet basis | 2.33 | 165 | 421 |

The last case is unlikely. Wood of this density can hold only about 1.9 kg of water per kg (*Calculated*
with a cell-wall density of 1,530 kg/m³, **ASSUMED**); the rest would have to be surface water.

The same paper reports a density of 480 kg/m³ at 1.6 kg/kg [8, p. 3]. That would mean only 185 kg/m³ of dry
wood, less than half the value in [13]. We do not use it.

### Head dryer

- **Water in and out: OPEN.** We found no open value, and we do not derive one from a composition.
- **Upper limit on water: 32 kg per million matches.** UNIDO estimated 1.8 kg of steam per 1,000 boxes for drying the heads and the
  striking surfaces together [9, p. 20]. That is 36 kg of steam or 75 MJ per million, enough to evaporate 32 kg at
  2,358 kJ/kg with no losses.
- The real amount must be lower, because most of the heat leaves with the air.

## Residues as boiler fuel

### Heat available

Heating values are 18.26 MJ/kg for dry wood and 19.24 MJ/kg for dry bark, net [14]. We convert them to gross values with 6 % hydrogen
(**ASSUMED**), giving 19.58 and 20.56 MJ/kg. The boiler efficiency starts from the US EPA table for a stoker boiler: 77.2 % on dry fuel and 71.3 % at 30 % moisture,
gross basis [18, Table 5-2]. We extend it to wetter fuel in proportion to the water per kg of dry fuel.

| Fuel | Dry, kg | Moisture, wet basis | Efficiency | Heat to steam, MJ |
|---|---:|---:|---:|---:|
| Cores, veneer offcuts, sawdust | 151.0 | 55 % [14] | 60 % | 1,783 |
| Bark | 26.7 | 49 % [14] | 64 % | 351 |
| Dry splint rejects | 7.2 | 6 % | 76 % | 108 |
| **Total** | **184.9** | | | **2,243** |

Raising 1 kg of steam takes 2,420 kJ (5 bar gauge, feedwater at 80 °C **ASSUMED**), so this is about 927 kg of steam.

### Heat needed

All loads are on one basis: **heat the boiler must put into the steam**. One kg of steam takes 2,420 kJ to raise but
gives up only its latent heat, 2,088 kJ, where it is used. A load known as delivered heat is therefore divided by 2,088 kJ/kg to get
its steam, then multiplied by 2,420 kJ/kg. We take no credit for heat left in the condensate above 80 °C.
Totals are summed before rounding.

| User | Delivered heat, MJ | Steam, kg | Boiler heat, MJ | Origin |
|---|---:|---:|---:|---|
| Splint dryer, low case | 458 | 219 | 531 | UNIDO, scaled above |
| Head and striking-surface drying | 75 | 36 | 87 | 1.8 kg per 1,000 boxes [9, p. 20] |
| Wax heating | 42 | 20 | 48 | 1.0 kg per 1,000 boxes [9, p. 20] |
| Paste, impregnation and other | 251 | 120 | 290 | 6.0 kg per 1,000 boxes [9, p. 20] |
| Warming logs by 50 K (**ASSUMED**), no losses | 88 | 42 | 102 | *Calculated* |
| **Total, low case** | **914** | **438** | **1,059** | |
| Splint dryer, high case | 789 | 378 | 915 | 3 times the heat of evaporation [8, pp. 1–2] |
| **Total, high case** | **1,245** | **596** | **1,443** | Same other loads |

UNIDO's figures are design estimates for a small plant with veneer boxes of 50. The splint dryer is scaled by wood volume. The other loads are
scaled per match only, at 50 matches per box (**ASSUMED**). We left out its box dryer (7.5 kg per 1,000 boxes). Drying of glued board boxes is **OPEN**.

### Result

- **Residual: 800–1,184 MJ of boiler heat to spare**, or 36–53 % of the 2,243 MJ available. The cores, veneer offcuts and sawdust
  alone (1,783 MJ) would cover both cases.
- **Treat the surplus as an upper limit.** The Cherepovets chief engineer says wood fuel sometimes falls short even at full load, and a
  gas boiler steps in [1]. That plant also makes briquettes and pellets from residues. Space heating, steam losses, part load and start-up are not in our table.
- **At 40 % residue**, as Cherepovets reports, the wet wood falls to 107 kg dry and its heat to 1,262 MJ. With no bark or rejects,
  this covers the low case with about 200 MJ to spare and misses the high one by about 180 MJ.
- **Clean and coated waste must be kept apart.** Only rejects from before the wax and head steps are counted as fuel. Waste matches
  need their own disposal route, which is **OPEN**.

At the reference capacity the plant would take about 4,760 m³ of logs a year and use 1.1–1.5 t/h of steam over 2,800 h/a (*Calculated*).

## Utilities, emissions and hazards

- **Electricity, water, cooling and compressed air: OPEN.** We found no open plant data.
- **Emissions: OPEN.** Expect boiler flue gas, wood dust, dryer vapours, wax fume and wash water from the coatings.
- **Hazards: not assessed.** Dry wood dust, hot wax and stored matches are all fire risks. This brief gives no safe operating conditions.

## Still needed

1. **Splint moisture** before and after the dryer, with the basis stated.
2. **Dryer heat use** measured on a running belt dryer.
3. **Wood balance** from one plant: logs, bark, cores, offcuts, rejects and splints sold.
4. **Weighed box:** empty box, stick, wax and total head mass, to replace the assumed 12 kg and the board estimate.
5. **Head dryer** air flow, temperature and water removed, as totals only.
6. **Glue** per 1,000 boxes and board waste.
7. **Electricity** for peeling, fans, pneumatic transport and the match line.
8. **Environmental permit** of a current plant, for boiler, dust and water data. We found none in open search.
9. **Property model:** water, air and wood as a solid with a moisture isotherm are enough for the dryers. The isotherm for aspen is **OPEN**.
10. **Library files:** process ID, chemical records, flowsheet, inventory and named review.

There is no main reaction to model: the process is mechanical work, coating and drying. Residue combustion is the only
reaction in the boundary.

**Next deliverable:** a block flow diagram with a wood, water and steam inventory for the integrated plant and the bought-in-splint variant.

## Sources

Read on 2026-12-28 unless noted. Facts are restated in our own words. No third-party text, table or drawing is reproduced.
Several UNIDO reports are poor scans; the pages used for the steam, waste and board figures were checked by eye or against the arithmetic in the report.

| # | Source and passage | Access and reuse |
|---|---|---|
| 1 | [Article on the FESKO match factory, Cherepovets](https://lesprominform.ru/jarticles.html?id=6521), *LesPromInform* 4 (174), 2023, in Russian | Open. Copyrighted, single facts only |
| 2 | FESKO, [product page](https://web.archive.org/web/20200707142959/http://fesko.net/eng/products.html), archived 7 July 2020 | Open archive copy. As 1 |
| 3 | Trade Development Authority of Pakistan, [Potential Markets of Safety Match](https://tdap.gov.pk/wp-content/uploads/2022/01/5.1-REPORT_ON_SAFETY_MATCH.pdf), 2015, p. 7 | Open government report, no licence stated. Facts only |
| 4 | Swedish Match Industries, [FAQ](https://web.archive.org/web/20260426151619/https://www.swedishmatchindustries.com/about-us/faq), archived 26 April 2026 | As 2 |
| 5 | UNIDO, [consultant report on match making in Ethiopia](https://downloads.unido.org/ot/47/94/4794160/10001-15000_13839.pdf), DP/ID/SER.A/518, 1984, pp. 29, 30, 54, 57, 59 | Open. UNIDO allows quotation with reference for education and research; facts only |
| 6 | US [49 CFR 173.186](https://www.law.cornell.edu/cfr/text/49/173.186), matches | US government regulation |
| 7 | J. C. Tandon, [The Safety Match Industry in India](https://www.fao.org/4/X5860E/x5860e05.htm), in FAO Community Forestry Case Study 4, §4.4 | Open. FAO copyright, facts only |
| 8 | Kuzminchuk et al., [Kinetics of drying of match splints](https://doi.org/10.23939/ctas2023.02.119), *Chem. Technol. Appl. Subst.* 6(2), 2023, pp. 1–4 of the PDF | Open access, no licence seen in the PDF. Facts only |
| 9 | UNIDO, [Production of matches in Western Samoa](https://downloads.unido.org/ot/47/89/4789432/10001-15000_10008.pdf), terminal report DP/ID/SER.A/246, 1980, pp. 20 (steam), 39 (splint size), 45 | As 5 |
| 10 | Soviet forest ministries, [method for estimating secondary wood resources](https://www.waste.ru/modules/documents/item.php?itemid=231), after 1984, Table 7 and worked example, in Russian | Open web copy, terms not stated. Facts only |
| 11 | Russian Ministry of Economy, [cost rules for the forest industry](https://www.consultant.ru/document/cons_doc_LAW_28866/83d0bdb22fdd354e4a74a22721f8f5bd73e09c2a/), 1994, §3.2.4, item 58, in Russian | As 10. A case is 1,000 boxes of 50 matches |
| 12 | Swedish Match Industries, [page for aspen sellers](https://web.archive.org/web/20250615062221/https://www.swedishmatchindustries.com/aspen), archived 15 June 2025, in Swedish | As 2 |
| 13 | Liepiņš et al., [stem wood and bark density of European aspen](https://www.silvafennica.fi/article/7798), *Silva Fennica* 51(5), 2017, article 7798 | CC BY-SA 4.0. Single facts only, nothing adapted |
| 14 | Hytönen, Beuker and Viherä-Aarnio, [hybrid aspen wood, bark and branches](https://www.silvafennica.fi/article/9938), *Silva Fennica* 52(2), 2018, article 9938 | As 13 |
| 15 | [US 4,205,958](https://patents.google.com/patent/US4205958A/en), Method for the manufacture of matches, 1980, col. 3, ll. 46–50 and 61–63; col. 4, ll. 45–49. Read in the [patent scan](https://patentimages.storage.googleapis.com/pdfs/US4205958.pdf), PDF p. 4 | Public US patent. Facts only |
| 16 | Swedish Match, [safety data sheet for safety matches](https://thuisexperimenteren.nl/science/OntbrandingstemperatuurLucifer/safety-matches.pdf), June 2009, solubility entry | Third-party copy. Single fact only |
| 17 | NIST, [Thermophysical Properties of Fluid Systems](https://webbook.nist.gov/chemistry/fluid/), water: saturation at 60 °C and at 0.589 MPa | Open. Values cited singly |
| 18 | US EPA, [Biomass Combined Heat and Power Catalog of Technologies](https://www.epa.gov/sites/default/files/2015-07/documents/biomass_combined_heat_and_power_catalog_of_technologies_v.1.1.pdf), 2007, Table 5-2 (PDF p. 47) | US government report |

The [Ullmann's chapter on matches](https://doi.org/10.1002/14356007.a16_163.pub2) named in the issue was not opened for this brief. No value here comes from it.
