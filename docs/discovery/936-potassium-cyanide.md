# Solid potassium cyanide by neutralisation of hydrogen cyanide with caustic potash

[Issue #936](https://github.com/ChemE-as-Code/process-library/issues/936) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: take solid potassium cyanide (KCN, CAS 151-50-8) as the reference product of the
inorganic cyano compounds class, made by neutralising refined hydrogen cyanide with potassium
hydroxide solution and working the liquor up to a dry solid.** It is the one member of the class
that the library neither covers nor has a brief for, that has a traded form of its own, and whose
two feeds are already library entries (`hydrogen-cyanide-1`, `potassium-hydroxide-1`).

**The route at the one plant this brief can name is not evidence.** EPA's Chemical Data Reporting
names a single US manufacturing site for potassium cyanide (1); CDR never reports a manufacturing
route, so the route selected here rests on the stoichiometry and on the library's own sodium
cyanide design, not on a sourced plant description. **No patent or plant description of a
potassium cyanide process was read in this run** — see
[what is still missing](#what-is-still-missing).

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
| **HCN + KOH solution, evaporative crystallisation, drying to a solid** | **OPEN.** The only named plant, Univertical (45.5 t in 2023), reports no route (1) | None. The stoichiometry is this page's; the unit sequence is transferred from the library's own `sodium-cyanide-1`, which took it from Du Pont's US 4,847,062 A for the **sodium** salt (10) | **Selected**, as the only route whose two feeds are library entries |
| HCN + KOH solution, sold as a solution | **OPEN** | The traded form exists: UN 3413 *Potassium cyanide solution*, class 6.1, PG I (6). Its strength is not fixed by that entry | Variant. It removes the evaporation, the dryer and the solids handling, and moves the water to the customer |
| Absorption of raw HCN converter gas in alkali, without refining the HCN | **OPEN for potassium** | For sodium, this library's `sodium-cyanide-1` records (from US 4,847,062 A) that the carbon dioxide and formate of the converter gas then appear in the product as carbonate and formate, and that an electrolyte model is needed (10) | Not selected: it puts carbonate in the product and needs a model the library does not have |
| Alkali carbonate + carbon + nitrogen or heated air, in a rotating reaction drum | **OPEN**: no capacity in the document | US 1,699,362 (1929) describes a continuous two-stage apparatus for alkali metal cyanides from an alkali carbonate, coke and finely divided iron, with nitrogen-bearing gas at 1000–1500 °C or air at 500–1000 °C, carbon monoxide burnt to preheat the air, and a second, externally heated nitrogen-fed drum (3, p. 1, lines 1–55; p. 2, lines 1–55) | Historical. Not selected |
| Melt routes (Castner, cyanamide, blood) | **OPEN** | None read. The issue's own cross-reference calls them historical (9) | Not selected |
| Metathesis from another cyanide salt | **OPEN** | None found | Not selected |

**Why the selected route.** It is the only one for which this library already holds both feeds
(`hydrogen-cyanide-1` delivers 99.5 wt% liquid HCN, `potassium-hydroxide-1` proposes 50 wt% KOH),
and the only one whose unit sequence can be transferred from a sibling entry rather than invented.
**That is an argument from the library's own state, not evidence that industry uses it for the
potassium salt. It must not be read as a sourced route.**

## Proposed basis and battery limits

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of solid potassium cyanide: 98.0 wt% KCN, 1.0 wt% free KOH, 1.0 wt% water | **ASSUMED**, taken from the library's own `sodium-cyanide-1` product basis (10). No open grade specification was found (1) |
| Form | Dry solid, compacted. Both "large crystals" and "other solid" are reported by US sites (1); which is produced is **OPEN** | Open |
| Capacity | 1,000 t/a over 8,000 h/a, so 125 kg/h | **ASSUMED.** It is about 1.7 times the whole US supply of 2023 (573.1 t) and 22 times the one US plant's reported volume *(calculated from (1))*. No plant capacity is sourced |
| Hydrogen cyanide | Liquid, 99.5 wt%, stabilised with phosphoric acid, at 283 K, as `hydrogen-cyanide-1` delivers it (10) | Sourced in the library; the fate of the stabiliser in an alkaline liquor is **OPEN** |
| Potassium hydroxide | 50 wt% solution, as `potassium-hydroxide-1` proposes (10) | Sourced in the library |
| Free alkali kept in the liquor | 1 wt% in the product as a stand-in. Alkaline conditions suppress hydrogen cyanide evolution — a draft ATSDR profile puts the pK_a at 9.2 and describes solutions above pH 12 as practical for preventing significant outgassing (7, ch. 4 §4.2) | **ASSUMED** quantity. No official source for the free-alkali content of a solid product was found |
| Operating hours | 8,000 h/a | **ASSUMED** |
| Region | Generic | **ASSUMED** |

**Inside:** hydrogen cyanide receipt, neutralisation with cooling, evaporation and crystallisation,
centrifuging with mother-liquor recycle, drying, compaction and packing, vent collection and
alkaline scrubbing, condensate collection.

**Outside:** production of hydrogen cyanide and of potassium hydroxide, treatment of the
condensate and of spent scrubber liquor (both go to `cyanide-detoxification-1`), the plating or
gold-recovery customer, and any potassium gold cyanide or other derivative made from the product.

```text
 HCN 99.5 wt% (liquid, 283 K)        KOH 50 wt%
            │                             │
            ▼                             ▼
      ┌──────────────────────────────────────┐   vent (HCN traces)
      │ 1 Neutraliser, cooled recycle loop   ├───────────┐
      └──────────────────┬───────────────────┘           │
                         │ KCN liquor + free KOH         │
                         ▼                               ▼
      ┌──────────────────────────────────┐        ┌──────────────┐
      │ 2 Vacuum evaporator/crystalliser ├─vapour►│ 4 Condenser  │
      └──────────────────┬───────────────┘        └──────┬───────┘
              slurry     │        ▲ mother liquor        │ condensate
                         ▼        │                      ▼
      ┌──────────────────────────┴───────┐        ┌──────────────────────────┐
      │ 3 Centrifuge                      ├──────►│ 6 Alkaline vent scrubber │
      └──────────────────┬────────────────┘  vent └──────┬──────────┬────────┘
                         │ wet cake                      │ vent     │ spent liquor
                         ▼                               ▼          ▼
      ┌───────────────────────────┐              to atmosphere   to cyanide
      │ 5 Dryer and compactor     ├──► product                   detoxification
      └───────────────────────────┘    (drums)
```

This block outline is our own arrangement, not a copy of any flowsheet. Every stage, temperature
and pressure of it is **OPEN**: no source read here fixes the evaporator pressure, the
crystallisation temperature, the dryer type or the drying gas.

## Mass balance per tonne of product

### Reaction and molar masses

HCN + KOH → KCN + H2O

Molar masses from the MIT-licensed `chemicals` package, version 1.5.2 (4): HCN 27.0253,
KOH 56.1056, KCN 65.1157, H2O 18.0153 g/mol; atomic masses C 12.0107, H 1.00794, N 14.0067,
O 15.9994, K 39.0983.

### Screening case

Per 1 t of product with 980 kg of KCN: 980 / 65.1157 = **15.0501 kmol** of KCN *(calculated)*,
so 15.0501 kmol each of HCN and KOH react and 15.0501 kmol of water forms. The feed hydrogen
cyanide carries 0.5 wt% of other matter, counted here as water (**ASSUMED**), and 0.1 % of the
hydrogen cyanide fed is **ASSUMED** to reach the vent scrubber rather than the liquor. The
potassium hydroxide fed is the 844.40 kg that react plus the 10 kg of free alkali that leaves in
the product, delivered as a 50 wt% solution.

| Per t of product | Calculation | kg | C, kg | H, kg | N, kg | O, kg | K, kg |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Hydrogen cyanide (as HCN) | 15.0501 × 27.0253 / 0.999 | 407.14 | 180.944 | 15.185 | 211.014 | 0.000 | 0.000 |
| Water with the hydrogen cyanide | 407.14 × 0.005 / 0.995 | 2.05 | 0.000 | 0.229 | 0.000 | 1.817 | 0.000 |
| Potassium hydroxide (as KOH) | 844.40 + 10 | 854.40 | 0.000 | 15.349 | 0.000 | 243.645 | 595.403 |
| Water with the 50 wt% solution | 854.40 × (1 − 0.50)/0.50 | 854.40 | 0.000 | 95.605 | 0.000 | 758.790 | 0.000 |
| **In** | | **2,117.98** | **180.944** | **126.369** | **211.014** | **1,004.252** | **595.403** |
| KCN in the product | 15.0501 × 65.1157 | 980.00 | 180.763 | 0.000 | 210.803 | 0.000 | 588.435 |
| Free KOH in the product | 1.0 wt% of 1 t | 10.00 | 0.000 | 0.180 | 0.000 | 2.852 | 6.969 |
| Water in the product | 1.0 wt% of 1 t | 10.00 | 0.000 | 1.119 | 0.000 | 8.881 | 0.000 |
| Water evaporated, to condensate | 854.40 + 2.05 + 271.13 − 10 | 1,117.58 | 0.000 | 125.055 | 0.000 | 992.519 | 0.000 |
| Hydrogen cyanide to the vent scrubber | 407.14 × 0.001 | 0.41 | 0.181 | 0.015 | 0.211 | 0.000 | 0.000 |
| **Out** | | **2,117.98** | **180.944** | **126.369** | **211.014** | **1,004.252** | **595.403** |

**Residual: below 0.01 kg/t in total and for C, H, N, O and K** (the script prints −0.0015 kg from
the rounding of the molar masses). The requirement in the plan is 0.5 kg/t.

**This closes by construction**, because the evaporated water is obtained by difference and the
feeds follow from the stoichiometry; the element columns check the arithmetic, not a plant. No
independent check is available: no measured consumption figure for a potassium cyanide plant was
found (**OPEN**). The internal comparison that can be made is with `sodium-cyanide-1`: that entry
needs 0.5514 kg of HCN per kg of NaCN against 0.4150 kg per kg of KCN here (*calculated* from the
molar masses), the difference being only the heavier cation.

### Streams the table does not show

| Stream | Amount per t of product | Basis |
| --- | ---: | --- |
| 50 wt% potassium hydroxide solution as delivered | 1,708.8 kg | *calculated*, 854.40 / 0.50 |
| Hydrogen cyanide stream as delivered (99.5 wt%) | 409.2 kg | *calculated*, 407.14 / 0.995 |
| Condensate to cyanide destruction | 1,117.6 kg | from the table. Its cyanide content is **OPEN** |
| Potassium hydroxide for the vent scrubber | **OPEN** | Depends on the vent flow, which is not sized here |
| Phosphoric acid entering with the stabilised HCN | **OPEN** | `hydrogen-cyanide-1` doses "about" a stabiliser level that this brief does not quantify |

### Sensitivity

Every input varied here is **ASSUMED** in the base case. All values *calculated* with the same
script.

| Case | HCN fed, kg | KOH fed, kg | KOH solution, kg | Water evaporated, kg | HCN to the scrubber, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base: 98.0/1.0/1.0 product, 50 wt% KOH, 0.1 % slip | 407.14 | 854.40 | 1,708.8 | 1,117.6 | 0.41 |
| Product 99.0 wt% KCN, 0.5 % KOH, 0.5 % water | 411.30 | 858.01 | 1,716.0 | 1,129.0 | 0.41 |
| Product 96.0 wt% KCN, 2 % KOH, 2 % water | 398.83 | 847.16 | 1,694.3 | 1,094.8 | 0.40 |
| Potash at 45 wt% | 407.14 | 854.40 | 1,898.7 | 1,307.4 | 0.41 |
| Potash at 32 wt% (membrane cell liquor, no evaporation upstream) | 407.14 | 854.40 | 2,670.0 | 2,078.8 | 0.41 |
| Hydrogen cyanide slip 1 % | 410.84 | 854.40 | 1,708.8 | 1,117.6 | 4.11 |
| No slip | 406.73 | 854.40 | 1,708.8 | 1,117.6 | 0.00 |

**The caustic strength is the choice that matters.** Taking the 32 wt% cell liquor instead of the
50 wt% product of `potassium-hydroxide-1` raises the water to evaporate by 86 % *(calculated,
2,078.8 against 1,117.6 kg)*; where that evaporation is cheapest — in the potash plant or here —
is **OPEN**. The product grade moves the feeds by about 1 %, and the vent slip is negligible in
mass but not in hazard.

## Energy

Nothing here is a plant figure. Both items below are order-of-magnitude checks.

- **Heat of neutralisation: about 1.65 GJ per t of product** *(calculated)*. With the
  formation enthalpies of `chemicals` 1.5.2 (4) for HCN(g) +135.14, KOH(s) −424.72, KCN(s)
  −113.47 and H2O(l) −285.83 kJ/mol, the reaction HCN(g) + KOH(s) → KCN(s) + H2O(l) releases
  109.72 kJ/mol, and 15.0501 kmol/t gives 1.651 GJ/t. **The states are wrong for this plant**: the
  feeds are liquid hydrogen cyanide and a 50 wt% solution, and the product leaves in solution.
  The enthalpies of solution, dilution and vaporisation are **OPEN**, so the real duty may differ
  by a large fraction of this value. It is quoted only to show that the neutraliser needs cooling.
- **Heat to evaporate the water: at least 2.61 GJ per t of product** *(calculated)*. 1,117.58 kg
  of water at the saturated enthalpy of vaporisation of 2,333.03 kJ/kg, computed from the IAPWS-95
  formulation with the `iapws` package 1.5.5 at 343.15 K and 31.2 kPa (5). 343.15 K is an
  **ASSUMED** evaporator temperature. This is the vapour duty of a single effect with no boiling
  point elevation, no sensible heating of the liquor and no heat recovery; the steam demand is
  this figure divided by the number of effects and by the exchanger efficiency, plus the sensible
  and crystallisation duties, and it must be summed on the boiler's heat, not on the delivered
  latent heat. **Steam per tonne is OPEN.**
- **Drying, compaction, vacuum and pumping power: OPEN.** The boiling point elevation of
  concentrated potassium cyanide liquor, and its solubility against temperature — which decide
  whether the solid is won by evaporation, by cooling or by drying the whole liquor — are
  **OPEN**. No openly licensed solubility curve for potassium cyanide was obtained in this run.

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
  cyanide datasheet, hazards section, values credited there to EPA 1998). **This plant mixes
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
  and hydrogen cyanide P063 (18, §261.33(e)). A cyanide-bearing waste that can generate toxic gases
  between pH 2 and 12.5 is reactive, waste number D003 (18, §261.23). The condensate and the spent
  scrubber liquor of this plant fall to be assessed on that criterion; **this brief does not do so**.
- **Not covered at all here:** fire and explosion of the hydrogen cyanide feed, the dust of the
  dried product, cyanogen formation, hydrolysis to formate and ammonia in a hot liquor, personal
  protection, antidotes, detection, containment and bund sizing, emergency scrubbing capacity,
  worker exposure during drying and packing, and the occupational and environmental limits of any
  region other than the US and the EU.

## Library links

Checked against `processes/`, `coverage.yaml` and `lci/open/` on 29 December 2026 (10). No process
or coverage entry for potassium cyanide exists.

| Entry | Relation | Quantity |
| --- | --- | --- |
| `hydrogen-cyanide-1` | Feed, as delivered: liquid, 99.5 wt%, 283 K, phosphoric-acid stabilised | 0.407 t of HCN per t of product. At the capacity **ASSUMED** here that is 51 kg/h, about 1.5 % of that plant's 3.45 t/h *(calculated)* |
| `potassium-hydroxide-1` | Feed: 50 wt% potassium hydroxide, the state that entry proposes | 0.854 t of KOH, i.e. 1.709 t of 50 wt% solution, per t of product |
| `chlor-alkali-1` | **Not the right alkali.** It delivers sodium hydroxide; sodium in the liquor would end in the product. It is the supplier only if the vent scrubber is run on caustic soda and its liquor is not recycled to the process | Scrubber demand **OPEN** |
| `potassium-chloride-1` | Upstream of `potassium-hydroxide-1`, not a direct feed | — |
| `cyanide-detoxification-1` | Outlet: the evaporator condensate and the spent scrubber liquor. That brief proposes peroxide oxidation of a dilute HCN stream from `hydrogen-cyanide-1` and warns that a molecular balance gives no free, WAD or total cyanide assay | 1.118 t of condensate per t of product; its cyanide load is **OPEN** |
| `sodium-cyanide-1` | The template: the same neutralisation, evaporative crystallisation, drying and briquetting sequence for the sodium salt, at 6.25 t/h | Its HCN demand is 0.551 t per t of NaCN *(calculated from the molar masses)* |
| `alkali-cyanates-1` | Neighbour, not a link. Cyanate is the oxidation product of cyanide and a likely impurity; that entry makes it from urea and carbonate instead | — |
| `cyanocobalamin-1`, `malononitrile-1`, `dl-methionine-1`, `methyl-methacrylate-1`, `isophorone-diamine-1` | Cyanide and HCN consumers in the library. **None of them buys the potassium salt**, so this product has no internal customer yet | — |

## What is still missing

**For Tier 1** (a sourced route, basis and mass balance):

1. A description of an operating potassium cyanide plant, or a patent example for the potassium
   salt, with feed states, neutralisation conditions, free alkali, evaporator conditions, cake
   moisture, drying and product form. **No such document was read in this run.**
2. A published grade: purity, free alkali, water, carbonate, chloride and heavy metals, with the
   use it serves (plating or precious-metal recovery).
3. Whether the product is crystallised and dried or the liquor is dried whole — which needs the
   solubility of potassium cyanide against temperature from an openly licensed source.
4. A capacity from a real plant, and who makes the material imported into the US.
5. The cyanide content of the condensate and of the vent, and the scrubber duty.
6. Steam, power and cooling demand, and whether evaporation is single or multiple effect.
7. The fate of the phosphoric acid stabiliser that comes with `hydrogen-cyanide-1`'s product.
8. Whether a solution product (UN 3413) is the better reference case for this library.

**For Tier 2** (flowsheet and simulation):

1. An electrolyte model for the KCN–KOH–water system: solubility, boiling point elevation,
   activity of the cyanide ion and the hydrogen cyanide partial pressure above the liquor.
2. Heats of solution, dilution and crystallisation, to replace the solid-state estimate above.
3. Hydrolysis and carbonate uptake rates, which set the formate, ammonia and carbonate in the
   product.
4. Dryer and compactor models, dust handling, and the vent collection system.
5. A hazard study of mixing hydrogen cyanide with strong alkali, of loss of cooling and of acid
   ingress, and the design of the emergency scrubber.
6. Treatment specification for the condensate, agreed with `cyanide-detoxification-1`.

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. Everything
was read on 29 December 2026. No encyclopedia (Ullmann, Kirk-Othmer) was read or used.

| No. | Source | Sections read | Reuse |
| --- | --- | --- | --- |
| 1 | US EPA, 2024 Chemical Data Reporting public database, [CSV package](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip) ([file list](https://www.epa.gov/chemical-data-reporting/access-cdr-data)) | Rows with chemical id 151-50-8, 143-33-9 and 74-90-8 of *Nationally Aggregated Production Volumes*, *Manufacture-Import Information* and *Industrial Processing and Use Information* | US Government work, no copyright asserted |
| 2 | US EPA National Response Team, [Quick Reference Guide: Cyanide Salts](https://nrt.response.epa.gov/sites/2/files/NRT%20WMD%20CHEM%20Cyanide%20Salts%20QRG%20FINAL%202017%2002%2017.pdf), February 2017 | p. 1, agent characteristics and exposure guidelines; p. 3, decontamination and waste management | US Government work, public domain |
| 3 | H. B. Kipper, [US 1,699,362](https://patentimages.storage.googleapis.com/b7/d4/a7/b28f743fff7b50/US1699362.pdf), *Alkali metal cyanide process and apparatus*, granted 15 January 1929 | Specification pp. 1–2 (the first two text columns) | USPTO: US patent text is typically not under copyright |
| 4 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, MIT licence, queried 29 December 2026 | Molar and atomic masses; `Hfs` for KCN and KOH, `Hfl` for water, `Hfg` for HCN | MIT licence |
| 5 | J. J. Gómez Romera and contributors, [`iapws`](https://github.com/jjgomera/iapws) 1.5.5 (GPL-3.0), implementing the IAPWS-95 formulation for the thermodynamic properties of ordinary water substance | Saturated liquid and vapour enthalpy at 343.15 K | The package is open source; the value is a single computed number |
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
| 18 | 40 CFR 261.33(e) and 261.23, [eCFR](https://www.ecfr.gov/current/title-40/section-261.33), issue of 23 December 2026 | P098, P106, P063 and P030 entries; the reactivity criterion and waste number D003 | US Government work, public domain |

**Not read, and why.** Ullmann's *Cyano Compounds, Inorganic* and Kirk-Othmer (licensed, named in
the issue as leads only); ECHA's registration and classification pages (the site refuses the
fetcher); the NIOSH Pocket Guide pages (403 to the fetcher; the IDLH values are taken from (11)
and (2) instead); **any patent or plant document describing the manufacture of potassium cyanide**
— the search for these was not completed in this run, which is why every process condition in this
brief is marked OPEN.
