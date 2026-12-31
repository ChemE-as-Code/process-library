# Succinic acid and succinic anhydride

[Issue #1365](https://github.com/ChemE-as-Code/process-library/issues/1365) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**P3 · unreviewed · maturity not assessed · no process ID reserved.**

## Decision

Take **succinic anhydride by liquid-phase hydrogenation of molten maleic anhydride** over a nickel
fixed bed as the reference case. It is the fossil route, its feed is already made by
`maleic-anhydride-1`, and one patent example reports the feed rate, conversion, by-product and
hours on stream together (1, Example 1).

**Succinic acid** is a second endpoint, reached here by hydrating that anhydride. It has its own
functional unit and its own balance below. Bio-based acid is a separate route, assessed in the
[dicarboxylic acids brief](950-dicarboxylic-acids.md) and not repeated here.

Numbers in parentheses point to the [source register](#source-register). **ASSUMED** marks a choice
without a source, **OPEN** a gap, and *calculated* a value worked out here.

## Products and functional units

| | Anhydride (reference case) | Acid (branch) |
| --- | --- | --- |
| Identity | C<sub>4</sub>H<sub>4</sub>O<sub>3</sub>, CAS 108-30-5 | C<sub>4</sub>H<sub>6</sub>O<sub>4</sub>, CAS 110-15-6 |
| Functional unit | 1,000 kg at the plant gate, 99.9 wt% | 1,000 kg dry crystals at the plant gate |
| Grade evidence | At least 99.9 wt% after the low boilers are distilled off (1, col. 4). A merchant specification is **OPEN**. | An industrial grade is sold at 99.0 wt% or more, with at most 0.5 wt% water (4). The balance uses pure acid (ASSUMED). |
| Form | Flakes or crystals from the melt (1, col. 4) | White crystalline powder (4) |

One tonne of anhydride hydrates to 1,180 kg of acid (*calculated*, 118.088 / 100.073). A yield,
price or footprint per tonne must therefore name its endpoint.

## Routes and demonstrated scale

| Route | Endpoint, carbon | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| Maleic anhydride melt, hydrogenation in a nickel fixed bed | Anhydride, fossil | Bench: 1.2 L of catalyst, 700 g/h of maleic anhydride, unchanged after 3,600 h (1, Example 1). Industrial: a Henan company states that its 3,000 t/a continuous plant made on-specification product on 30 November 2014 (5). Its catalyst, output since then and present status are **OPEN**. | **Reference case** |
| Same reaction, stirred slurry of Raney nickel or palladium | Anhydride, fossil | Laboratory: 0.7 L autoclave, 97.3 to 99.4% yield at 130 °C and 100 bar (2, Examples 1 to 5). Larger scale **OPEN**. | Alternative. The catalyst must be filtered off. |
| Hydration of that anhydride, then crystallisation | Acid, fossil | **OPEN**: no example of this step was read. | **Acid branch** |
| Maleic anhydride dissolved in water, hydrogenated over palladium, crystallised | Acid, fossil | Batch, 120 kg of maleic anhydride, 99.2% yield after three liquor recycles (3, Example 6). Nippon Shokubai says that the acid is made industrially by hydrogenating maleic anhydride and has sold it since 1950 (4). It does not say whether its own plant hydrates before or after the hydrogenation, and gives no capacity. | Alternative for a plant that makes only acid |
| Dehydration of succinic acid | Anhydride, fossil or bio-based | Known as a batch reaction with acetic anhydride vapour (1, col. 1). Scale, yield and energy **OPEN**. | The link from bio-based acid to bio-based anhydride. Not selected: it needs purified acid first. |
| Glucose fermentation | Acid, bio-based | See the [dicarboxylic acids brief](950-dicarboxylic-acids.md). | Covered there |
| By-product of adipic acid | Acid in a mixed stream, fossil | Two US nylon sites, Ascend (Cantonment, Florida) and INV Nylon Chemicals (Victoria, Texas), report making succinic acid. Ascend reports 5,466,381 lb for 2022, or 2,480 t (6). That these are adipic acid by-products is our inference. Sale as isolated acid is **OPEN**. | Not selected |

**US volumes (6).** For 2023 the national total, manufacture plus import, was 50,000 to 250,000 lb of
anhydride (23 to 113 t) and 10 to 25 million lb of acid (4,536 to 11,340 t). The anhydride was
1.0 to 2.5 million lb (454 to 1,134 t) in 2022. These totals cover reporting sites only and name no
route.

## Process and boundary

**Inside the gate:** melting and pumping maleic anhydride, hydrogen compression and recycle,
fixed-bed hydrogenation, gas–liquid separation, distillation of the low boilers, flaking. The acid
branch adds hydration, crystallisation, filtration, liquor recycle and drying.

**Outside:** maleic anhydride and hydrogen production, utilities, catalyst manufacture, treatment of
purges, packaging and use.

| Item | Value and source |
| --- | --- |
| Reactor | Upflow through 5 mm nickel–zirconium–aluminium tablets in an insulated tube, no solvent (1, Example 1) |
| Inlet | 125 °C, 300 bar (1, Example 1). The patent covers 60 to 180 °C and 10 to 400 bar (1, col. 2). |
| Hydrogen fed | 20 times the molar amount (1, Example 1), read here as 20 mol per mol of maleic anhydride |
| Hydrogen loop | Separated, topped up and returned (1, Example 1) |
| Catalyst life | 15,000 h or more, and less than 0.1 wt% of product, claimed (1, col. 4). The longest run in the examples is 3,600 h. |
| Acid crystallisation | Cooling the hot aqueous solution to 8 to 10 °C, liquor returned, crystals dried at 90 to 95 °C (3, Example 5) |

## Reactions

1. C<sub>4</sub>H<sub>2</sub>O<sub>3</sub> + H<sub>2</sub> → C<sub>4</sub>H<sub>4</sub>O<sub>3</sub> (maleic to succinic anhydride)
2. C<sub>4</sub>H<sub>2</sub>O<sub>3</sub> + 3 H<sub>2</sub> → C<sub>4</sub>H<sub>6</sub>O<sub>2</sub> + H<sub>2</sub>O (by-product gamma-butyrolactone)
3. C<sub>4</sub>H<sub>4</sub>O<sub>3</sub> + H<sub>2</sub>O → C<sub>4</sub>H<sub>6</sub>O<sub>4</sub> (hydration, acid branch only)

Molar masses in kg/kmol: maleic anhydride 98.057, succinic anhydride 100.073, butyrolactone 86.090,
hydrogen 2.016, water 18.015, succinic acid 118.088.

## Balance A: 1,000 kg of anhydride

**Basis:** Example 1 of (1). No maleic anhydride was left, and the crude held 98.8 wt% succinic
anhydride and 1.2 wt% butyrolactone.

**ASSUMED:** the 0.1 wt% impurity of the product is butyrolactone; all succinic anhydride is
recovered; water leaves with the low boilers without hydrating the product; the hydrogen purge is
1.050 kg, 5% of consumption. The patent describes the recycle but gives no purge.

1. Succinic anhydride: 999 / 100.073 = 9.98271 kmol
2. Butyrolactone made: 999 × 1.2 / 98.8 = 12.134 kg = 0.14094 kmol, of which 1.000 kg stays in the
   product and 11.134 kg is distilled off
3. Maleic anhydride: (9.98271 + 0.14094) × 98.057 = 992.695 kg
4. Hydrogen consumed: (9.98271 + 3 × 0.14094) × 2.016 = 20.978 kg
5. Water made: 0.14094 × 18.015 = 2.539 kg

| Stream, kg per 1,000 kg anhydride | In | Out |
| --- | ---: | ---: |
| Maleic anhydride | 992.695 | |
| Hydrogen consumed | 20.978 | |
| Hydrogen purged (ASSUMED) | 1.050 | 1.050 |
| Succinic anhydride product, 99.9 wt% | | 1,000.000 |
| Butyrolactone in low boilers | | 11.134 |
| Water of reaction 2 | | 2.539 |
| **Total** | **1,014.723** | **1,014.723** |

**Closure residual: 0.000 kg.** Fresh hydrogen is 22.028 kg (*calculated*). The reactor inlet carries
20 × 10.12365 × 2.016 = 408 kg of hydrogen, so almost all of it circulates.

The molar yield is 9.98271 / 10.12365 = 98.6% (*calculated*). That is a reactor figure at bench
scale. Distillation losses would raise the feed and are **OPEN**.

## Balance B: 1,000 kg of acid

This is a separate total. It must not be added to balance A.

**ASSUMED:** the anhydride of balance A is hydrated completely; 99.2% of the acid made is recovered.
That recovery is borrowed from the overall yield of the direct aqueous route (3, Example 6), because
no yield for this branch was found. The rest leaves in a liquor purge.

1. Acid made: 1,000 / 0.992 = 1,008.065 kg = 8.53655 kmol
2. Hydration water: 8.53655 × 18.015 = 153.786 kg
3. Anhydride needed: 8.53655 × 100.073 / 0.999 = 855.134 kg of the 99.9 wt% product, so the streams
   of balance A scale by 0.855134

| Stream, kg per 1,000 kg acid | In | Out |
| --- | ---: | ---: |
| Maleic anhydride | 848.887 | |
| Hydrogen consumed | 17.939 | |
| Hydrogen purged (ASSUMED) | 0.898 | 0.898 |
| Water for hydration | 153.786 | |
| Succinic acid product | | 1,000.000 |
| Succinic acid in liquor purge | | 8.065 |
| Butyrolactone in liquor purge | | 0.855 |
| Butyrolactone in low boilers | | 9.521 |
| Water of reaction 2 | | 2.171 |
| **Total** | **1,021.510** | **1,021.510** |

**Closure residual: 0.000 kg.** Solvent water is left out on both sides. The purge volume, the water
it carries and the water evaporated in drying are **OPEN**.

**Cross-check.** The direct aqueous route at 99.2% overall yield would need 837.1 kg of maleic
anhydride per tonne of acid (*calculated*), 1.4% less than balance B. The difference is the
butyrolactone made in the melt reactor.

## Heat

Formation enthalpies at 298.15 K, solid state: maleic anhydride −470.41 and succinic anhydride
−608.6 kJ/mol, succinic acid −940 ± 2 kJ/mol (7). Liquid water −285.825 kJ/mol (`adipic-acid-1`,
`DESIGN.md`, SRC-8).

| Reaction | Heat, *calculated* | Per tonne of product made |
| --- | ---: | ---: |
| 1, hydrogenation | −138.2 kJ/mol | −1.38 GJ/t anhydride |
| 3, hydration | −45.6 kJ/mol | −0.39 GJ/t acid |

An older succinic anhydride value on the same page, −601.78 kJ/mol, gives −131.4 kJ/mol for
reaction 1. The reactor runs on melts, so these are indications and not duties. The heat of
reaction 2 is **OPEN**.

Compression to 300 bar, recycle power, melting, distillation, crystallisation and drying are all
**OPEN**. So is how a full-size bed sheds the reaction heat: the bench tube was insulated, and its
outlet temperature is not reported.

## Library interfaces

Checked 2026-12-31 in the local tree.

| Item | Finding |
| --- | --- |
| `maleic-anhydride-1` | Supplies the feed as a melt, modelled at 99.99 wt%. The patent prefers more than 99% (1, col. 4). A 3,000 t/a anhydride plant would take 2,978 t/a, 12% of its 25,000 t/a (*calculated*). |
| `hydrogen-1` | 99.9 mol% hydrogen at 2,850 kPa(a), remainder nitrogen. The reference case needs further compression. Nitrogen would build up in the loop and sets the real purge. |
| `lci/mappings.yaml` | `hydrogen` and `maleic-anhydride-atlas` exist. The second is meant for open activities, not for linking a process feed. There is no entry for succinic acid or anhydride. |
| `lci/open/` | `chemicals-feeds-w7.yaml` estimates succinimide from maleic anhydride, hydrogen and ammonia through succinic anhydride, at stoichiometry. A new process could replace its first step. |
| `chemicals/chemicals.yaml` | Neither product has a slug. |
| `n-bromosuccinimide-1` | Buys succinimide, so it would use the anhydride only indirectly. |
| `1-4-butanediol-1` | Uses acetylene and formaldehyde. No shared step. Maleic-based butanediol would be a different process. |
| [Butyrolactone brief](880-butyrolactone.md) | Selects butanediol dehydrogenation and keeps vapour-phase hydrogenation of maleic or succinic anhydride as a variant. Here butyrolactone is an 11 kg/t by-product, not a second source. |
| `adipic-acid-1` | Its mixed dibasic acid stream contains succinic acid but no isolated product. |
| [Metoprolol brief](767-metoprolol.md) | Needs succinic acid. It is a proposal, not a process in the library. |

No existing process buys either product directly. If the low boilers are sold, butyrolactone becomes
a co-product and needs an allocation choice. Until then they are a waste stream.

## Open points

- Current output, catalyst and pressure of an industrial anhydride plant, starting with the Henan
  unit (5).
- A merchant specification for the anhydride.
- Hydrogen purge, compressor power and heat removal at full scale. A lower pressure should be
  tested first, since (1) reports 1.6 wt% butyrolactone at 200 bar in counter-current flow
  (Example 2).
- Distillation pressure, losses and residue.
- Hydration conditions, liquor purge and drying energy for the acid.
- A choice for a person: one entry with the acid as an optional section, or two entries. Two keep
  the endpoints clearly apart.
- Hazards were not assessed. High-pressure hydrogen, hot corrosive melts, reactive nickel and dust
  need their own study.

## Source register

All read on 2026-12-31. Patents were read as page scans from the US Patent and Trademark Office.

1. G. Darsow, Bayer AG,
   [US 5,952,514](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5952514), 1999.
   Read: front page and columns 1 to 6, up to the start of the claims.
2. J.-D. Jentsch, G. Martin, E. Zirngiebl, Bayer AG,
   [US 5,616,730](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5616730), 1997.
   Read: front page and columns 1 to 4.
3. R. A. Trunin and others,
   [US 8,546,611 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8546611), 2013.
   Read: front page and Examples 3 to 8 (columns 5 to 8). Its claims about biological activity are
   not used.
4. Nippon Shokubai,
   [succinic acid product page](https://www.shokubai.co.jp/en/products/detail/succinic/). Read:
   basic information and industrial delivery specification.
5. Henan Energy and Chemical Industry Group Fine Chemical,
   [company page](https://hxchem.net/English/companydetaillrglu.html). Read: the project
   description. A company statement in rough English, not confirmed elsewhere.
6. US EPA,
   [2024 Chemical Data Reporting](https://www.epa.gov/chemical-data-reporting/access-cdr-data),
   public CSV files, release of April 2026. Read: all rows for CAS 108-30-5 and 110-15-6 in the
   national totals and the manufacture and import files. Pounds converted at 0.45359237 kg.
7. NIST Chemistry WebBook, condensed-phase pages for
   [maleic anhydride](https://webbook.nist.gov/cgi/cbook.cgi?ID=C108316&Mask=2),
   [succinic anhydride](https://webbook.nist.gov/cgi/cbook.cgi?ID=C108305&Mask=2) and
   [succinic acid](https://webbook.nist.gov/cgi/cbook.cgi?ID=C110156&Mask=2). Single values used as
   facts under [ADR 0037](../adr/0037-package-property-values-are-single-facts.md).

**Not reached, so not used:** Google Patents and MDPI refused our requests. This leaves unread a
Japanese patent on hydrating the anhydride (JP H09-95464 A) and a life cycle study of succinic acid
([Sustainability 16, 1234](https://www.mdpi.com/2071-1050/16/3/1234)). Either may help close the
acid branch.

**Encyclopedia records, leads only, no values used:** Kirk-Othmer, *Succinic Acid and Succinic
Anhydride*; Ullmann, *Adipic Acid* and *Dicarboxylic Acids, Aliphatic*.
