# Calcium sulfate: alpha-hemihydrate plaster from natural gypsum

Discovery brief for [#1293](https://github.com/ChemE-as-Code/process-library/issues/1293) · P3 ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

Calcium sulfate is a family of products. This brief selects one: **alpha-hemihydrate plaster
(α-CaSO₄·0.5H₂O), made by steaming lumps of natural gypsum in an autoclave, then drying and
grinding them**.

The route is used commercially: a 2022 Oklahoma permit memorandum describes a plant that runs it
[1]. The brief is unreviewed, its maturity is not assessed and no process ID is reserved.
**ASSUMED** marks a screening choice, **OPEN** a missing fact and *calculated* a result worked out
here. Numbers in square brackets refer to the [source register](#source-register).

## Which calcium sulfate product?

| Product | Decision | Reason |
| --- | --- | --- |
| **Alpha-hemihydrate, high-strength plaster** | **Selected** | A saleable powder with its own route. No entry or brief covers it |
| Beta-hemihydrate, kettle stucco | Not selected | Already an intermediate gate in the [gypsum and plasterboard brief](1125-gypsum-plasterboard.md) and the open activity `plaster-gypsum` |
| Ground anhydrite, filler or screed binder | Not selected | Quarried anhydrite has an open activity, and `hydrogen-fluoride-1` already makes synthetic anhydrite. Upgrading it is mostly grinding |
| Ground gypsum for cement or soil | Not selected | Crushing only. `gypsum-natural` covers it |

**Boundary with #1125.** That brief makes stucco in a dry kettle and carries it through to
paper-faced board. This one covers no kettle, slurry mixing, paper or board. Both use the same
rock assay, so the two hemihydrates can be compared directly.

**Alpha or beta?** They have the same formula and differ in crystal shape. Alpha crystals are
larger and squat, so a pourable paste needs about 30–40 g of water per 100 g, against 75–90 g for
beta [2, col. 1–2]. Less water gives a denser, stronger cast. Uses include moulding, casting,
dental and pattern plasters and self-levelling floors [2, col. 2].

## Product specification

| Item | Screening value | Basis |
| --- | --- | --- |
| Composition | 97.3 wt% hemihydrate, 2.7 wt% inert minerals | *Calculated* from the rock assay below |
| Water demand (normal consistency) | At most 42 mL per 100 g | Specification quoted in [3, col. 3] |
| Fineness | Finer than 325 mesh after screening | [1, p. 4] |
| Free water | Zero | **ASSUMED**. Real limit **OPEN** |
| Strength of a cast | **OPEN** | One commercial gypsum cement states 31–35 parts water per 100 and 6,000 psi dry [4, p. 1], but its sheet does not name the crystal form |

**Functional unit:** 1,000 kg of unblended powder in the plant's storage silo. Blending with
additives and bagging come after this gate.

## Feed

Natural rock is the base case, because the documented plant uses it and the lump route needs
pieces of at least about 13 mm [3, col. 1].

| Property | Base case | Basis |
| --- | --- | --- |
| Purity, dry | 97.7 wt% CaSO₄·2H₂O, the rest inert | **ASSUMED**, as in #1125. One patent rock was 97.7% pure "as calcium sulfate" [3, col. 4] |
| Free moisture, delivered | 2.0 wt%, wet basis | **ASSUMED** |
| Free moisture after washing and draining | 5.0 wt%, wet basis | **ASSUMED** |
| Lump size | About 16–41 mm | [3, col. 3] |

**By-product gypsum needs a different route.** FGD (flue-gas desulfurisation) gypsum is a fine,
wet solid that cannot be steamed as lumps. A 1996 patent says the conditions for natural gypsum do
not work for FGD waste, and that commercial alpha plaster from it had not yet succeeded
[2, col. 2]. It proposes a slurry route instead: atmospheric pressure, above 80 °C, pH 3–6
and a polyhydric alcohol as stabiliser [2, abstract]. Whether FGD-based alpha plants run today is
**OPEN**.

## Route and boundary

| Step | What happens | Evidence |
| --- | --- | --- |
| 1. Screen and wash | Remove fines, wash the lumps | [1, p. 4] |
| 2. Autoclave | Saturated steam on a basket of lumps: about 2 h at 14 psig, then 1 h at 24 psig (*calculated* 120 and 130 °C) | Cycle [3, col. 3], baskets [1, p. 8] |
| 3. Dry | Pan dryers with electrically heated oil. Must be quick, so the hot product does not take water back up | [1, p. 4]; [3, col. 6] |
| 4. Grind and re-dry | Roll crusher, hammer mill, impact mill, then heated tubular dryers | [1, p. 4] |
| 5. Screen and store | Oversize returns to the impact mill, product goes to silos | [1, p. 4] |

The permit calls the details of its steam treatment a trade secret [1, p. 2]. The cycle in step 2
is therefore the patent's, not the plant's.

**Crystal habit modifier.** The base case uses none, because the patent reaches 41.5 mL per 100 g
from massive rock without one [3, col. 3]. Rock with large selenite crystals needs one. In the
patent's Example 3, 40 US gal of solution at 3.2% succinic anhydride and 0.5% potassium sulfate
treat a batch that we take as 2.5 short tons. That gives about 2.6 kg succinic anhydride, 0.4 kg
potassium sulfate and 80 kg water per tonne of product (*calculated* at 1 kg/L).

| Gate | Included | Outside |
| --- | --- | --- |
| **Feed** | Receipt, screening, washing | Quarrying, primary crushing, inbound transport |
| **Conversion** | Autoclaves, steam boiler, drains and vents | Gas and electricity supply |
| **Finishing** | Drying, grinding, screening, dust filters, silo | Blending, bagging, delivery, use |
| **Purchased** | Sized rock, natural gas, electricity, water, modifier if used | |
| **Co-product** | Undersize rock, sent to ground gypsum or a beta kettle (**ASSUMED**) | Its further processing |
| **Waste and emissions** | Autoclave drain, wash water, vented steam, dryer vapour, boiler flue gas, filtered dust | Off-site wastewater treatment |

Undersize matters: the patent says that only a small part of the crusher output suits the lump
route [3, col. 2]. The fraction rejected is **OPEN**, so the balance starts from usable lumps.

## Screening balance

CaSO₄·2H₂O → CaSO₄·0.5H₂O + 1.5 H₂O(l)

Molar masses are 172.164, 145.142 and 18.015 kg/kmol, consistent with `chemicals/chemicals.yaml`.
Conversion is complete and no solids are lost (both **ASSUMED**). Per 1,000 kg of product:

- **Chemically bound water released per kg of dry rock:** 0.977 × 1.5 × 18.015 / 172.164 = 0.15335 kg.
- **Dry rock:** 1,000 / (1 − 0.15335) = 1,181.1 kg, of which 1,154.0 kg is dihydrate and 27.2 kg inert.
- **Chemically bound water released:** 1,181.1 × 0.15335 = **181.1 kg**.
- **Product:** 1,154.0 − 181.1 = 972.8 kg hemihydrate, plus 27.2 kg inert = 1,000 kg.
- **Rock as delivered:** 1,181.1 / 0.98 = **1,205.2 kg**, with 24.1 kg free water.
- **Free water after washing:** 1,181.1 × 0.05 / 0.95 = 62.2 kg, so washing adds 38.1 kg.
- **Water left on the lumps for the dryer:** 10 wt% **ASSUMED**, so 1,000 × 0.10 / 0.90 = 111.1 kg.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Rock as delivered | 1,205.2 | Alpha-hemihydrate plaster | 1,000.0 |
| Wash water kept on the lumps | 38.1 | Water evaporated in the dryers | 111.1 |
| Autoclave steam (next section) | 191.4 | Autoclave drain and vented steam | 323.6 |
| **Total** | **1,434.7** | **Total** | **1,434.7** |

The drain row is found by difference: 62.2 + 181.1 + 191.4 − 111.1 = 323.6 kg. Wash water that
drains straight off is not counted, and its amount is **OPEN**.

**Check against the plant.** The permit rates the line at 12 short tons/h up to the autoclaves and
10 short tons/h after them [1, pp. 8–9], a ratio of 1.200. This balance gives 1.205. The agreement
supports the stoichiometry. It does not prove the yield, because these are rated values.

## Energy

### Why alpha needs less reaction heat than beta

In a kettle the bound water leaves as vapour. In saturated steam it leaves as liquid. The formation
enthalpies in [5, Table I], with −285.8 kJ/mol for liquid water, give:

- **Water as vapour:** −1,578 − 1.5 × 242 + 2,024 = 83 kJ/mol, or 556 MJ/t product.
- **Water as liquid:** −1,578 − 1.5 × 285.8 + 2,024 = 17.3 kJ/mol, or **116 MJ/t product**.

The saving is real only for water that drains away. Water carried to the dryer must still be
evaporated. The source does not separate alpha from beta, and its rounding to 1 kJ/mol already
moves the liquid case by several percent.

### Steam and fuel

Heating is from 25 to 130 °C. Per tonne of product:

| Item | Calculation | MJ |
| --- | --- | ---: |
| Heat the rock | 1,181.1 kg × 1.081 kJ/(kg K) × 105 K | 134.1 |
| Heat its free water | 62.2 kg × 4.2 kJ/(kg K) × 105 K | 27.4 |
| Reaction, water as liquid | 6.703 kmol × 17.3 MJ/kmol | 116.0 |
| **Useful heat** | | **277.5** |
| Vessel, basket and vent losses | 50% of useful heat, **ASSUMED** | 138.7 |
| **Autoclave heat** | | **416.2** |

- **Steam:** 416.2 / 2.175 MJ/kg at 24 psig = 191.4 kg.
- **Natural gas:** 191.4 kg × (2,719.5 − 104.8) kJ/kg / 0.80 = **626 MJ**, gross heating value. The
  80% boiler efficiency is **ASSUMED**, with feedwater at 25 °C and no condensate return.
- **Direct CO₂:** 626 × 52.91 / 1,055 = **31 kg**, with the gas factor in [6]. Gypsum itself
  releases water but no CO₂.

**Check against the plant.** Its boiler is rated at 12.2 million Btu/h [1, p. 10]. At 10 short
tons/h that is 12.2 × 1,055 / 9.072 = 1,419 MJ/t. The estimate uses 44% of that rating, so it fits,
but the metered use is **OPEN**.

### Electricity

| Item | kWh/t | Basis |
| --- | ---: | --- |
| Drying | 99.5 | 111.1 kg × 2.257 MJ/kg / 0.70 / 3.6. Efficiency **ASSUMED** |
| Milling, conveying, fans | 40 | **ASSUMED** |
| **Total** | **about 140** | |

Drying dominates and depends on the water left on the lumps. With 5% water drying takes 47 kWh/t,
and with 15% it takes 158 kWh/t. **Measure this first.** A gas-heated dryer would move this load
from electricity to fuel.

## Scale and deployment

- **Plant:** ACG Materials, Mooreland, Oklahoma. It makes alpha and beta plaster from quarried
  gypsum [1, pp. 2–4].
- **Existing alpha line:** eight autoclaves with 3.9-short-ton baskets [1, p. 8]. One full set is
  31.2 short tons, or 2.6 h of feed at 12 short tons/h. That is close to the patent's 3 h cycle.
- **Rated capacity:** 10 short tons/h is 9.07 t/h, or at most 79,500 t/y over 8,760 h
  (*calculated*). Actual output is **OPEN**.
- **Expansion:** the application adds a second line and doubles alpha throughput [1, p. 1]. The
  document read is a draft of November 2022. Whether the permit was issued, the line was built and
  the plant still runs is **OPEN**.
- **Market:** the 1996 patent puts North American alpha output at 150,000–200,000 short tons/y
  [2, col. 2]. This is old. USGS estimates 18 million t of US calcined gypsum in 2025 [7, p. 1]
  but gives no alpha share.
- **Closure:** USG announced in July 2026 that its Southard, Oklahoma, plant would close in
  November, citing the cost and complexity of its specialised products [8]. Hydrocal gypsum cements carried that
  plant's name [4]. Whether it used this lump route, and whether it has now closed, is **OPEN**.

**Status:** commercial use of the route is documented. Current operation is not confirmed.

## Links to the library

### By-product gypsum already in the library

| Source | Stream | Could it feed this process? |
| --- | --- | --- |
| `hydrogen-fluoride-1` | Neutralised anhydrite, 98.3 wt% CaSO₄, 3.63 kg per kg HF, about 67,000 t/y at its 18,400 t/y | **No.** It has no crystal water to remove. Its outlet is filler, screed binder or cement |
| `lactic-acid-1` | Gypsum filter cake, 20 wt% moisture, 1.61 kg per kg acid, 161,000 t/y at its 100,000 t/y | **Only by a slurry route.** At most about 109,000 t/y of hemihydrate. Lactate and cell residues may alter the crystals: test first |
| `phosphoric-acid-1` | Phosphogypsum, 25% moisture, 5.0 t dry per t P₂O₅ | **Not as it is.** Fine and acidic, with 0.83% P₂O₅, fluoride, cadmium and radionuclides. Needs purification, a slurry route and a radioactivity check |

All three are now sent to land disposal in their inventories. This brief does not justify a credit
or a change to any of them.

### Existing open activities

| Activity | Its ASSUMED figure | What this brief offers |
| --- | --- | --- |
| `plaster-gypsum` | Pure rock, 1.18616 kg per kg | **Could replace it:** 1.205 kg at 97.7% purity and 2% moisture, for either hemihydrate. The assay is itself ASSUMED |
| `plaster-gypsum` | Dehydration heat of 0.4 MJ/kg within its 1.6 MJ/kg fuel | **Could correct the explanation:** the vapour case gives 0.56 MJ/kg. This is not evidence for a new fuel total |
| `plaster-gypsum` | 1.6 MJ fuel and 0.03 kWh per kg | **No replacement.** They describe beta. Alpha here is about 0.63 MJ gas and 0.14 kWh, and needs its own activity |
| `gypsum-natural` | Half of the crushed limestone quarry | **No replacement.** No quarry energy data was found |

The first row must not be applied on its own: the fuel figure already includes drying rock at 5%
moisture, so rock and fuel should be revised together.

## Before a model

| Gap | Needed |
| --- | --- |
| Water on lumps leaving the autoclave | Plant or pilot weighings. Sets most of the electricity demand |
| Steam and gas per batch | Metered data, with vessel and vent losses |
| Rock | Assay, moisture, selenite content and the usable size fraction |
| Conversion | Phase analysis of the product: leftover dihydrate, anhydrite, and alpha against beta |
| Drain and wash water | Flow, dissolved sulfate, solids and any modifier |
| Electricity | Metered dryer, mill and fan loads |
| Losses | Dust, off-grade batches and rejected fines |
| Deployment | Final permit, annual output and present status of Mooreland |

The first model should be a batch autoclave with a drying section, not a variant of a kettle.

## Source register

Links were read on 2026-12-31, except source 6. Only facts are used, in our own words. No text, table or figure
is copied, and no licensed database was used.

| Key | Source | Pages used | Reuse basis |
| --- | --- | --- | --- |
| 1 | Oklahoma DEQ (2022), [draft permit memorandum 2001-306-C (M-5)](https://applications.deq.ok.gov/permitspublic/storedpermits/8335.pdf), ACG Materials, Mooreland | pp. 1–4 process, 8–10 equipment lists | Public record, facts cited |
| 2 | Kirk and Tong (1996), [US 5,562,892](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5562892), alpha-hemihydrate from flue gas sludge | Abstract, col. 1–2 | Patent, facts cited |
| 3 | O'Neill, United States Gypsum (1982), [US 4,309,391](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4309391) | col. 1–6, Examples 1 and 3 | Patent, facts cited |
| 4 | USG (2016), [Statuary Hydrocal sheet IG1380](https://cdn.shoplightspeed.com/shops/606431/files/51167184/ig1380-usg-statuary-hydrocal-gypsum-cement-southar.pdf), reseller copy | p. 1 | Copyrighted, two values cited |
| 5 | Bentz, Prasad and Yang, NIST (2006), [Fire and Materials 30, 311–321](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=101178) | p. 315, Table I (PDF p. 5) | Copyrighted, single values cited |
| 6 | US EIA, [Carbon Dioxide Emissions Coefficients by Fuel](https://www.eia.gov/environment/emissions/co2_vol_mass.php) | Natural gas row, value taken from the #1125 brief and not read again | US government work |
| 7 | USGS (2026), [Mineral Commodity Summaries, Gypsum](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-gypsum.pdf) | p. 1 | US government work |
| 8 | Oklahoma House of Representatives (17 July 2026), [statement on the Southard closure](https://www.okhouse.gov/posts/new-20260717_1) | Whole page | Facts cited |

Steam properties were calculated with the public IAPWS-IF97 formulation (`iapws` Python package).
The enthalpy of liquid water is the rounded value already used in `phosphoric-acid-1` (its SRC-6).

**Encyclopedia chapters.** The Kirk-Othmer record is Lancia, Musmarra and Prisciandaro, "Calcium
Sulfate" (2011),
[doi:10.1002/0471238961.0301120316052005.a01.pub3](https://doi.org/10.1002/0471238961.0301120316052005.a01.pub3).
Only its Crossref metadata was read. The Ullmann chapter named in the issue was not read either. No
value here comes from them, and their relevant sections are **OPEN**.

**Not reached.** The Clark County, Nevada, permit for facility 00593 (March 2024) timed out twice.
A search listing suggests that it covers two plaster grades. Its content is **OPEN**.
