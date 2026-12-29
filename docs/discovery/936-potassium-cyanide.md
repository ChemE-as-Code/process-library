# Solid potassium cyanide by neutralisation of hydrogen cyanide with caustic potash

[Issue #936](https://github.com/ChemE-as-Code/process-library/issues/936) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: take solid potassium cyanide (KCN, CAS 151-50-8) as the reference product of the
inorganic cyano compounds class, made by neutralising refined hydrogen cyanide with potassium
hydroxide solution and working the liquor up to a dry solid.** It is the one member of the class
that the library neither covers nor has a brief for, that has a traded form of its own, and whose
two feeds are already library entries (`hydrogen-cyanide-1`, `potassium-hydroxide-1`).

**The route is sourced, and so is the plant scale of the industry; what is missing is a potassium
cyanide line of a stated size.** The EU's BAT reference document for speciality inorganic
chemicals devotes a chapter to sodium and potassium cyanide and states that they are made by the
water-solution (neutralisation) process from hydrogen cyanide and sodium or potassium hydroxide,
that the melting process is not used industrially in Europe, and that the same facilities make
both salts; it lists the European sites, gives the raw material need per tonne of each salt, and
gives steam, power, air and water emissions (26, §6.5, pp. 257–271; CC BY 4.0). A US EPA emission
study says the same for the US: commercial potassium cyanide is made by the neutralisation or wet
process from aqueous potassium hydroxide and hydrogen cyanide, at 99 % purity, and the process
differs from the sodium one only in the hydroxide (19, §3.1.3 p. 3-3 and §4.3 pp. 4-17/4-18).
Two plants are named: Wesseling in Germany, the only European site making **solid** potassium
cyanide in (26, Table 6.33 p. 260, data of about 2004), and Lučební závody Draslovka in Kolín,
whose Czech integrated permit names *kyanid draselný* among the salts made in building SO 02 and
lists the seven operations this brief draws, with a design capacity of 29,000 t/a of alkali
cyanides expressed as 98 % cyanide (27, the 10th change of 2018 and the 11th change of 2021).
Four US patents carry the potassium salt explicitly and give the conditions this brief quotes:
Du Pont's US 2,993,754 (evaporative crystallisation, col. 5 lines 27–31 for the potassium feed),
Degussa's US 3,619,132 (potassium hydroxide in claim 2), CyPlus's US 8,641,997 (a potassium
cyanide crystallisate and briquet analysis, Example 2) and Du Pont's US 3,615,176 (drying and
compaction, col. 5 lines 57–61). **What no source gives is the output of a potassium cyanide line
on its own**: every capacity found is for a plant that makes both salts, EPA says the capacity of
the two US plants it names is not available, and the patents give ratios rather than tonnages —
see [what is still missing](#what-is-still-missing). EPA's Chemical Data Reporting names one
current US manufacturing site (1) but never reports a route.

This is an unreviewed discovery brief, not a design. No process ID is selected or reserved.
Calculation maturity and review are both **not assessed**. The hazard section is **not assessed**
as a whole.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or
estimate without a source, **OPEN** a gap, and *calculated* a value derived on this page. t is a
metric tonne; lb is the US pound, converted with the exact 1 lb = 0.45359237 kg.

## Which product, and why it is a gap

The class article named by the issue covers hydrogen cyanide, the alkali cyanides, calcium and
barium cyanide, the heavy-metal and complex cyanides, the cyanogen halides and cyanogen. Checked
against `processes/`, `docs/discovery/`, `coverage.yaml` and `chemicals/chemicals.yaml` of this
repository on 29 December 2026 (10):

| Member of the class | Status in the library | Verdict |
| --- | --- | --- |
| Hydrogen cyanide | `processes/hydrogen-cyanide-1` (Andrussow, 3.45 t/h of 99.5 wt% HCN) and coverage entry `hydrogen-cyanide` | Covered |
| Sodium cyanide, solid | `processes/sodium-cyanide-1` (6.25 t/h, 98 wt% NaCN) and coverage entry `sodium-cyanide` | Covered |
| Hexacyanoferrates | brief `docs/discovery/1446-hexacyanoferrates.md` | Brief exists |
| Alkali cyanates | `processes/alkali-cyanates-1` (design brief), coverage entry `alkali-cyanates` | Covered as a brief |
| Cyanide in effluent | `processes/cyanide-detoxification-1` (design brief) | Covered as a brief |
| Cyanide as a reagent | `malononitrile-1`, `cyanocobalamin-1`, `dl-methionine-1`, `methyl-methacrylate-1`, `isophorone-diamine-1`, `adiponitrile-1` | Consumers, not producers |
| **Potassium cyanide** | **no process, no `coverage.yaml` entry, no chemical in `chemicals/chemicals.yaml`, no brief; named only in passing in three other briefs** | **Gap, selected** |
| Calcium cyanide, cyanogen chloride, cyanogen, heavy-metal cyanides | no process, no brief | Gaps, not selected here |

**Why potassium cyanide rather than cyanogen chloride or calcium cyanide.** Potassium cyanide is
sold as such: EPA's CDR lists it under the industrial function **plating agent**, reported by all
four US sites that manufacture or import it, in the sectors primary metal manufacturing,
fabricated metal product manufacturing, asphalt paving/roofing/coating materials manufacturing and
all other chemical product and preparation manufacturing (1). US transport law carries it as a
traded article in two forms, UN 1680 *Potassium cyanide, solid* and UN 3413 *Potassium cyanide
solution*, both hazard class 6.1, packing group I (6). Cyanogen chloride and cyanogen are
intermediates consumed on the site that makes them, and calcium cyanide is made in one region
only; both would need a consumer in the library first.

### The traded quantity is small, and mostly imported

All figures from the 2024 CDR cycle, in pounds as EPA publishes them, with the metric conversion
*calculated* here (1):

| US national aggregated production volume | 2020 | 2021 | 2022 | 2023 |
| --- | ---: | ---: | ---: | ---: |
| Potassium cyanide, lb | 1,559,844 | 1,698,573 | 1,273,158 | 1,263,579 |
| Potassium cyanide, t *(calculated)* | 707.5 | 770.5 | 577.5 | 573.1 |
| Sodium cyanide, lb (band) | 550–700 million | 550–700 million | 400–550 million | 400–550 million |
| Hydrocyanic acid, lb (band) | 1,000–2,500 million | 1,000–2,500 million | 850–1,000 million | 700–850 million |

For potassium cyanide EPA prints an exact figure rather than a band, which it does when too few
reporters make a band meaningful. The site rows show why (1), for 2023:

| Site | City | Activity | 2023 volume, lb | t *(calculated)* | Form reported |
| --- | --- | --- | ---: | ---: | --- |
| Univertical LLC | Angola, Indiana | Manufacture | 100,271 | 45.5 | Other solid |
| PhibroChem | Teaneck, New Jersey | Import | 883,547 | 400.8 | Other solid |
| Special Materials Company | New York, New York | Import | 184,525 | 83.7 | Large crystals |
| United Mineral & Chemical Corp. | Lyndhurst, New Jersey | Import | 95,236 | 43.2 | Large crystals |

- **US manufacture is 8 % of US supply** (45.5 t of 573.1 t in 2023, *calculated*), and the rest is
  imported. The sodium cyanide band of 2023 is 317 to 435 times the potassium figure *(calculated,
  400 and 550 million lb against 1,263,579 lb)*.
- **The grade is not fixed by this source.** Three of the four sites report a maximum
  concentration that EPA's CSV prints as `? 90%`: the inequality symbol did not survive the export,
  so no purity is taken from it here.
- **Where the imported material is made is OPEN.** CDR names importers, not foreign plants. World
  producers and capacities are **OPEN**.
- **The route of the Univertical site is OPEN.** CDR does not report routes. The site's first NAICS
  code is 325180 *Other basic inorganic chemical manufacturing* and its second 331421 *Copper
  rolling, drawing and extruding* (1).

## Routes and demonstrated scale

All routes end at the same salt; they differ in where the cyanide comes from and in how the water
is removed.

| Route | Demonstrated scale | Evidence read here | Decision |
| --- | --- | --- | --- |
| **HCN + KOH solution, evaporative crystallisation, filtering or centrifuging, drying, compaction** | **Commercial. Industry scale sourced, the potassium line's own output OPEN.** In Europe fewer than a dozen sites make NaCN and KCN, each 8,000–50,000 t/a dry, and the same facilities serve both salts; Wesseling is listed as the only solid-KCN site (26, §6.5.1.4 pp. 259–260). Draslovka Kolín is permitted for 29,000 t/a of alkali cyanides as 98 % cyanide and names potassium cyanide among its products (27). EPA names two US KCN plants of 1991 with capacity **not available** (19, §4.3 pp. 4-17/4-18). The current US site, Univertical (45.5 t in 2023), reports no route (1) | The whole chapter (26, §§6.5.2–6.5.3 pp. 261–271): the process steps, 0.2–3 % excess alkali, >98 % yield on HCN, raw material per tonne, steam and power, air and water emissions, and the scrubber liquor recycle. EPA's unit train and vent arrangement for the identical sodium process (19, §4.2.1 pp. 4-14/4-16); US 2,993,754, which states that repeating its worked example with an aqueous potassium hydroxide feed gives potassium cyanide in like manner (20, col. 5 lines 27–31) and gives vacuum, temperature and free-alkali ranges; US 3,619,132, whose claim 2 names potassium hydroxide (21, col. 5 lines 18–19); US 8,641,997, whose Example 2 analyses a potassium cyanide crystallisate and its briquets (22, col. 5 lines 14–22); US 3,615,176, which states that potassium cyanide granules and briquettes are made by its drying and compaction process (23, col. 5 lines 57–61) | **Selected.** It is the sourced commercial route and the only one whose two feeds are library entries |
| HCN + KOH solution, sold as a solution or as a wet cake | **OPEN** | The traded form exists: UN 3413 *Potassium cyanide solution*, class 6.1, PG I (6). US 6,162,263 claims shipping a wet cake of 75–98 wt% (preferably 85–95 wt%) metal cyanide with 4–24 wt% water and 1–5 wt% hydroxide, crystallised at 30–70 °C (preferably 50–60 °C), with potassium cyanide named in claim 8 (24, col. 3 lines 33–48; col. 8 lines 53–56); all its worked examples are sodium and bench scale | Variant. It removes the dryer and the solids handling and moves the water to the customer |
| Reactive fluidised-bed spray granulation: HCN gas into a bed sprayed with caustic potash | **Pilot. OPEN for a plant** | US 5,958,588 Example 3 runs 40 wt% caustic potash and BMA-reactor HCN gas at a bed temperature of 107 °C, circulating gas 10 m³/h at an inlet temperature of 150 °C and an HCN/KOH mole ratio of 1.08, giving granules of 99.1 % KCN, 0.2 % KOH, 0.1 % K₂CO₃, 0.1 % potassium formate, 0.5 % water, bulk density 700–750 g/l (25, col. 11 lines 16–35) | Not selected: it is a different unit operation (no crystalliser, no centrifuge), it needs a dry HCN gas feed rather than the library's refined liquid, and no plant scale was found. It is the strongest alternative for a later comparison |
| Absorption of raw HCN converter gas in alkali, without refining the HCN | **Commercial for sodium; OPEN for potassium** | US 3,619,132 feeds a crude, CO₂-free methane–ammonia synthesis gas of 10–30 vol% HCN from a working production installation, with an off-gas train of caustic washer, ammonia absorption tower and acid safety washer, and names potassium hydroxide as an alternative alkali (21, col. 2 lines 37–44; col. 3–4; its Example 1 is sodium only). For sodium, `sodium-cyanide-1` records that converter-gas carbon dioxide and formate appear in the product as carbonate and formate and that an electrolyte model is needed (10) | Not selected: it puts carbonate in the product and needs a model the library does not have |
| Alkali carbonate + carbon + nitrogen or heated air, in a rotating reaction drum | **OPEN**: no capacity in the document | US 1,699,362 (1929) describes a continuous two-stage apparatus for alkali metal cyanides from an alkali carbonate, coke and finely divided iron, with nitrogen-bearing gas at 1000–1500 °C or air at 500–1000 °C, carbon monoxide burnt to preheat the air, and a second, externally heated nitrogen-fed drum (3, p. 1, lines 1–55; p. 2, lines 1–55) | Historical. Not selected |
| Melt routes (Castner, cyanamide, blood) | **Not used industrially in Europe** (26, §6.5.2.1 p. 261), which adds that melting can compete only where electricity is cheap enough | The issue's own cross-reference also calls them historical (9) | Not selected |
| Metathesis from another cyanide salt | **OPEN** | None found | Not selected |

**Why the selected route.** It is the route EPA states industry uses for this salt (19), it is the
one the potassium-bearing patents describe (20, 21, 22, 23), and this library already holds both
of its feeds (`hydrogen-cyanide-1` delivers 99.5 wt% liquid HCN, `potassium-hydroxide-1` proposes
50 wt% KOH). **What the sources do not give is a potassium cyanide plant**: EPA says the capacity
of the two 1991 plants is not available, the patents state their potassium content in the
description and in ranges rather than in a worked potassium example with masses — the single
exception is the briquetting Example 2 of (22), which is an analysis, not a flowsheet — and the
claims of (22) and (23) are limited to the sodium salt. Every per-plant quantity on this page is
therefore still **ASSUMED** or **OPEN**.

**Two sources disagree about one of the named sites, and the dates explain it.** The BREF's site
table lists Kolín as making solid **sodium** cyanide only (26, Table 6.33 p. 260), while the
Czech integrated permit has named *kyanid draselný* in the operative description of that plant
since the decision of 4 October 2007 and through its later changes (27). The BREF table carries
industry data of about 2004 and the adopted edition is of August 2007, so the straightforward
reading is that the table predates the Czech potassium line rather than contradicting the permit.
**Which European sites make solid potassium cyanide today is OPEN**, and nothing here was checked
against a current company or authority statement.

## Proposed basis and battery limits

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of solid potassium cyanide: 99.0 wt% KCN, 0.5 wt% free KOH, 0.5 wt% water | Sourced range, value **ASSUMED** inside it. EPA gives 99 % purity for the commercial salt by this route, and 99.5+ % with high-quality feeds (19, §3.1.3 p. 3-3); the compacted potassium cyanide of US 8,641,997 Example 2 analyses 97–99 % KCN, 0.2–0.6 % KOH and 0.2–2 % water (22, col. 5 lines 14–22). The point chosen here is EPA's 99 %, with the free alkali and the water inside the briquet ranges of (22) |
| Form | Dry compacted solid. Commercial cyanide shapes in (22) are pellets of 0.1–5 mm, pulvinate briquets of about 15–40 g and tablets of about 20–40 g (col. 1 lines 27–31); US sites report "large crystals" and "other solid" (1). Which shape a potassium plant makes is **OPEN** | Open |
| Capacity | 1,000 t/a over 8,000 h/a, so 125 kg/h | **ASSUMED, and an order of magnitude below the sourced plants.** It is about 1.7 times the whole US supply of 2023 (573.1 t) and 22 times the one US plant's reported volume *(calculated from (1))*, but European cyanide sites run at 8,000–50,000 t/a dry of the two salts together (26, §6.5.1.4 p. 259) and Kolín is permitted for 29,000 t/a (27). The sources also explain the mismatch: the same line makes both salts (26, §6.5.1.4 p. 259), and (23, col. 5 lines 57–61) says the potassium market is met by **occasionally** running the process with potassium crystals. **A campaign on a shared line, not a dedicated 1,000 t/a plant, is the realistic reference case**; fixing which is a Tier 1 item |
| Hydrogen cyanide | Liquid, 99.5 wt%, stabilised with phosphoric acid, at 283 K, as `hydrogen-cyanide-1` delivers it (10). The sourced practice feeds hydrogen cyanide as a **vapour** into the circulating liquor (20, col. 2 lines 40–46, and the worked example, which runs from the foot of col. 4 to col. 5 line 26) | Sourced in the library; the vaporiser that the sourced arrangement implies is not in the outline above, and the fate of the stabiliser in an alkaline liquor is **OPEN** |
| Potassium hydroxide | 50 wt% solution, as `potassium-hydroxide-1` proposes (10) | Sourced twice over for this duty: about 50 wt% caustic at normal temperature, up to 73 wt% if fed hot, in which case the reactants carry substantially all of the evaporator heat (20, col. 4 lines ~1–8); 30–70 wt%, preferably 50 wt%, in (21, col. 2 lines 41–44) |
| Free alkali in the liquor | 0.2–3.0 wt% excess throughout the solution, not over about 1 wt% preferred in the mother liquor; above about 4 wt% the circulating system bumped and lost circulation (20, col. 3 lines 28–45). (21) reports about 2 % free lye leaving its absorption step (col. 2 lines 10–11) | Sourced range. The value is not separately **ASSUMED** here: it is the mother liquor, not the product, and the product's free alkali is fixed by the grade row above |
| Free alkali in the product | 0.5 wt%, inside the 0.1–1 wt% (in particular 0.2–0.74 wt%) of parent hydroxide that (22) says is deliberately retained to stabilise the crystallisate (col. 3 lines 24–29), and inside the 0.3–0.6 % of its potassium cyanide Example 2 | Sourced range, value **ASSUMED** inside it. Alkaline conditions suppress hydrogen cyanide evolution — a draft ATSDR profile puts the pK_a at 9.2 and describes solutions above pH 12 as practical for preventing significant outgassing (7, ch. 4 §4.2) |
| Crystalliser | Vacuum evaporator-crystalliser, 40–100 mmHg absolute (5.3–13.3 kPa), liquor below 70 °C and preferably about 60 °C, about 10 wt% crystals in the circulating slurry (20, col. 2 lines ~60–65 for the temperature; col. 3 lines ~17–27 for the scrubbing trays; the worked example at the foot of col. 4 to col. 5 line 26 for 60 mmHg, a mother liquor boiling at 60–62 °C and about 10 wt% crystals; col. 4 of the apparatus description for the 40–100 mmHg range). (21) separates absorption (200–700 Torr) from crystallisation (15–70 Torr), both at 35–70 °C (col. 2 lines 31–33; col. 6 lines 15–20) | Sourced for the **sodium** salt and for alkali metal cyanides generally; no potassium run with these conditions was read |
| Cake moisture | 8–13 wt% water from a rotary filter, 2–10 wt% from a centrifuge (22, col. 3 lines 8–25); the potassium cyanide crystallisate of its Example 2 carried 8–10 % water | Sourced range; which machine a potassium plant uses is **OPEN** |
| Operating hours | 8,000 h/a | **ASSUMED** |
| Region | Generic | **ASSUMED** |

**Inside:** hydrogen cyanide receipt, neutralisation with cooling, evaporation and crystallisation,
centrifuging with mother-liquor recycle, drying, compaction and packing, condensation of the
evaporator vapour, and collection of the unit vents with alkaline scrubbing (unit 6, with its own
potassium hydroxide make-up).

**Outside:** production of hydrogen cyanide and of potassium hydroxide, treatment of the
condensate and of the spent scrubber liquor (both leave the plant to `cyanide-detoxification-1`
as this page draws it; the sourced practice returns them to the process, see
[the vent scrubber](#the-vent-scrubber-unit-6-and-where-its-liquor-goes)), the scrubbed vent once
it is released, the plating or gold-recovery customer, and any potassium gold cyanide or other
derivative made from the product.

**A regulator draws the same cut.** US air law treats this plant as a *sodium cyanide process
unit* even when potassium hydroxide is used — the definition says so in those words — and runs
that unit from the reaction of refined hydrogen cyanide with the hydroxide to the point where the
solid is shipped or used, splitting it into a **wet end** and a **dry end** that begins where the
water is removed, usually in the drum filter (28, §63.1103(g)(2)). The envelope of this page is
the same span; the wet-end/dry-end split falls between units 3 and 5 of the outline.

```text
 HCN 99.5 wt% (liquid, 283 K)        KOH 50 wt%
             │                            │
             ▼                            ▼
     ┌───────────────────────────────────────┐
     │ 1 Neutraliser, cooled recycle loop    ├── vent ──► 6
     └──────────────────┬────────────────────┘
                        │ KCN liquor + free KOH
                        ▼
     ┌───────────────────────────────────────┐  vapour   ┌─────────────────────┐
     │ 2 Vacuum evaporator / crystalliser    ├──────────►│ 4 Condenser and     │
     └──────────────────┬────────────────────┘           │   vacuum system     │
           slurry       │       ▲ mother liquor          └──────────┬──────────┘
                        ▼       │                   non-condensables ──► 6
     ┌──────────────────────────┴────────────┐                      │
     │ 3 Centrifuge or rotary filter          ├── vent ──► 6         ▼ condensate
     └──────────────────┬────────────────────┘            to cyanide detoxification
                        │ wet cake                                (outside)
                        ▼
     ┌───────────────────────────────────────┐
     │ 5 Dryer and compactor                 ├── vent ──► 6
     └──────────────────┬────────────────────┘
                        ▼
                 product, drums

  KOH make-up ──►┌──────────────────────────┐── scrubbed vent ──► to atmosphere
   vents of 1,   │ 6 Alkaline vent scrubber │
   3, 4 and 5 ──►└──────────────────────────┘── spent liquor ───► to cyanide
                                                                  detoxification
                                                                  (outside)
```

This block outline is our own arrangement, not a copy of any flowsheet, and it is drawn with a
separate neutraliser ahead of the crystalliser. **The sources disagree with each other on exactly
that point.** (20) eliminates the separate reactor: hydrogen cyanide vapour is metered into the
slurry circulating through the
evaporator-crystalliser and the caustic is fed over sieve-plate scrubbing trays in the vapour
space, which is what keeps the condensate nearly cyanide-free (col. 3 lines ~17–27; the worked
example). (21) does the opposite on purpose, splitting absorption and crystallisation into two
vessels at two pressures (col. 1 lines ~45–55). EPA describes a reactor and a crystalliser as
separate units (19, §4.2.1 pp. 4-14 and 4-16), and the Czech permit lists neutralisation and
concentration as separate operations (27). Keeping them separate here is therefore **ASSUMED**;
which arrangement a potassium plant uses is **OPEN**, and the choice moves the cooling duty, the
condensate cyanide and the vent load.

The conditions are no longer all open — 40–100 mmHg and a liquor below 70 °C, preferably about
60 °C, with 0.2–3.0 wt% free alkali (20); 15–70 Torr and 35–70 °C (21); cake moisture by filter
or centrifuge, and drying and compaction, from (22) and (23) — but they are sourced for the
**sodium** salt or for alkali metal cyanides as a class, not measured on a potassium run.

**Two envelopes, and which one each table uses.** The per-tonne table below is drawn around
**units 1 to 5**: the collected vent crosses that envelope as hydrogen cyanide, and the condensate
crosses it as water (its cyanide load is discussed below, and for a potassium liquor it is
**OPEN**). The scrubber (unit 6) is inside the plant but outside that table, because its caustic
make-up and its liquor circulation are not fixed by anything read here; it is balanced on its
own, in [the vent scrubber](#the-vent-scrubber-unit-6-and-where-its-liquor-goes). Nothing is
scrubbed twice: the condensate from unit 4 goes to cyanide destruction and **not** to the
scrubber, and
only the vents and the non-condensables reach unit 6.

## Mass balance per tonne of product

### Reaction and molar masses

HCN + KOH → KCN + H2O

Molar masses from the MIT-licensed `chemicals` package, version 1.5.2 (4): HCN 27.0253,
KOH 56.1056, KCN 65.1157, H2O 18.0153 g/mol; atomic masses C 12.0107, H 1.00794, N 14.0067,
O 15.9994, K 39.0983.

### Screening case

The envelope is units 1 to 5 of the [block outline](#proposed-basis-and-battery-limits). The
collected vent therefore leaves this table as hydrogen cyanide, before the scrubber converts it;
the scrubber's own feed and outlets are in
[the next section](#the-vent-scrubber-unit-6-and-where-its-liquor-goes) and are **not** part of
the closure below.

Per 1 t of product with 990 kg of KCN: 990 / 65.1157 = **15.2037 kmol** of KCN *(calculated)*,
so 15.2037 kmol each of HCN and KOH react and 15.2037 kmol of water forms. The feed hydrogen
cyanide carries 0.5 wt% of other matter, counted here as water (**ASSUMED**), and 0.1 % of the
hydrogen cyanide fed is **ASSUMED** to leave units 1–5 unreacted. The potassium hydroxide fed is
the 853.01 kg that react plus the 5 kg of free alkali that leaves in the product, delivered as a
50 wt% solution.

| Per t of product | Calculation | kg | C, kg | H, kg | N, kg | O, kg | K, kg |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Hydrogen cyanide (as HCN) | 15.2037 × 27.0253 / 0.999 | 411.30 | 182.790 | 15.340 | 213.167 | 0.000 | 0.000 |
| Water with the hydrogen cyanide | 411.30 × 0.005 / 0.995 | 2.07 | 0.000 | 0.231 | 0.000 | 1.836 | 0.000 |
| Potassium hydroxide (as KOH) | 853.01 + 5 | 858.01 | 0.000 | 15.414 | 0.000 | 244.676 | 597.923 |
| Water with the 50 wt% solution | 858.01 × (1 − 0.50)/0.50 | 858.01 | 0.000 | 96.010 | 0.000 | 762.002 | 0.000 |
| **In** | | **2,129.39** | **182.790** | **126.995** | **213.167** | **1,008.514** | **597.923** |
| KCN in the product | 15.2037 × 65.1157 | 990.00 | 182.607 | 0.000 | 212.954 | 0.000 | 594.439 |
| Free KOH in the product | 0.5 wt% of 1 t | 5.00 | 0.000 | 0.090 | 0.000 | 1.426 | 3.484 |
| Water in the product | 0.5 wt% of 1 t | 5.00 | 0.000 | 0.559 | 0.000 | 4.441 | 0.000 |
| Water evaporated, to condensate | 858.01 + 2.07 + 273.90 − 5 | 1,128.98 | 0.000 | 126.331 | 0.000 | 1,002.647 | 0.000 |
| Hydrogen cyanide in the collected vent, leaving units 1–5 | 411.30 × 0.001 | 0.41 | 0.183 | 0.015 | 0.213 | 0.000 | 0.000 |
| **Out** | | **2,129.39** | **182.790** | **126.995** | **213.167** | **1,008.514** | **597.923** |

**Residual: below 0.01 kg/t in total and for C, H, N, O and K** (the script prints −0.0015 kg from
the rounding of the molar masses). The requirement in the plan is 0.5 kg/t.

**This closes by construction**, because the evaporated water is obtained by difference and the
feeds follow from the stoichiometry; the element columns check the arithmetic, not a plant. **An
external check is available, and the table passes it.** The BAT reference document gives the raw
material needed per tonne of product: **0.87 t of KOH and 0.42 t of HCN per tonne of KCN**, against
0.82 t NaOH and 0.55 t HCN for the sodium salt (26, Table 6.34 p. 266). Its basis is 100 % product
(the same chapter quotes energy per t of 100 % NaCN/KCN), so the table above has to be divided by
0.99 to compare: **415.5 kg of HCN and 866.7 kg of KOH per tonne of pure KCN** *(calculated)*,
which is **1.1 % below** the BREF's hydrogen cyanide and **0.4 % below** its potassium hydroxide.
The residual difference is the excess each basis carries over stoichiometry (415.0 kg HCN and
861.6 kg KOH per tonne of pure KCN, *calculated*): the BREF figures sit 1.2 % and 1.0 % above it,
this page 0.1 % and 0.6 %. Both are inside the 0.2–3 % excess alkali and the yield above 98 % on
hydrogen cyanide that the same section states (26, §6.5.3.1 p. 266); the BREF's own pair implies a
yield of 98.8 % on hydrogen cyanide *(calculated)*, against the 99.9 % **ASSUMED** here. **So the
feed side of this balance is consistent with published plant practice, and its one real deviation
is that it assumes a tighter hydrogen cyanide yield than the industry quotes.** Internally,
`sodium-cyanide-1` needs 0.5515 kg of HCN per kg of NaCN against 0.4150 kg per kg of KCN here
(*calculated* from the molar masses), the difference being only the heavier cation; the BREF's two
rows stand in the same ratio.

**The condensate is written as pure water, and it probably is not: the one measurement found is
for the sodium salt, and it is a floor there, not a ceiling.** The condensate leaves the plant to
cyanide destruction, so it carries cyanide; the table gives it none, because the **ASSUMED** 0.1 %
slip is put wholly in the vent. (20) measured the cyanide in the condensate of both arrangements
of the sodium process (col. 5 lines ~19–26):

| Arrangement in (20) | Cyanide in the condensate | Per t of product, on 1,128.98 kg of condensate |
| --- | --- | --- |
| Caustic fed over scrubbing trays in the evaporator vapour space, no separate reactor | **less than 1 ppm** | **below 0.0011 kg as CN** (0.0012 kg as HCN) *(calculated)* |
| Caustic added in a separate reactor ahead of the evaporator | **at least 17 ppm** | **at least 0.019 kg as CN** (0.020 kg as HCN) *(calculated)* |

Only the first row is an upper bound, and it belongs to the arrangement this page does **not**
draw. **The outline here has a separate neutraliser (unit 1) ahead of the crystalliser, so the
comparable measurement is the second row** — a floor in that plant's sodium liquor, with no
ceiling above it, which scales to about 0.020 kg/t as HCN on this page's condensate flow.
Carrying that number across to a potassium liquor is an analogy, not a measurement, so it is used
below only to illustrate what a non-zero condensate would do to the split. The split of the
cyanide that leaves units 1–5 outside the product is therefore stated as follows, and the reader
should treat all of it as a modelling choice rather than a result:

- The **total** outside the product, 0.41 kg/t, is **ASSUMED** (the 0.1 % slip). No source
  bounds it.
- Putting **all** of that total in the vent is likewise **ASSUMED**, and the second row above
  makes it unlikely: a sodium plant with this arrangement put about 0.020 kg/t, about 5 % of the
  assumed total *(calculated)*, in the condensate, which on the same assumed total would leave
  about 0.39 kg/t for the vent.
- **For a potassium liquor the split is OPEN.** Both measurements are for sodium cyanide liquor
  in one plant's equipment; the partial pressure of hydrogen cyanide above a **potassium**
  cyanide liquor, which would settle it, is **OPEN** (see Tier 2), as is whether the stabiliser
  and the carbonate change it.
- The one firm conclusion is directional: **the tray-scrubbed arrangement of (20) is the way to
  keep the condensate clean**, and adopting it is a Tier 1 decision, not a bound this page may
  assume.

### The vent scrubber (unit 6), and where its liquor goes

Two sources describe the vent system of this process, and together they change the battery limits
drawn above.

- EPA, for the sodium process it says potassium shares: the major cyanide emission source is the
  crystalliser vent, which typically passes through water and then a caustic scrubber to recover
  residual hydrogen cyanide; some plants vent the reactor to a flare; the drying air is recycled,
  so it is not an emission point; where air conveys the solid, a cyclone takes the dust out of the
  exhaust; and the removal that the scrubber and the flare achieve is **not available**
  (19, §4.2.1 pp. 4-15/4-16, §4.2.2 p. 4-16, and §4.3 p. 4-18 for the potassium case).
- The BAT reference document, for both salts: the excess drying air carrying hydrogen cyanide and
  ammonia goes to a washing system with **two** scrubbers — sodium or potassium hydroxide for the
  hydrogen cyanide and sulphuric acid for the ammonia formed by hydrolysis in the dryer
  (26, §6.5.2.6 p. 264 and §6.5.3.4 p. 268). **The alkaline scrubber liquor is not a waste: it is
  recycled back into production** (26, §6.5.3.4 p. 268), and §6.5.4.1 p. 270 sets out how — the
  solution circulates between a buffer vessel and the scrubber, is exchanged when its free
  hydroxide is too low, and the spent solution is then reconditioned with other cyanide-rich
  waste water to **substitute raw material in the neutralisation/crystallisation step**, only the
  cyanide-lean remainder going to destruction. The condensed evaporator vapour is likewise
  either returned to the process or sent to the detoxification unit (26, §6.5.3.5 p. 269).
  Non-condensable gases are treated in wet scrubbers (above 98 % abatement) or by incineration
  (above 99 %) (26, §6.5.3.5 p. 269).

**The outline above sends both liquors out of the plant; the sourced practice returns them.**
Which is drawn matters for the balance, so both are given here:

| | Outline of this page (**ASSUMED**) | Sourced practice (26, §§6.5.3.4–6.5.4.1, 6.5.3.5) |
| --- | --- | --- |
| Alkaline scrubber liquor | leaves to `cyanide-detoxification-1` | reconditioned and fed back to the neutralisation, replacing raw material |
| Evaporator condensate | leaves to `cyanide-detoxification-1` | either back to the process or to detoxification |
| Ammonia from hydrolysis | not drawn | a second, sulphuric-acid scrubber; the ammonium sulphate goes to a neighbouring HCN plant |
| Effect on the feed table | the 0.41 kg/t vent slip is a loss | it is not a loss: the feed falls to the no-slip case, 410.88 kg of HCN per t |

With the recycle, the 0.1 % slip **ASSUMED** here is a recycle, not a yield loss, which is also
why the BREF can quote a yield above 98 % on hydrogen cyanide while scrubbing its vents. This
page keeps the once-through arrangement because the library's `cyanide-detoxification-1` is the
only sink it can name, and marks the recycle as the change a Tier 1 design should make.

**Unit 6 as drawn, in numbers: two illustrative cases, and neither of them a bound.** Its
cyanide inlet is the vent line of the table above. Two cases are carried through the page to show
what the choice costs, not to bracket it: a **clean-condensate case** of 0.41 kg/t, which puts
the whole **ASSUMED** slip in the vent, and a **split case** of 0.39 kg/t, which moves 0.020 kg/t
to the condensate by analogy with the sodium measurement of (20). Both rest on the **ASSUMED**
total, and the second rests on the analogy as well, so both are illustrations of assumptions; for
a potassium liquor the real vent could lie outside the pair in either direction. On the first
case, neutralising 0.41 kg of hydrogen cyanide consumes 0.85 kg of potassium hydroxide per t of
product and makes 0.99 kg of potassium cyanide in the liquor *(calculated: 0.4113 / 27.0253 =
0.015219 kmol, × 56.1056 and × 65.1157)*; on the second, 0.81 kg and 0.94 kg *(calculated)*.

| Scrubber item | Value | Status |
| --- | ---: | --- |
| Cyanide reaching unit 6, as HCN | 0.41 or 0.39 kg/t in the two illustrative cases | Both follow from the **ASSUMED** 0.1 % slip, the second also from the sodium analogy of (20). Illustrations, not bounds: the total is assumed and the split is **OPEN** for a potassium liquor |
| Potassium hydroxide consumed on the cyanide, stoichiometric | 0.85 or 0.81 kg/t in the two cases | *calculated* from the two **ASSUMED** inlets. It is what those illustrations imply, not a minimum on the make-up, which is **OPEN** and is set by the purge and by carbon dioxide pick-up as well |
| Potassium hydroxide make-up as fed | **OPEN** | The liquor circulates and is exchanged on free hydroxide (26, §6.5.4.1 p. 270); no dose or purge rate is given |
| Cyanide in the liquor leaving unit 6, as KCN | 0.99 or 0.94 kg/t in the two cases | *calculated* from the two **ASSUMED** inlets, less whatever the scrubbed vent releases; an illustration, not a bound |
| Liquor circulation, purge rate and liquor strength | **OPEN** | Set by the vent gas flow, which is not sized |
| Cyanide in the scrubbed vent to atmosphere | **0.5–2 g per t of 100 % product** for a well operated plant (26, Table 6.35 p. 267), with ammonia 0.7–3 g/t, NOx 100–500 g/t and VOC 0–0.01 g/t | Sourced, but as a plant total rather than as this unit's outlet. EPA gives no removal efficiency (19, §4.2.2) |
| Acid scrubber for ammonia | not drawn above | Sourced (26, §6.5.2.6 p. 264); the ammonia make of this plant is **OPEN** |

**The 0.1 % slip does not reconcile with the sourced stack emissions, and the source says
nothing about the slip itself.** At the above-98 % abatement the BREF quotes, 0.5–2 g/t at the
stack implies 25–100 g/t reaching the scrubber *(calculated)*, while the slip **ASSUMED** here
puts 411 g/t there, four to sixteen times as much; carried through a 98 % scrubber it would
release 8.2 g/t *(calculated)*, four to sixteen times the BREF band rather than inside it. Read
as a screening figure the assumption is therefore the pessimistic end — it oversizes the
scrubber and the destruction duty rather than undersizing them — but that reading is ours, not
the source's: (26) reports stack emissions for well operated plants and gives neither a slip
nor a removal efficiency, and EPA gives none either (19, §4.2.2). The slip stays **ASSUMED**,
it is not a bound in either direction, and a design must replace it with a measured or modelled
vent before any of the dependent scrubber and detoxification figures on this page mean anything. On the water side the BREF's discharge to the
treatment plant is 0.4–6 g of cyanide per t (26, Table 6.36 p. 269), but that section states
those levels are **after** detoxification and before the biological plant, so it is not
comparable with the 19 g of cyanide per t that (20) measured in a sodium plant's raw condensate;
the two are consistent with a detoxification unit doing its work, and neither bounds the other.

Two consequences for the battery limits as drawn. **The plant's caustic demand is larger than the
table's 858.01 kg/t**, by a scrubber make-up that is **OPEN**; the illustrations above spend
0.81 to 0.85 kg/t of it on the cyanide alone, but the make-up as fed also covers the purge and
the carbon dioxide the vent carries, neither of which is sized here. And the two streams that go
to `cyanide-detoxification-1` are the condensate (1,128.98 kg/t) and the spent scrubber liquor
(flow **OPEN**); between them they hold the whole **ASSUMED** 0.41 kg/t, less whatever leaves
with the scrubbed vent, and how it divides is **OPEN** for a potassium liquor — the two cases
above only illustrate the division. **The detoxification duty this page hands over is therefore
an ASSUMED balance, not a sourced bound in either direction**: its size is whatever the assumed
slip makes it, and a measurement of the vent could put it above or below. Under the sourced
recycle both of those quantities return to the neutraliser instead, and the only cyanide leaving
the plant is the stack figure above plus the cyanide-lean stream from reconditioning.

### Streams the table does not show

| Stream | Amount per t of product | Basis |
| --- | ---: | --- |
| 50 wt% potassium hydroxide solution as delivered | 1,716.0 kg | *calculated*, 858.01 / 0.50 |
| Hydrogen cyanide stream as delivered (99.5 wt%) | 413.4 kg | *calculated*, 411.30 / 0.995 |
| Condensate to cyanide destruction | 1,129.0 kg | from the table, which writes it as pure water. Its cyanide load is **OPEN**: (20) measured about 0.02 kg/t as HCN in the condensate of a sodium plant with the arrangement drawn here, which is neither a floor nor a ceiling for a potassium liquor |
| Potassium hydroxide make-up for the vent scrubber | **OPEN** | The illustrations in [the vent scrubber](#the-vent-scrubber-unit-6-and-where-its-liquor-goes) spend 0.81 to 0.85 kg/t on the cyanide of an **ASSUMED** vent; the make-up as fed is not sourced |
| Spent scrubber liquor to cyanide destruction | **OPEN** | Carries 0.94 to 0.99 kg of KCN per t of product in those illustrations *(calculated from an **ASSUMED** inlet)*; the flow and the load as run are **OPEN** |
| Mother liquor circulating between the crystalliser and the centrifuge | **OPEN** in this balance; it is an internal recycle | (20) runs the slurry through the hydrogen cyanide addition point at 230 times the hydrogen cyanide feed rate on a mass basis and holds about 10 wt% crystals in it (col. 4 foot – col. 5 line ~13). At 411.30 kg of HCN per t that ratio is 94.6 t of circulating slurry per t of product *(calculated)*, which fixes a pump duty, not a boundary stream |
| Phosphoric acid entering with the stabilised HCN | **OPEN** | `hydrogen-cyanide-1` doses "about" a stabiliser level that this brief does not quantify |

### Sensitivity

Every input varied here is **ASSUMED** within the sourced range, or **ASSUMED** outright where the
row says so. All values *calculated* with the same script.

| Case | HCN fed, kg | KOH fed, kg | KOH solution, kg | Water evaporated, kg | HCN in the vent leaving units 1–5, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base: 99.0/0.5/0.5 product, 50 wt% KOH, 0.1 % slip | 411.30 | 858.01 | 1,716.0 | 1,129.0 | 0.41 |
| Product 97.0 wt% KCN, 0.6 % KOH, 2.4 % water (the low corner of (22) Example 2) | 402.99 | 841.78 | 1,683.6 | 1,088.2 | 0.40 |
| Product 99.5 wt% KCN, 0.2 % KOH, 0.3 % water (EPA's high-quality-feed grade, (19) §3.1.3) | 413.37 | 859.32 | 1,718.6 | 1,133.7 | 0.41 |
| Potash at 45 wt% | 411.30 | 858.01 | 1,906.7 | 1,319.6 | 0.41 |
| Potash at 32 wt% (membrane cell liquor, no evaporation upstream) | 411.30 | 858.01 | 2,681.3 | 2,094.2 | 0.41 |
| Hydrogen cyanide slip 1 % (**ASSUMED**, no source) | 415.04 | 858.01 | 1,716.0 | 1,129.0 | 4.15 |
| No slip (**ASSUMED**, no source) | 410.88 | 858.01 | 1,716.0 | 1,129.0 | 0.00 |

**The caustic strength is the choice that matters.** Taking the 32 wt% cell liquor instead of the
50 wt% product of `potassium-hydroxide-1` raises the water to evaporate by 85 % *(calculated,
2,094.2 against 1,129.0 kg)*; the sourced practice goes the other way, up to 73 wt% caustic fed
hot, at which point the reactants carry substantially all of the evaporator heat (20, col. 4
lines ~1–8), so where the evaporation is cheapest — in the potash plant or here — is a real
choice and is **OPEN**. The product grade moves the feeds by about 2.5 % across the sourced range
(402.99 to 413.37 kg of HCN), and the vent slip is negligible in mass but not in hazard.

## Energy

Nothing here is a plant figure; the sources give conditions, not duties. Every item below is an
order-of-magnitude check on the conditions that are sourced.

- **Heat of neutralisation: about 1.67 GJ per t of product** *(calculated)*. With the
  formation enthalpies of `chemicals` 1.5.2 (4) for HCN(g) +135.14, KOH(s) −424.72, KCN(s)
  −113.47 and H2O(l) −285.83 kJ/mol, the reaction HCN(g) + KOH(s) → KCN(s) + H2O(l) releases
  109.72 kJ/mol, and 15.2037 kmol/t gives 1.668 GJ/t. EPA's own property table gives the heat of
  formation of potassium cyanide as −113 × 10³ J/mol (19, Table 3-3 p. 3-5), which agrees with
  the package value to three figures — an independent check on the one formation enthalpy that
  is specific to this product. **The states are still wrong for this plant**: the feeds are
  liquid hydrogen cyanide and a 50 wt% solution, and the product leaves in solution. The same
  EPA table gives a heat of solution of +11.7 × 10³ J/mol, which takes back 0.178 GJ/t
  *(calculated, 15.2037 kmol × 11.7 kJ/mol)*, about 11 % of the figure above; the enthalpies of
  dilution of the caustic and of vaporisation of the hydrogen cyanide are **OPEN**. The figure is
  quoted to show the size of the heat that the evaporation has to absorb, not as a duty.
- **The sourced arrangement removes that heat by boiling, not by cooling.** In (20) the hydrogen
  cyanide is mixed into a boiling liquor, so the heat of reaction leaves as steam and the
  temperature is set by the crystalliser pressure (col. 3 lines ~1–9; col. 4 of the apparatus
  description); with a 50 wt% caustic feed the latent heat of the hydrogen cyanide vapour and the
  heat of reaction together supply nearly one-third of the heat the evaporator needs, the rest
  coming from a heater (col. 5 lines ~5–9). Applied to the figures here, that one-third of the
  evaporation duty is 0.89 GJ/t and the external heat about 1.8 GJ/t *(calculated from the duty
  below)* — for the sodium salt, with a vapour hydrogen cyanide feed, and therefore **not** a
  steam demand for this plant.
- **Heat to evaporate the water: about 2.66 GJ per t of product** *(calculated)*, at a sourced
  crystalliser condition rather than an assumed one. (20) runs its evaporator at about 60 mmHg
  absolute (8.00 kPa) with the mother liquor boiling at 60–62 °C (col. 5 lines ~1–3). Taking the
  liquor at 61 °C and the vapour leaving at 61 °C and 8.00 kPa, the IAPWS-95 formulation
  (`iapws` 1.5.5, (5)) gives 2,613.5 kJ/kg for the vapour and 255.4 kJ/kg for saturated liquid
  water at 61 °C, a difference of 2,358.2 kJ/kg, and 1,128.98 kg gives 2.662 GJ/t. This is a
  single-effect vapour duty with no sensible heating of the feed, no crystallisation enthalpy and
  no heat recovery; the steam demand is this figure less the reaction and latent heat credited
  above, divided by the number of effects and the exchanger efficiency, and it must be summed on
  the boiler's heat rather than on a delivered latent heat. **Steam per tonne is OPEN.**
- **The boiling point elevation is no longer open for the sodium liquor, and it is large.** Water
  at 8.00 kPa boils at 41.5 °C by IAPWS-95 (5), while the liquor of (20) boils at 60–62 °C, an
  elevation of **18.5 to 20.5 K** *(calculated)*. The crystalliser of (21) is consistent: 50 Torr
  (6.67 kPa, water at 38.1 °C) with the liquor at 54 °C, about 16 K (21, col. 4 line 29 – col. 5
  line 2). **For a potassium cyanide liquor the elevation is OPEN**, and it drives the
  temperature difference every evaporator surface is sized on.
- **Solubility.** EPA's property table gives 71.6 g of potassium cyanide per 100 g of water at
  25 °C (19, Table 3-3 p. 3-5), and states that the salt forms no dihydrate (§3.1.3 p. 3-3) —
  which removes one question the sodium route has. **One point is not a curve**: the solubility
  against temperature, which decides how much of the solid is won by evaporation and how much by
  cooling, is still **OPEN**.
- **Steam and power are sourced for the industry, and the single-effect duty above fits them.**
  The BAT reference document reports **1.3–1.5 t of steam and 0.1–0.15 MWh of electricity per
  tonne of 100 % NaCN or KCN**, with steam used in the crystallisation and in the waste water
  detoxification, electricity in control systems, motors, pumps and caustic tracing, and natural
  gas in the air dryers (26, §6.5.3.2 p. 267). The duty above is 2.69 GJ per tonne of pure
  product *(calculated, 2.662 / 0.99)*; at a latent heat of about 2,130 kJ/kg, which is an
  **ASSUMED** low-pressure steam condition, the BREF band is 2.77–3.20 GJ/t *(calculated)*. The
  two agree to within about 20 %, which says that European practice runs this evaporation close
  to a single effect and spends the margin on the detoxification unit and on losses, rather than
  on the multiple-effect or vapour-recompression saving that the margin would otherwise allow.
  The power figure, 0.36–0.54 GJ/t *(calculated)*, is the only one this brief has for the vacuum
  system, the slurry circulation, the centrifuge and the compactor together.
- **One figure in the BREF cannot be reconciled and is not used.** §6.5.2.4 p. 263 puts the
  energy released by the neutralisation reaction at 460 kJ/mol. That is 7.06 GJ per
  tonne of pure potassium cyanide *(calculated)*, four times the 1.69 GJ/t that the formation
  enthalpies give for the same reaction (above) and more than twice the whole steam input the
  same chapter reports, which it could not be if the heat were, as the same sentence says, used
  to evaporate the water; the sentence also names the crystals formed as the hydroxides where it
  must mean the cyanides. **This page takes the printed figure as unexplained, keeps its own
  109.72 kJ/mol, and recommends that any design re-derive the duty rather than take either
  number second hand.**
- **Drying, compaction, vacuum and pumping power per unit: still OPEN.** No per-unit duty was
  found. The sourced
  arrangement for drying and compaction is (23): hot air to the filter hood at 250–450 °C
  (preferably 375–400 °C), pneumatic adiabatic drying with carbon-dioxide-free air at 275–400 °C
  taking crystals from about 3 % water to below 0.05 %, product leaving at 175–250 °C, and roll
  compaction at 125–225 °C and 5,000–15,000 psi (col. 2 lines ~9–45), with a closed recirculating
  drying-air loop whose scrubber-condenser cools the air to 50–60 °C and removes hydrogen cyanide
  and cyanide dust (col. 3 lines ~50–71). (22) describes the opposite choice for the same duty —
  compacting the moist crystallisate at 10–140 N/cm roll force and draining the expressed liquor
  back to the crystalliser, with no hot-gas drying at all (col. 3 lines ~46–55) — and its
  potassium cyanide Example 2 is of that kind. **Which of the two a potassium plant uses, and
  what either costs in energy, is OPEN.** The BREF describes the first: drying at about 300 °C
  with CO₂-free air in a closed loop, filtration and drying under slight vacuum, the moist
  crystals entering at about 12 % water and leaving at up to 0.5 %, with cyclones after the dryer
  (26, §§6.5.2.5–6.5.2.6 p. 264).

## Hazards to address in a design

**Not assessed.** This is a list of what regulation already fixes for the substances handled, with
its source; it is not a hazard study, it does not rank the risks, and it does not say that the
inventory proposed here is acceptable.

- **Classification.** Potassium cyanide has no entry of its own in Annex VI of Regulation (EC)
  No 1272/2008. It falls under the group entry 006-007-00-5, *salts of hydrogen cyanide* …,
  classified Acute Tox. 1/2 by all three routes and Aquatic Acute 1 and Aquatic Chronic 1, with
  H330, H310, H300, H410, the supplemental statement **EUH032** and Note A (8, Annex VI Part 3
  Table 3). Hydrogen cyanide itself is 006-006-00-X: Flam. Liq. 1, Acute Tox. 2 \*, Aquatic
  Acute 1, Aquatic Chronic 1, with H224, H330, H400, H410 (8, same table).
- **Acid contact.** EUH032 means "contact with acids liberates very toxic gas", and the CLP text
  assigns it to substances that react with acids to evolve acutely toxic gases, naming salts of
  hydrogen cyanide (8, Annex II Part 1 §1.2.3). A US federal response guide warns against contact
  of the solid salts with liquid or airborne acids, water or humid atmospheres, because hydrogen
  cyanide is then formed (2, pp. 1 and 3).
- **Alkali on the hydrogen cyanide side.** Hydrogen cyanide may polymerise autocatalytically
  without a stabiliser and may decompose violently on contact with alkaline material (11, hydrogen
  cyanide datasheet, hazards section, values credited there to EPA 1998). (20) states the
  mechanism for this route: vapour-phase polymerisation can be held off by a trace of sulfur
  dioxide or other acidic material in the vapour, but **that stabiliser is neutralised as the
  hydrogen cyanide meets the alkaline solution**, so the design has to mix fast enough into a
  large volume of alkali for the hydrogen cyanide to be neutralised before it polymerises
  (col. 1 lines ~37–48); its own answer is to meter the hydrogen cyanide into a fast circulating
  stream, and the prior art it cites cooled the reactor below 50 °C (col. 2 lines ~14–18).
  **This plant mixes
  hydrogen cyanide with a strong alkali on purpose**, so the dosing order, the local excess, the
  temperature and the loss of cooling are the first items of any study. Nothing here says how that
  is done safely.
- **Exposure limits.** OSHA: 10 ppm / 11 mg/m³ with a skin notation for hydrogen cyanide, and
  5 mg/m³ with a skin notation for cyanides as CN (12, Table Z-1). EU indicative limits: 1 mg/m³
  over 8 h and 5 mg/m³ short-term, as cyanide, with a skin notation, for hydrogen cyanide, for
  potassium cyanide and for sodium cyanide (13, Annex). NIOSH values immediately dangerous to life
  or health, as reported by CAMEO: 50 ppm for hydrogen cyanide and 25 mg CN/m³ for potassium
  cyanide (11); the same two numbers appear in a US federal guide (2, p. 1).
- **Inventory thresholds.** Potassium cyanide is an extremely hazardous substance with a threshold
  planning quantity of 100 lb (45.4 kg) and a reportable quantity of 10 lb, carrying the note that
  it is a reactive solid whose threshold planning quantity does not default to 10,000 lb; hydrogen
  cyanide has the same two values (14, Appendix A, with §355.15). The CERCLA reportable quantity is
  10 lb (4.54 kg) for potassium cyanide, sodium cyanide and hydrogen cyanide alike (15, Table
  302.4). Hydrogen cyanide is a regulated toxic substance with a 2,500 lb threshold under EPA's
  accidental release programme (16, §68.130 Table 1) and a 1,000 lb threshold under OSHA's process
  safety management standard (17, Appendix A); **potassium cyanide appears in neither list**.
  At 125 kg/h of product, 100 lb of product is 22 minutes of output *(calculated)*.
- **Transport.** UN 1680 *Potassium cyanide, solid*, class 6.1, PG I, labels 6.1, non-bulk
  packaging §173.211, bulk §173.242, 5 kg on passenger aircraft and 50 kg on cargo aircraft, with
  special provisions including B69 (sift-proof, weather-resistant bulk packagings for dry sodium or
  potassium cyanide) and W31 (hermetically sealed non-bulk packagings) (6, §172.101 and §172.102).
  Hydrogen cyanide stabilised with less than 3 % water is UN 1051, class 6.1 with a subsidiary 3,
  PG I, and is **forbidden on both passenger and cargo aircraft** (6).
- **Wastes.** Discarded potassium cyanide is the acute hazardous waste P098, sodium cyanide P106
  and hydrogen cyanide P063 (18, §261.33(e)). The reactivity characteristic has eight alternative
  criteria; the one that can reach a cyanide stream is §261.23(a)(5): a **cyanide or sulfide
  bearing waste which, when exposed to pH conditions between 2 and 12.5, can generate toxic gases,
  vapors or fumes in a quantity sufficient to present a danger to human health or the
  environment**. The pH range is the range of the *exposure* the waste must withstand, not a pH
  range the waste itself has to be in, and the test is the **quantity** of gas generated, for
  which the section sets no number and no test method; a waste that meets it carries EPA hazardous
  waste number D003 (18, §261.23(a)(5) and (b)). The condensate and the spent scrubber liquor of
  this plant fall to be assessed on that criterion, and their cyanide content is **ASSUMED** here
  rather than sourced (see
  [the vent scrubber](#the-vent-scrubber-unit-6-and-where-its-liquor-goes));
  **this brief does not assess them**. A hazardous waste listed under §261.33(e), such as
  spilled or off-specification product, is hazardous by the listing whatever the reactivity test
  gives.
- **Ammonia, and the second scrubber it needs.** Hydrolysis of cyanide at the temperature of the
  drying step forms formate and ammonia, and the ammonia has to be abated; the sourced practice
  is a sulphuric acid scrubber after the alkaline one, its ammonium sulphate going to a
  neighbouring hydrogen cyanide plant (26, §6.5.1.2 p. 259, §6.5.2.6 p. 264 and §6.5.3.4 p. 268,
  which puts the ammonia released at 0.7–3 g per t of product). How much this plant would make
  is **OPEN**, and no acid scrubber is drawn in the outline above.
- **Not covered at all here:** fire and explosion of the hydrogen cyanide feed, the dust of the
  dried product, cyanogen formation, the rate of that hydrolysis, personal
  protection, antidotes, detection, containment and bund sizing, emergency scrubbing capacity,
  worker exposure during drying and packing, and the occupational and environmental limits of any
  region other than the US and the EU.

## Library links

Checked against `processes/`, `coverage.yaml` and `lci/open/` on 29 December 2026 (10). No process
or coverage entry for potassium cyanide exists.

| Entry | Relation | Quantity |
| --- | --- | --- |
| `hydrogen-cyanide-1` | Feed, as delivered: liquid, 99.5 wt%, 283 K, phosphoric-acid stabilised | 0.411 t of HCN per t of product. At the capacity **ASSUMED** here that is 51 kg/h, about 1.5 % of that plant's 3.45 t/h *(calculated)* |
| `potassium-hydroxide-1` | Feed: 50 wt% potassium hydroxide, the state that entry proposes. It also supplies the scrubber make-up if the scrubber is run on potash | 0.858 t of KOH, i.e. 1.716 t of 50 wt% solution, per t of product, plus a scrubber make-up that is **OPEN**; the illustration in [the vent scrubber](#the-vent-scrubber-unit-6-and-where-its-liquor-goes) spends 0.00085 t/t of it on the cyanide of an **ASSUMED** vent *(calculated)* |
| `chlor-alkali-1` | **Not the right alkali.** It delivers sodium hydroxide; sodium in the liquor would end in the product. It is the supplier only if the vent scrubber is run on caustic soda, which is possible because that liquor leaves the plant to cyanide destruction rather than returning to the product | 0.61 kg of NaOH per t of product on the cyanide of the same **ASSUMED** vent *(calculated, the clean-condensate case's 0.015219 kmol × 39.9971 g/mol)*; the make-up as fed is **OPEN** |
| `potassium-chloride-1` | Upstream of `potassium-hydroxide-1`, not a direct feed | — |
| `cyanide-detoxification-1` | Outlet **as this page draws it**: the evaporator condensate and the spent scrubber liquor. The sourced practice recycles both to the neutralisation and sends only a cyanide-lean stream to destruction (26, §§6.5.3.4–6.5.4.1), which would cut this link to the purge. That brief proposes peroxide oxidation of a dilute HCN stream from `hydrogen-cyanide-1` and warns that a molecular balance gives no free, WAD or total cyanide assay | 1.129 t of condensate per t of product, plus the spent scrubber liquor (flow **OPEN**). Together they carry the **ASSUMED** 0.41 kg of cyanide as HCN per t of product, less what the scrubbed vent releases — an assumed balance, not a sourced bound. How it divides between the two streams is **OPEN** for a potassium liquor; (20) measured about 0.02 kg/t in the condensate of a sodium plant with the arrangement drawn here |
| `sodium-cyanide-1` | The sibling: the same neutralisation, evaporative crystallisation, drying and briquetting sequence for the sodium salt, at 6.25 t/h. EPA states the two processes differ only in the hydroxide (19, §4.3 p. 4-18), which is the strongest single ground for reading that entry's unit set across | Its HCN demand is 0.5515 t per t of NaCN *(calculated from the molar masses)* |
| `alkali-cyanates-1` | Neighbour, not a link. Cyanate is the oxidation product of cyanide and a likely impurity; that entry makes it from urea and carbonate instead | — |
| `cyanocobalamin-1`, `malononitrile-1`, `dl-methionine-1`, `methyl-methacrylate-1`, `isophorone-diamine-1` | Cyanide and HCN consumers in the library. **None of them buys the potassium salt**, so this product has no internal customer yet | — |

## What is still missing

**For Tier 1** (a sourced route, basis and mass balance):

1. **A potassium run with masses.** The route, the unit train, the vacuum, the temperature, the
   free alkali and the cake moisture are sourced (19, 20, 21, 22), but every worked example with
   masses or rates is for the **sodium** salt; the potassium material in (20), (21) and (23) is a
   statement that the same process serves, and (22) Example 2 is a product analysis with no flows.
2. **The output of a potassium cyanide line.** The sourced capacities are for plants making both
   salts — 8,000–50,000 t/a a site in Europe (26, §6.5.1.4 p. 259), 29,000 t/a permitted at
   Kolín (27) — EPA says the capacity of the two 1991 US plants is not available (19, §4.3
   p. 4-17), the patents give ratios rather than tonnages, and CDR gives a site volume but no
   route (1). The 1,000 t/a of this page is **ASSUMED** and probably the wrong shape of case:
   what is needed is the length and rate of a potassium campaign on a shared line, and what the
   changeover costs.
3. **A present-day site list.** The two US plants (19) names are from 1991 and the European site
   table of (26) carries data of about 2004; whether Wesseling, Kolín or either US site makes the
   salt today, what the current US site (1) runs, and who makes the imported material, are all
   **OPEN**.
   The emissions and effluent of a potassium campaign are open in the same way: (26) gives them
   per tonne of either salt (Tables 6.35 and 6.36) without separating the two, and the Czech
   permit sets vent limits for the shared plant rather than for the potassium product.
4. A published grade specification: purity, free alkali, water, carbonate, formate, chloride and
   heavy metals, with the use it serves (plating or precious-metal recovery). The ranges used here
   come from a briquetting example (22) and from EPA's 99 % (19), not from a sales specification.
5. The solubility of potassium cyanide against temperature, from an openly licensed source, and
   the boiling point elevation of its liquor — one solubility point at 25 °C is all this brief has
   (19, Table 3-3).
6. **The partition of the cyanide that leaves the crystallisation train outside the product, and
   its size.** (20) gives only a floor for the condensate of a separate-reactor arrangement
   (at least 17 ppm) and an upper figure for the tray-scrubbed one it prefers (below 1 ppm), both
   for the sodium salt; for a potassium liquor neither the split nor the total is sourced, and
   the total used here is the **ASSUMED** 0.1 % slip. Also needed: the vent flow, the scrubber's
   caustic make-up and purge, and the removal efficiency of the scrubber, which (19, §4.2.2) says
   is not available.
7. Cooling demand, the number of effects of the evaporation, and a steam and power figure for
   the potassium salt alone — (26, §6.5.3.2 p. 267) gives 1.3–1.5 t of steam and
   0.1–0.15 MWh/t for "NaCN/KCN" together.
8. The fate of the phosphoric acid stabiliser that comes with `hydrogen-cyanide-1`'s product, and
   whether the sourced practice of feeding hydrogen cyanide as a vapour means a vaporiser belongs
   inside the battery limits.
9. Whether a solution or wet-cake product (UN 3413; (24)) is the better reference case for this
   library.

**For Tier 2** (flowsheet and simulation):

1. An electrolyte model for the KCN–KOH–water system: solubility, boiling point elevation,
   activity of the cyanide ion and the hydrogen cyanide partial pressure above the liquor.
2. Heats of dilution and of crystallisation, and the enthalpy of vaporisation of hydrogen
   cyanide, to finish replacing the solid-state estimate above; the heat of solution of the
   product is now taken from (19, Table 3-3).
3. Hydrolysis and carbonate uptake rates, which set the formate, ammonia and carbonate in the
   product.
4. Dryer and compactor models, dust handling, and the vent collection system.
5. A hazard study of mixing hydrogen cyanide with strong alkali, of loss of cooling and of acid
   ingress, and the design of the emergency scrubber.
6. Treatment specification for the condensate and the scrubber liquor, agreed with
   `cyanide-detoxification-1` — and a decision on whether to adopt the sourced recycle of both
   into the neutralisation instead, which changes the battery limits of this page.

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. Everything
was read on 29 December 2026 from the URLs below. No encyclopedia (Ullmann, Kirk-Othmer) was read
or used; where a public-domain or CC BY source itself credits an encyclopedia for a statement,
that is recorded in its row and only that source's own wording of the fact is restated.

| No. | Source | Sections read | Reuse |
| --- | --- | --- | --- |
| 1 | US EPA, 2024 Chemical Data Reporting public database, [CSV package](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip) ([file list](https://www.epa.gov/chemical-data-reporting/access-cdr-data)) | Rows with chemical id 151-50-8, 143-33-9 and 74-90-8 of *Nationally Aggregated Production Volumes*, *Manufacture-Import Information* and *Industrial Processing and Use Information* | US Government work, no copyright asserted |
| 2 | US EPA National Response Team, [Quick Reference Guide: Cyanide Salts](https://nrt.response.epa.gov/sites/2/files/NRT%20WMD%20CHEM%20Cyanide%20Salts%20QRG%20FINAL%202017%2002%2017.pdf), February 2017 | p. 1, agent characteristics and exposure guidelines; p. 3, decontamination and waste management | US Government work, public domain |
| 3 | H. B. Kipper, [US 1,699,362](https://patentimages.storage.googleapis.com/b7/d4/a7/b28f743fff7b50/US1699362.pdf), *Alkali metal cyanide process and apparatus*, granted 15 January 1929 | Specification pp. 1–2 (the first two text columns) | USPTO: US patent text is typically not under copyright |
| 4 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, MIT licence, queried 29 December 2026 | Molar and atomic masses; `Hfs` for KCN and KOH, `Hfl` for water, `Hfg` for HCN | MIT licence |
| 5 | J. J. Gómez Romera and contributors, [`iapws`](https://github.com/jjgomera/iapws) 1.5.5 (GPL-3.0), implementing the IAPWS-95 formulation for the thermodynamic properties of ordinary water substance | Saturated temperature at 8.00 kPa and at 6.67 kPa; saturated liquid enthalpy at 61 °C; vapour enthalpy at 61 °C and 8.00 kPa | The package is open source; the values are computed numbers |
| 6 | 49 CFR 172.101 Hazardous Materials Table and 172.102 special provisions, [eCFR](https://www.ecfr.gov/current/title-49/section-172.101), issue of 23 December 2026 | Entries UN 1680, UN 3413, UN 1051, UN 1613, UN 3294; provisions B69, IP1, N74, N75, W31 | US Government work, public domain |
| 7 | US ATSDR, [Toxicological Profile for Cyanide](https://www.atsdr.cdc.gov/ToxProfiles/tp8-c4.pdf), **Draft for Public Comment** | Chapter 4 §4.2, pK_a and the pH above which solutions do not outgas appreciably | US Government work, public domain. **A draft, not a final profile** |
| 8 | [Regulation (EC) No 1272/2008 (CLP)](https://eur-lex.europa.eu/eli/reg/2008/1272), consolidated text of 1 September 2025, read from the Publications Office cellar service | Annex VI Part 3 Table 3, entries 006-006-00-X and 006-007-00-5; Annex VI Part 1 §§1.1.3.1 and 1.2.1; Annex II Part 1 §1.2.3 | EUR-Lex legal notice: consolidated texts under CC BY 4.0, Decision 2011/833/EU |
| 9 | [Issue #936](https://github.com/ChemE-as-Code/process-library/issues/936) and its cross-reference comment | The scope list of the class and the statement that the melt routes are historical | This repository's own issue tracker |
| 10 | This library: `processes/hydrogen-cyanide-1`, `processes/sodium-cyanide-1` (README.md and DESIGN.md D-001, D-002), `processes/potassium-hydroxide-1`, `processes/cyanide-detoxification-1`, `processes/alkali-cyanates-1`, `coverage.yaml`, `chemicals/chemicals.yaml`, `lci/open/` | December 2026 | CC BY 4.0 / AGPL-3.0-or-later as the repository states |
| 11 | NOAA CAMEO Chemicals, [hydrogen cyanide](https://cameochemicals.noaa.gov/chemical/14746) and [potassium cyanide](https://cameochemicals.noaa.gov/chemical/5150) | Physical properties (NIOSH IDLH) and hazards sections, using only the values credited there to US EPA and NIOSH | CAMEO terms allow free use of the US Government content; its NFPA ratings, AEGLs, ERPGs and CAS synonyms are third-party and are **not** used here |
| 12 | 29 CFR 1910.1000 Table Z-1, [eCFR](https://www.ecfr.gov/current/title-29/section-1910.1000), issue of 23 December 2026 | Entries for hydrogen cyanide and for cyanides as CN, with footnotes 1 and 4 | US Government work, public domain |
| 13 | [Directive (EU) 2017/164](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32017L0164), fourth list of indicative occupational exposure limit values, read from a web.archive.org copy | Annex, rows for hydrogen cyanide, potassium cyanide and sodium cyanide, with the footnotes on the skin notation, the averaging times and the reference conditions | As source 8 |
| 14 | 40 CFR part 355 Appendix A and §355.15, [eCFR](https://www.ecfr.gov/current/title-40/part-355), issue of 23 December 2026 | Entries for potassium cyanide and hydrocyanic acid, and the solid-form rule | US Government work, public domain |
| 15 | 40 CFR 302.4 Table 302.4, [eCFR](https://www.ecfr.gov/current/title-40/section-302.4), issue of 23 December 2026 | Entries for potassium cyanide, sodium cyanide, hydrogen cyanide, soluble cyanide salts and potassium hydroxide, with Note II | US Government work, public domain |
| 16 | 40 CFR 68.130 Table 1, [eCFR](https://www.ecfr.gov/current/title-40/section-68.130), issue of 23 December 2026 | Hydrocyanic acid entry; absence of any other cyanide entry | US Government work, public domain |
| 17 | 29 CFR 1910.119 Appendix A, [eCFR](https://www.ecfr.gov/current/title-29/section-1910.119), issue of 23 December 2026 | Hydrogen cyanide, anhydrous entry; absence of a potassium cyanide entry | US Government work, public domain |
| 18 | 40 CFR 261.33(e) and 261.23, [eCFR](https://www.ecfr.gov/current/title-40/section-261.33), issue of 23 December 2026 | P098, P106, P063 and P030 entries; §261.23(a)(5), the cyanide-bearing reactivity criterion, and §261.23(b), which assigns waste number D003 | US Government work, public domain |
| 19 | US EPA, *Preliminary Data Search Report for Locating and Estimating Air Emissions from Sources of Cyanide Compounds*, EPA-454/R-93-041, Office of Air Quality Planning and Standards, Research Triangle Park NC, September 1993, prepared by Midwest Research Institute, [PDF](https://19january2021snapshot.epa.gov/sites/static/files/2020-11/documents/cyanide.pdf) | §3.1.3 p. 3-3 (the commercial potassium cyanide route and its purity); Table 3-3 p. 3-5 (molecular weight, heat of formation, heat of solution, solubility at 25 °C); §4.2.1 pp. 4-14/4-16 and §4.2.2 p. 4-16 (the sodium process: reactor, crystalliser, drum filter, drying, pneumatic conveying, briquetting, the crystalliser vent through water and a caustic scrubber, the reactor flare, the recycled drying air, the conveying cyclone, and the absence of removal-efficiency data); Table 4-3 p. 4-14 (1991 sodium cyanide capacities); §4.3 pp. 4-17/4-18 (the two 1991 potassium cyanide plants, the absence of capacity data, and that only the hydroxide differs) | US Government work, public domain. **It is a preliminary report issued to solicit data, not a final one**, and it credits its process and property statements to Kirk-Othmer (its references 6, 10 and 15) and to an SRI producer directory (14); only EPA's own wording of the facts is restated here, and no table or figure is reproduced |
| 20 | W. R. Jenks and J. S. Linder, [US 2,993,754](https://patentimages.storage.googleapis.com/pdfs/US2993754.pdf), *Process for producing alkali metal cyanide*, E. I. du Pont de Nemours and Company, filed 2 January 1958, patented 25 July 1961 | col. 2 (the hydrolysis and temperature limits, and the statement of the process); col. 3 (sieve-plate scrubbing trays in the vapour space, negligible cyanide in the condensate, free alkali 0.2–3.0 % and the bumping above about 4 %); col. 4 (50 and 73 wt% caustic, the apparatus, 40–100 mmHg); the worked example from the foot of col. 4 to col. 5 line 26 (230:1 slurry circulation, about 2 % excess alkali, 60 mmHg, 60–62 °C, about 10 wt% crystals, 98.36 wt% NaCN product, condensate below 1 ppm against at least 17 ppm); col. 5 lines 27–31 (a potassium hydroxide feed gives potassium cyanide in like manner) | USPTO: US patent text is typically not under copyright |
| 21 | H.-J. Mann, K. Simon, R. Richter, F. Bittner, H. Burkhardt and J. Gensheimer, [US 3,619,132](https://patentimages.storage.googleapis.com/pdfs/US3619132.pdf), *Process for the production of alkali cyanides*, Deutsche Gold- und Silber-Scheideanstalt vormals Roessler (Degussa), filed 28 October 1968, patented 9 November 1971 | col. 1–2 (two-pressure operation, 200–700 Torr absorber and 15–70 Torr crystalliser, below 70 °C, about 2 % free lye, about 10 % solids, filters and centrifuges, drum or flow drier, feed gas of 10–30 vol% HCN, product above 98 %); col. 2 lines 41–44 (30–70 wt%, preferably 50 wt%, sodium or potassium hydroxide); col. 3–4 (the off-gas train); col. 4 line 29 – col. 5 line 2 (Example 1, sodium only: 400 Torr and 65 °C reactor, 50 Torr and 54 °C crystalliser, 2,300 parts by weight per hour of 99 % product); col. 5 lines 18–19 (claim 2 names potassium hydroxide) | USPTO: US patent text is typically not under copyright |
| 22 | M. Jafeld, S. Schaflein, N. Steier, A. Dickmann, S. Franke, A. Rubo, M. Sauer and E. Gail, [US 8,641,997 B2](https://patentimages.storage.googleapis.com/pdfs/US8641997.pdf), *Process for producing shaped articles of inorganic cyanides and products obtainable by the process*, CyPlus GmbH, filed 26 August 2008 (from PCT/EP01/00757 of 24 January 2001), granted 4 February 2014 | col. 1 lines 27–53 (commercial shapes; the neutralisation route and its control problems; cake moisture and drying targets); col. 3 lines 8–55 (phase separation 20–80 °C, rotary filter 4–15 % and centrifuge 2–10 % water, 0.1–1 wt% retained hydroxide, compaction force and the liquor drained back); col. 5 lines 14–22 and the Table, run 2.1 (Example 2: a potassium cyanide crystallisate of 88–90 % KCN, 0.3–0.6 % KOH, 8–10 % water, briquetted to 97–99 % KCN, 0.2–0.6 % KOH, 0.2–2 % water); col. 6 lines 20–22 (Example 4, centrifuge material) | USPTO: US patent text is typically not under copyright. **Its granted claims cover the sodium salt only**; the potassium material is in the description and examples |
| 23 | W. R. Jenks and O. W. Shannon, [US 3,615,176](https://patentimages.storage.googleapis.com/pdfs/US3615176.pdf), *Sodium cyanide process and briquets formed therefrom*, E. I. du Pont de Nemours and Company, filed 28 April 1969, patented 26 October 1971 | col. 2 lines ~2–45 (rotary drum dryer-filter, hood air 250–450 °C, pneumatic adiabatic drying 275–400 °C from about 3 % to below 0.05 % water, product at 175–250 °C, roll compaction 125–225 °C and 5,000–15,000 psi); col. 3 lines ~50–71 (the closed recirculating drying-air loop, its scrubber-condenser at 50–60 °C, and the 99 % minimum assay); col. 5 lines 57–61 (potassium cyanide granules and briquettes can be made by the same process, by occasionally running it with potassium cyanide crystals) | USPTO: US patent text is typically not under copyright. Claims are sodium-only |
| 24 | J. T. Day, C. Odum and M. Reynolds, [US 6,162,263](https://patentimages.storage.googleapis.com/pdfs/US6162263.pdf), *Method for producing and shipping metal cyanide salts*, Mining Services International, filed 4 August 1998, granted 19 December 2000 | col. 3 lines ~33–48 (crystallisation 30–70 °C, preferably 50–60 °C; wet cake 75–98 wt% cyanide, 4–24 wt% water, 1–5 wt% hydroxide); col. 8 lines 53–56 and col. 9 line 33 (claims 8 and 18 name potassium cyanide). Its five worked examples are sodium and bench scale | USPTO: US patent text is typically not under copyright |
| 25 | W. Schütte, J. Alt, G. Becker-Balfanz, M. Sauer, H. von Hippel, W. Feller and J. Lorosch, [US 5,958,588](https://patentimages.storage.googleapis.com/pdfs/US5958588.pdf), *Process for preparing alkali metal cyanide and alkaline earth metal cyanide granules…*, Degussa-Hüls AG, filed 5 February 1998, granted 28 September 1999 | col. 11 lines 16–35 (Example 3: potassium cyanide granules from 40 wt% caustic potash and BMA hydrogen cyanide gas, bed at 107 °C, 10 m³/h circulating gas at 150 °C, HCN/KOH 1.08, product analysis and bulk density); the general ranges for the fluidised-bed route | USPTO: US patent text is typically not under copyright |
| 26 | European Commission, JRC/IPTS, European IPPC Bureau, *Reference Document on Best Available Techniques for the Production of Speciality Inorganic Chemicals*, adopted edition August 2007, 348 pp.; chapter 6.5 *Cyanides*, printed pp. 257–290. The JRC server was unavailable, so the file was read from a [web.archive.org copy](https://web.archive.org/web/2019id_/https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/sic_bref_0907.pdf) of `eippcb.jrc.ec.europa.eu` (PDF page = printed page + 30) | §6.5.1 pp. 257–259 (product forms, stabilisation with excess alkali, impurities, liquid and solid specifications); §6.5.1.4 pp. 259–260 and Table 6.33 (European sites and their products, site sizes, world and European volumes); §6.5.2.1 p. 261 (the two process types; the melting process not used industrially in Europe); §6.5.2.3 p. 263 (raw materials, HCN kept moving at about 5 °C, caustic tanks, no auxiliary chemicals); §6.5.2.4 p. 263 (0.2–3 % excess alkali, yield above 98 % on HCN, crystallisation below 100 °C under reduced pressure, the 47 % KCN solution from 50 % KOH, the 460 kJ/mol statement); §§6.5.2.5–6.5.2.9 p. 264 (filtration to 2–15 % water, filtrate returned, drying at about 300 °C in a closed CO₂-free loop to 0.5 % moisture, the NaOH and H₂SO₄ scrubbers, compaction, granulation, sieving, briquetting); §6.5.3.1 p. 266 and Table 6.34 (raw material per tonne of each salt); §6.5.3.2 p. 267 (steam and electricity); §6.5.3.4 p. 267 and Table 6.35 (air emissions); §6.5.3.4 p. 268 (where the scrubber liquors go); §6.5.3.5 p. 269 and Table 6.36 (condensate routing, scrubber and incineration efficiencies, discharge to the treatment plant); §6.5.4.1 p. 270 (the scrubber liquor circuit and its reconditioning into the neutralisation) | **CC BY 4.0**: the Commission's [legal notice](https://commission.europa.eu/legal-notice_en) puts EU-owned content under CC BY 4.0 by Decision 2011/833/EU, with attribution and third-party content excluded. The chapter itself is credited to the CEFIC cyanide sector group (2004) and in places to Ullmann; the figures used here are the CEFIC-sourced ones, restated, and nothing from the Ullmann-credited passages is used |
| 27 | Krajský úřad Středočeského kraje, integrated permit for *Lučební závody Draslovka a.s. Kolín – výroba kyanovodíku a alkalických kyanidů*, decision č. j. 19387/2007/KUSK OŽP/Tr of 4 October 2007, as amended: the [10th change](https://ippc.mzp.cz/ippc/ippc.nsf/xsp/.ibmmodres/domino/OpenAttachment/ippc/ippc.nsf/1CD3E75D55CBCDA9C1258257003A6E4B/Files/rozhodnuti_o_10._zmene_ip_-_lucebni_zavody_draslovka_a.s._hcn.doc) of 28 February 2018 and the [11th change](https://ippc.mzp.cz/ippc/ippc.nsf/xsp/.ibmmodres/domino/OpenAttachment/ippc/ippc.nsf/308550434B82D89BC125866B002AF0C5/Files/rozhodnuti_o_11._zmene_ip_-_lucebni_zavody_draslovka_a.s._kolin.pdf) of 5 January 2021, from the Czech IPPC register | 10th change, operative part point 4: the alkali cyanide plant in building SO 02 makes the salts *kyanid draselný, kyanid sodný*, with the operations raw-material and charge preparation, neutralisation, concentration, centrifuging, drying, finalisation and scrubbing of residual cyanides from the off-gases; design capacity raised from 17,000 to 23,000 t/a; the reasoning describes the plant as standard batch equipment. 11th change, operative part points 1 and 5: capacity 29,000 t/a "expressed as 98 % cyanide", part shipped as about a 30 % aqueous solution, and a trigger at 850,000 m³/a of site discharge to the Elbe | A decision of a Czech authority is an *úřední dílo* under §3(a) of Act No. 121/2000 Sb. and is outside copyright altogether; only facts are restated here in any case. **Disclosure:** the register site itself carries a CC BY-NC-ND 3.0 CZ footer, which would not permit republication, so nothing is reproduced from it and no figure from the non-decision documents filed in that register (annual reports, EIA documentation) is used on this page |
| 28 | 40 CFR part 63 subpart YY, §63.1103(g), [eCFR](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-63/subpart-YY), issue of 29 December 2026 | §63.1103(g)(2) definitions: *cyanide chemicals product* covers potassium cyanide; the sodium cyanide process unit runs from the reaction of refined hydrogen cyanide with the hydroxide to the shipping of the solid, and "in situations where potassium hydroxide is substituted for sodium hydroxide to produce potassium cyanide, the process unit is still considered a sodium cyanide process unit"; the dry end begins where water is removed, usually in the drum filter | US Government work, public domain |

**Patent line numbers** on this page are counted from the top of the printed column in the scan,
against the numbered scale in the gutter; where the count could be a line or two out it is marked
with a tilde. Column and example locations are exact.

**Not read, and why.** Ullmann's *Cyano Compounds, Inorganic* and Kirk-Othmer (licensed, named in
the issue as leads only; where (19) and (26) credit them for a statement, only the EPA's or the
Commission's own wording of the fact is restated); ECHA's registration and classification pages
(the site refuses the fetcher); the NIOSH Pocket Guide pages (403 to the fetcher; the IDLH values
are taken from (11) and (2) instead); the EEA Industrial Emissions Portal and the Czech IRZ
release register (HTTP 503 and 504 throughout this run), so no reported cyanide release for any
named site is used; the modern CyPlus crystallisation patents **US 11,053,131 B2** and
**US 11,905,179** (Google Patents, Justia and FreePatentsOnline all refused, and the USPTO copies
are image-only scans that could not be read here — US patent text, so worth a later attempt);
**EP 4 536 590 A1** (CyPlus, 2025), **WO 2025/228598 A1** and **CN 119530822 A** (a 2025 Chinese
application said by its title to be a high-purity potassium cyanide production method), found as
index entries only and not opened — EP, WO and CN texts carry no open licence, so only restated
facts could ever be taken from them; the Czech EIA documentation and annual compliance reports
filed in the register of (27), which hold per-tonne consumption and measured vent figures but are
not themselves administrative decisions, so their licence is unsettled and nothing from them is
used here; and any **permit or company statement for the Wesseling site**, which was searched for
and not found.
