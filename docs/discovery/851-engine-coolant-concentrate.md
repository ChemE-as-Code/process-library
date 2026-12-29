# Engine coolant concentrate from ethylene glycol (antifreeze)

[Issue #851](https://github.com/ChemE-as-Code/process-library/issues/851) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

Unreviewed discovery brief. No process ID is reserved. Calculation maturity and review: **not assessed**.

**Recommendation: one entry, inhibited monoethylene glycol (MEG) concentrate made by batch blending, with the 50/50 ready-mix as a second product.** It would be a small formulation step after `ethylene-glycol-1`. Almost all of the energy sits in the glycol, so the value of an entry is its boundary and recipe, not new utility data.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or estimate without a source, **OPEN** a value not found, and *calculated* a value derived here.

## Reference product

| | Selected grade |
| --- | --- |
| Product | Engine antifreeze concentrate based on MEG, delivered in bulk |
| Open specification | US federal purchase description A-A-52624A, Type I (ethylene glycol), concentration A (1, §2). Confirmed as valid in June 2015 (2) |
| Second product | The same coolant ready-mixed at 50 vol%: Type I, concentration C (1, §2.2) |
| Freeze point | About −37 °C expected at 50 vol% glycol, −52 °C at 60 vol% (1, Table I) |
| Other limits | At most 250 ppm silicon; stable in storage and compatible with a reference coolant; green (1, §3.3–3.6) |
| Corrosion performance | Set by ASTM D6210, which the description cites (1, §3.2). The standard is sold and was not read |

A second commercial grade supports the choice. The Belgrade refinery's Korsantin 100 is a MEG concentrate with at most 3 wt% water, a density of 1.12–1.14 g/cm³ and a freeze point of −38 °C or lower when mixed 1:1 (3, Table 1).

The company linked in #851, Carpemar, advertises a propylene-glycol product for solar circuits, ready to use down to −12 °C (4). It gives no capacity or recipe, so it does not set the reference.

## Routes and demonstrated scale

All routes blend a base fluid with inhibitors. They differ in where the base fluid comes from.

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **Virgin MEG, batch blending** | Lihon opened a plant in Tianjin in 2017 with 10,000 t/a of coolant capacity beside 100,000 t/a of lubricants (5). The Japanese industry's model plant makes 5,000 m³/a in 100 batches of 50 m³ (6, PDF p. 14). KOST USA advertises more than 0.5 million US gal/d of blending, about 1,900 m³/d, for a range that also includes other fluids (7) | **Reference.** The only route with an open recipe, loss data and energy use |
| Recycled MEG: distil used coolant, then add inhibitors | GlyEco reported a glycol re-distillation plant of 14–20 million US gal/a (8), about 59,000–84,000 t/a if the figure means MEG (*calculated*). It said the glycol met ASTM E1177 EG-1 | Variant. A-A-52624A accepts recycled glycol that meets its limits (1, §3.1). The distillation is a separate process with its own feed, so it should be a separate entry |
| Propylene glycol instead of MEG | No blending capacity found. A patent gives a full recipe with 95.4 wt% propylene glycol (9, Table 3) | Variant for uses where toxicity matters. Same plant, with feed from `propylene-glycol-1`. Type II of the same specification (1, §2.1) |

**Caveats on scale.** The Lihon and GlyEco figures are capacities, not output, and the KOST figure is a sales claim. None of the three sources says whether blending is batch or in-line. The model plant is a calculation example, not a real site.

## What it adds to the library

- `coverage.yaml` and `chemicals.yaml` have no antifreeze or coolant entry.
- `lubricants-1` is the nearest precedent: batch blending of a finished fluid, with packaging outside the boundary.
- The entry would give `ethylene-glycol-1` a downstream use.

## Proposed boundary

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of concentrate, in bulk at the plant gate | Choice made here |
| Capacity | 5,000 m³/a, or 5,645 t/a at 1.129 t/m³ | Model plant and density in (6, PDF pp. 14 and 16) |
| Batch | 50 m³, 100 per year | (6, PDF p. 14) |
| Site, batch time, operating hours | None chosen | **OPEN** |
| MEG | Product of `ethylene-glycol-1`, 99.90 wt%, counted as pure | Library value; rounding **ASSUMED** |
| Water | Product of `demineralised-water-1` | Choice made here |
| Included | Receipt and storage, additive dissolving, blending, filtration, product storage, bulk loading, handling losses | Follows the steps in (6, PDF p. 8) |
| Excluded | Making the glycol and additives, packaging, dilution by the user, use, collection and recycling of used coolant | Choice made here |

**Process steps**, following (6, PDF p. 8):

1. Receive MEG by road tanker and store it.
2. Dissolve the additives in part of the MEG in a small tank. The model plant uses a 5 m³ tank (6, PDF p. 14). One patent dissolves its salts at about 50 °C with stirring (9, Example I).
3. Blend with the rest of the MEG, the water, antifoam and dye in the 50 m³ tank. Sample and correct.
4. Filter, store and load.

There is no synthesis step. The only chemistry is neutralisation of acids by bases.

## Recipe

### Published recipes

| wt% of concentrate | Glycol | Water | Everything else |
| --- | ---: | ---: | ---: |
| **Japanese industry model composition** (6, Table 2) | 89 | 2.69 | 8.31 |
| Korsantin 100 (10, Table A6) | 92 | 3.0 | 5.0 |
| Prestone patent, coolant A (11, Examples) | 95.1 (balance) | not stated | 4.85 as listed |
| Texaco dibasic-acid patent, stated ranges (12) | balance | not stated | 2.0–6.5, relative to glycol |
| ARCO propylene glycol patent (9, Table 3) | 95.4 | 2.0 | 2.6 |

**The additive dose therefore runs from about 2 to 8 wt%.** The totals are *calculated* from the listed components. Another Texaco patent claims 90–99 wt% MEG, which fits this range (13, claims 7 and 8).

**The Japanese model composition is the reference recipe.** It names every component, and the same document gives the plant size and losses. It dates from 2001 and is a model for safety data sheets, not a tested product. **No source shows that it passes ASTM D6210.**

### Alternative with organic acids

Coolant A in (11) is the best documented alternative.

**Published composition.** By weight of concentrate: 2.05% sebacic acid, 1.6% sodium hydroxide, 0.2% sodium tolyltriazole, 0.5% sodium nitrate marked as 40%, 0.2% antifoam, 0.3% of a trade-named additive (OCD-448) and 0.001% dye, with ethylene glycol as the balance. The patent gives no strength for the sodium hydroxide, although it gives one for the nitrate.

**Dosing basis for the sodium hydroxide (ASSUMED, not from the patent).** The 1.6% can be read in more than one way; the table compares two readings. Neutralising both acid groups of the sebacic acid takes 20.3 mol of sodium hydroxide per 100 kg of concentrate (*calculated*).

| Reading of 1.6 wt% | Sodium hydroxide, mol per 100 kg | Share of the neutralisation demand | Per tonne of concentrate |
| --- | ---: | ---: | --- |
| Pure sodium hydroxide | 40.0 | 197% | 16 kg |
| 50 wt% solution | 20.0 | 99% | 8 kg, with 8 kg of water |

All values in the table are *calculated*. This brief provisionally uses the 50% solution, because that amount nearly matches the acid. **The match does not establish the strength supplied:** the coolant may have been made with excess base, or with another strength. The strength stays **OPEN**, and a design based on this recipe must confirm it. The reference recipe and its balance below do not depend on it.

## Mass balance

### Losses

The model plant's calculation example lists its glycol losses point by point (6, Table 6). They add up to 6.79 t/a, or **0.135% of the glycol sold** (*calculated*; the manual prints a total of 6.78 t/a). Almost all of it is residue from product changes, line flushing and tanker cleaning. Only about 9 kg/a goes to air.

The same manual also offers a shortcut with an average yield of 98% and most of the loss in filling (6, PDF p. 37). It warns that this can overstate the loss. The brief uses 0.135% for bulk delivery and shows 2% as a sensitivity.

### Balance for the reference recipe

The loss is applied equally to every feed (**ASSUMED**).

| Per tonne of concentrate | Feed, kg | In product, kg | Lost, kg | Possible library source |
| --- | ---: | ---: | ---: | --- |
| MEG | 891.20 | 890.00 | 1.20 | `ethylene-glycol-1` |
| Water | 26.94 | 26.90 | 0.04 | `demineralised-water-1` |
| Triethanolamine | 32.04 | 32.00 | 0.04 | `ethanolamines-1` |
| Sodium benzoate | 30.04 | 30.00 | 0.04 | None; acid from `benzoic-acid-1` |
| Phosphoric acid | 10.01 | 10.00 | 0.01 | `phosphoric-acid-purified-1`, 85 wt% |
| Benzotriazole | 5.01 | 5.00 | 0.01 | None |
| Tolyltriazole | 5.01 | 5.00 | 0.01 | None |
| Sodium molybdate | 1.00 | 1.00 | 0.00 | None |
| Antifoam and dye | 0.10 | 0.10 | 0.00 | None |
| **Total** | **1,001.35** | **1,000.00** | **1.35** | |

- The balance closes because the loss was set as the difference. It checks the arithmetic, not a plant.
- Phosphoric acid is counted as 100% acid (**ASSUMED**). Using 85% acid brings in 1.8 kg of water, which replaces demineralised water.
- At a 2% loss, MEG rises to 908 kg/t.
- At full capacity the plant needs 5,031 t/a of MEG, about 1.3% of the 400,000 t/a of `ethylene-glycol-1`.

### 50/50 ready-mix

Equal volumes of concentrate (1.129 kg/L) and water (0.998 kg/L) give, per tonne of ready-mix, **531 kg of concentrate and 469 kg of demineralised water**. The mix holds 472 kg of MEG (*calculated*, before losses). One tonne of concentrate makes 1.88 t of ready-mix.

## Freeze-point check

The curve is the freezing function for MEG and water in CoolProp 8.2.0, fluid `INCOMP::MEG` (14). It covers glycol and water only, up to 60 wt% glycol. Volumes are taken as additive.

| Mixture | MEG / (MEG + water), wt% | Freeze point from the curve | Stated value |
| --- | ---: | ---: | --- |
| Reference concentrate, 50 vol% | 49.4 | −35.2 °C | −37 °C expected for concentration C (1) |
| Korsantin 100, 1:1 by volume | 50.0–50.4 | −35.9 to −36.5 °C | −38 °C or lower (3) |
| Pure MEG, 50 vol% | 52.7 | −39.8 °C | −37 °C expected at 50 vol% glycol (1) |

- **The recipe is plausible, but the curve does not prove that it meets −37 °C.** Without its inhibitors the mix falls 1.8 K short.
- The dissolved inhibitors lower the freeze point further. An ideal dilute-solution estimate gives about 1.7 K (*calculated*, counting separate ions). It is only indicative, because the solution is concentrated.
- On the curve alone, −37 °C needs 50.7 wt% MEG in the glycol–water part. That means about 51.4 vol% of the reference concentrate instead of 50 (*calculated*).
- A design should therefore fix the ratio from a measured freeze point.

## Energy

One source gives figures for an industrial blending unit, the producer's internal data for Korsantin 100: **44 kg of 6 bar steam and 8.77 kWh of electricity per tonne** (10, Table A6).

**Plausibility.** Condensing that steam gives about 92 MJ/t, enough to warm MEG by about 37 K (*calculated*: latent heat 2,086 kJ/kg at 6 bar absolute from (14); heat capacity about 2.45 kJ/(kg K) from (15), Figure 8). This fits dissolving the additives at around 50 °C. No second source was found, so both numbers remain unconfirmed.

Two entries in that source need care:

- The table also lists 0.225 t of a C4 fraction as an output. The same number appears for the C4 fraction of the steam cracker in Table A5, so it looks like a copying error. It is ignored here.
- Packing is listed separately at 276 kWh/t (10, Table A3), about 30 times the blending electricity. What it covers is not stated. **Adding packaging to the boundary could change the result far more than any blending detail.**

### Where the burden lies

| Per tonne of concentrate | Making the MEG | Blending |
| --- | ---: | ---: |
| Heat from steam, MJ | 3,390 | 92 |
| Electricity, kWh | 111 | 8.8 |
| Ethylene feed, kg | 488 | 0 |

The MEG column is *calculated* from the inventory of `ethylene-glycol-1`, an unreviewed concept design, for 891 kg of MEG. It leaves out the energy used to make ethylene and oxygen. The study behind the blending data points the same way: its exergy use for blending is about 1% of that for the glycol (*calculated* from 10, Tables A6 and A8).

**The MEG feed dominates.** The additives could still matter: they are 8% of the mass, and most have no library process. No carbon footprint is given here, because the MEG dataset has no complete total.

## Hazards and wastes

- **Toxicity.** US law requires hazard labels on ethylene glycol antifreeze (1, §4.1).
- **Nitrosamines.** Amines and nitrites are believed to form nitrosamines when used together (12, background). The reference recipe contains triethanolamine, so nitrite must be kept out of the plant's shared tanks and lines.
- **Fire.** Japan's Fire Service Law puts this coolant in its Class 4 of dangerous goods, as a category 3 petroleum product (6, PDF p. 8).
- **Wastes.** Flushings go to industrial waste, or to sewer after treatment (6, Table 6). The model plant sends about 6.8 t/a of glycol this way. Molybdate and triazoles leave with it.

## Open questions

1. A recipe shown to pass ASTM D6210, or a decision to use a light-duty specification instead.
2. A second source for blending steam and electricity, and what the packing figure covers.
3. Batch time, tank heating and actual product-change frequency.
4. Real output of an operating blender. All scale figures found are capacities or claims.
5. Sources for triazoles, sodium benzoate and sodium molybdate, or a justified cut-off.
6. Measured freeze points of the inhibited mixture.
7. Whether recycled MEG becomes its own entry. The same study lists 234 kWh/t for vacuum distillation of used antifreeze (10, Table A10).
8. The sodium hydroxide strength behind the 1.6 wt% in coolant A of (11), if the organic-acid recipe is chosen.

## What an entry would still need

- **Tier 1:** agreed recipe and packaging boundary; the balance above; the single-source energy data marked as such; a treatment route for flushings; registry entries for the product, sodium benzoate, sodium molybdate and the two triazoles.
- **Tier 2:** a batch recipe with tank sizes, heating and mixing duties, a glycol–water freeze-point model checked against measurements, and an inventory linked to the library suppliers.

**Next step:** decide between the Japanese model recipe and the organic-acid recipe, then agree whether packaging is inside.

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. All were read in December 2026.

| No. | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | US General Services Administration, [A-A-52624A, Antifreeze, Multi-Engine Type](https://everyspec.com/COMML_ITEM_DESC/A-A-52000_A-A-52999/A-A-52624A_22623/), 6 September 2001 | Whole document, 4 pp. | US government document, approved for public release |
| 2 | [A-A-52624A, Notice 2](https://everyspec.com/COMML_ITEM_DESC/A-A-52000_A-A-52999/A-A-52624A_NOTICE-2_54828/), 12 June 2015 | Whole notice. Later status not checked | As (1) |
| 3 | J. Kesić, D. Skala, [Antifreeze life cycle assessment, part I](https://doiserbia.nb.rs/img/doi/0367-598X/2005/0367-598X0506132K.pdf), Hemijska Industrija 59 (5–6), 2005, 132–140, in Serbian | Table 1 (p. 134), boundary (pp. 136–137) | Licence not checked; facts only |
| 4 | [Carpemar](https://carpemar.com/), the link in #851 | Product descriptions | Copyright; facts only |
| 5 | Lubes'n'Greases, [Lihon Opens Second Blend Plant](https://www.lubesngreases.com/lubereport-asia/4_47/lihon-opens-second-blend-plant/), 21 November 2017 | Capacity statement. Trade press | Copyright; facts only |
| 6 | Japan Auto Chemical Industry Association, [PRTR Estimation Manual 19, Automobile Chemical Manufacturing Industry](https://www.nite.go.jp/data/000007633.pdf), January 2001 | Sections 4, 5.1 and 6.1 (PDF pp. 6–20 and 37) | Licence not stated; facts only |
| 7 | [KOST USA](https://www.kostusa.com/) | Blending capability and product list. Sales claim | Copyright; facts only |
| 8 | GlyEco, Inc., [Form 10-K for 2016](https://www.sec.gov/Archives/edgar/data/0000931799/000161577417001528/s105500_10k.htm) | Item 1, Industrial and Consumer segments. Current status of the plant not checked | Public filing; facts only |
| 9 | ARCO Chemical, [US 5,422,026 A, Phosphate-free antifreeze formulation](https://patents.google.com/patent/US5422026A/en), 1995 | Example I, Table 3 | Public patent; facts only |
| 10 | J. Kesić, D. Skala, [Antifreeze life cycle assessment, II: Mathematical modeling](https://doiserbia.nb.rs/img/doi/1451-9372/2005/1451-93720502085K.pdf), CI&CEQ 11 (2), 2005, 85–92 | Tables A3, A5, A6, A8 and A10 (pp. 91–92). They cite internal refinery documents and older literature | Licence not checked; facts only |
| 11 | Prestone, [US 9,267,067 B2, Heat transfer fluid, additive package, system and method](https://patents.google.com/patent/US9267067B2/en), 2016 | Examples, coolant A | Public patent; facts only |
| 12 | Texaco, [US 4,588,513 A](https://patents.google.com/patent/US4588513A/en), 1986 | Background; stated proportions of the three additives | Public patent; facts only |
| 13 | Texaco, [US 4,759,864 A, Corrosion-inhibited antifreeze formulation](https://patents.google.com/patent/US4759864A/en), 1988 | Claims 7 and 8 | Public patent; facts only |
| 14 | [CoolProp](https://github.com/CoolProp/CoolProp) 8.2.0 | Functions for `INCOMP::MEG` (freezing point) and `Water` (density, latent heat) | MIT licence |
| 15 | MEGlobal, [Ethylene Glycol Product Guide](https://confluence.slac.stanford.edu/download/attachments/158050956/MEGlobal_MEG%20Water-Glycol.pdf?api=v2), 2008 | Specific gravity (PDF p. 8), heat capacity (PDF p. 20) | Copyright; facts only |
| 16 | [Antifreezes, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a03_023) | Scope pointer from #851 only; not read, no values used | Licensed; not used |
| 17 | This library: `coverage.yaml`, `chemicals.yaml` and the process folders named above | December 2026 | CC BY 4.0 |
