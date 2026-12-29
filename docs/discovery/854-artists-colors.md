# Artists' colours: titanium white acrylic paint in tubes

**Unreviewed discovery brief for [#854](https://github.com/ChemE-as-Code/process-library/issues/854) (Artists' Colors, P3) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Candidate ID: **not committed**. Calculation maturity and review are **not assessed**.

**Reference case proposed: professional titanium white artists' acrylic paint, 40 mL tubes, made batchwise from bought-in finished pigment and bought-in acrylic emulsion.** No reaction takes place. The process is weighing, dispersing, letting down, adjusting, straining and filling.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our own arithmetic, and **OPEN** marks missing data.

What the evidence supports:

- **Formulation: usable.** A US patent on artists' acrylic paint gives a titanium white batch by weight and final volume [1]. That fixes the pigment, extender and binder demand once a few densities are assumed.
- **Energy: a plant average only.** The one open figure is an average over all US paint and coatings plants [3]. No open source gives the dispersion energy of an artists' paint (**OPEN**).
- **Cleaning water: ranges only.** They come from general paint plants in the 1970s that made many colours [4]. A dedicated train leaves the changeover part of that water out.

## Product choice

| Product type | Evidence of commercial scale | Decision |
| --- | --- | --- |
| **Acrylic emulsion paint** | Kreul (Germany) states 300–1,000 kg of one colour per production run and over 50 shades [6]. That is a fluid paint sold in 750 mL bottles and 2.5 L buckets, not a tube paint. Tri-Art (Canada) states more than 50,000 L milled per month over acrylics, watercolours, inks and specialty lines together, so its acrylic share is **OPEN** [7] | **Reference case.** It has a company-stated batch size and an openly reusable formulation with weights [1] |
| Oil colour | Winsor & Newton states that it makes oil colour on triple roll mills [8]. Batch size and output: **OPEN** | **Variant A.** Drying oil replaces the emulsion and water, and a roll mill replaces the dissolver. No open formulation with weights was found |
| Watercolour (tube or pan) | Included in Tri-Art's combined total [7]; its own scale is **OPEN** | **Variant B.** Pans add drying or extrusion |
| Gouache, tempera, pastels, printmaking inks | Not searched (**OPEN**) | Named variants only. Some examples in [1] are gouache-like paints |

These are company statements, not audited production data. National or world tonnage of artists' colours was not found in an open source (**OPEN**).

**Why titanium white.** It has one inorganic pigment, which the library already makes in raw form (`titanium-dioxide-1`), and a sourced batch. Coloured shades need organic or other inorganic pigments and a different pigment load: the examples in [1] run from 10 to 150 kg of colour pigment per 200 L batch [1, cols. 6–15], so one shade cannot stand for the range.

## Grade

| Property | Reference case | Basis |
| --- | --- | --- |
| Product | Titanium white, single pigment, professional grade | **ASSUMED** |
| Sales unit | 40 mL tube, about 67 g net (*calculated*, 40 × 1.675) | Royal Talens sells an artists' acrylic in this size [9]. Choosing it as the reference is **ASSUMED** |
| Quality standard | ASTM D5098 covers the composition, physical properties, performance and labelling of artists' acrylic paints [10] | The public abstract was read, not the standard. Limits are **OPEN** |
| US labelling | Art materials fall under the chronic-hazard labelling rule that adopts ASTM D4236 [11, § 1500.14(b)(8)] | Applies to a US sale |
| pH, viscosity, fineness of grind, tinting strength | — | **OPEN**; needs a producer's release specification |

## Boundary

| Item | Reference case |
| --- | --- |
| Functional unit | 1,000 kg of paint, net, filled into tubes |
| Mode | Batch on a dedicated white train. Batch size 500 kg, **ASSUMED** inside the 300–1,000 kg that Kreul states [6] |
| Feeds, bought in | Finished (surface-treated) TiO2 pigment, ground calcium carbonate, acrylic emulsion, demineralised water, additives; empty tubes, caps and cartons |
| **Inside** | Weighing and dust collection; pigment dispersion (mill base); let-down; adjustment of tinting strength and viscosity; straining; tube filling and crimping; washing between batches of the same white |
| **Outside** | Pigment manufacture and surface treatment; emulsion polymerisation; additive manufacture; **tube, cap and carton manufacture**; changeovers between colours; distribution, use and disposal |
| Outlets | Filled tubes; off-specification paint, strainer residue and filling losses; wash water; collected pigment dust |

Tubes stay an input with a count, about 14,900 per tonne of paint (*calculated*, 1,000 / (0.040 × 1.675)). Their mass and material are **OPEN**.

**Dedicated train.** [CONTRIBUTING.md](https://github.com/ChemE-as-Code/process-library/blob/main/CONTRIBUTING.md) and [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md) keep changeovers between products out of a batch folder. Real artists' paint plants make many colours in small batches: Kreul alone names over 50 shades [6]. Cleaning and paint lost at each colour change may therefore be a large part of a real plant's waste. The reference case leaves both out, so its water and waste per tonne are **a lower bound for a real plant**, and a process folder must say so.

## Process chain

The order of steps follows [1, col. 8 l. 5–27], which calls it the conventional procedure for any colour.

| Step | What happens | Data |
| --- | --- | --- |
| 1. Load | Water, dispersant, defoamer, auxiliary polymer and amine are mixed under a high-shear mixer | Holding temperature **OPEN** |
| 2. Disperse | Pigment and extender go in as powder, or as a paste already bead-milled; part of the thickener follows, and the batch is dispersed again | Reference: powder in a dissolver (**ASSUMED**). Kreul also describes a dissolver [6]. Mill type for tube-grade white, specific energy and time are **OPEN** |
| 3. Let down | Acrylic emulsion, rheology modifiers, the remaining thickener and glycol are added | Emulsion goes in after the high-shear step |
| 4. Make up and adjust | Water to final volume; colour strength and viscosity corrected | Number of corrections per batch **OPEN** |
| 5. Strain | Lumps removed after laboratory release [6] | Mesh and residue **OPEN** |
| 6. Fill | Tubes filled, crimped and packed | Line speed, overfill and loss **OPEN** |

**Cycle time is OPEN.** The nearest record is a craft acrylic paint in a 50 US gal kettle: its timed mixing steps add up to 43 min at 500–1,500 rpm (*calculated*: 5 + 5 + 3 + 15 + 15) [2, col. 7 l. 17–39]. That recipe stirs in glitter flakes and grinds no pigment, and the time leaves out charging, testing, filling and washing. It is not a cycle time for this product.

## Screening balance

### From the patent batch to mass fractions

Source [1] gives the white batch by weight, with water added to 200 L [1, col. 15 l. 1–21, Example 19]. That example names the pigment only by a trade code, but Example 24, headed titanium white, uses the same code as its only pigment [1, col. 16 l. 47–66]. The formulation below is grouped by function. The ingredient list is not reproduced.

1. The weighed ingredients total 292.1 kg.
2. Their volume is 157.1 L with **ASSUMED** densities in kg/L: TiO2 pigment 4.1, calcium carbonate 2.7, emulsion 1.06, auxiliary polymer and thickeners 1.05, dispersants 1.1, glycol 1.036, amine 0.94, defoamer and preservatives 1.0. Volumes are taken as additive, with no entrained air.
3. Water added is 200 − 157.1 = 42.9 L, or 42.9 kg at 1.0 kg/L (*calculated*).
4. The batch weighs 335.0 kg, so the density is **1.675 kg/L** (*calculated*).
5. Emulsion solids are **ASSUMED** 47 wt%. That is the value stated for another acrylic emulsion used in craft paint [2, col. 2 l. 62–66]; [1] does not state the solids of its own.

| Function | Mass fraction, wt% | kg per t of paint | kg charged per t filled, 3% loss |
| --- | ---: | ---: | ---: |
| Pigment (TiO2 grade) | 44.8 | 447.8 | 461.7 |
| Extender (calcium carbonate) | 7.5 | 74.6 | 76.9 |
| Main binder, as polymer solids | 11.9 | 119.3 | 123.0 |
| Water: 134.5 with the emulsion, 127.9 added | 26.2 | 262.4 | 270.6 |
| Additives, as supplied | 9.6 | 95.8 | 98.8 |
| **Total** | **100.0** | **1,000.0** | **1,030.9** |

All results are *calculated*; the rounded entries miss the kg totals by 0.1 kg. The additives still hold some water, because [1] does not give their solids, so the true water share is higher and the true additive share lower. The total loss of 3% (hold-up, strainer, filling and rejects) is **ASSUMED**. It gives 30.9 kg of waste paint per tonne filled.

**The balance closes by construction**, because added water is found by difference. It is not a check on the plant.

**Sensitivity** (*calculated*):

- Pigment density of 3.9 or 4.2 kg/L instead of 4.1: added water 41.0 or 43.7 kg per batch, paint density 1.665 or 1.679 kg/L.
- Emulsion solids of 42% or 55% (both **ASSUMED**): main binder solids 106.6 or 139.6 kg/t, with total water moving the opposite way by the same amount.

**Limits of the source:**

- The paint in [1] is a modified product. It holds an auxiliary alkali-soluble polymer to keep it workable longer, which the patent says is not a conventional ingredient [1, col. 3 l. 18–19]. A conventional paint would leave it out or replace it with main binder.
- A 45 wt% pigment load is above the practical upper limit of about 40 wt% given in the craft paint patent [2, col. 4 l. 61–63]. Dense TiO2 may explain the gap, but this was not checked against a commercial white (**OPEN**).

### Energy

| Quantity | Value | Meaning |
| --- | ---: | --- |
| Purchased electricity | 1.25 kWh per US gal, *calculated* 330 kWh/m³ | NIST derived it from the 2002 US census of paint and coating makers, over 1.3 billion gal of all paints and coatings [3, p. 4] |
| The same, per tonne of this white | about 197 kWh/t (*calculated*, 330 / 1.675) | Assumes that energy scales with volume. At the source's own paint density of 5.08 kg per gal it is 246 kWh/t (*calculated*) |
| Other energy, taken as natural gas by the source | 1.94 kWh per US gal, *calculated* 512 kWh/m³ | [3, p. 4]. Whether a small acrylic plant needs it is **OPEN** |
| Dispersion step | — | **OPEN** |

**These averages are not design values.** The census group covers all products and whole sites. It does not separate dispersion from other site loads.

**A thermal check on dispersion** (*calculated*). Nearly all shaft work ends up as heat in the batch. With an **ASSUMED** heat capacity of 1.9 kJ/(kg K), 1 kWh/t warms an uncooled batch by 3.6 / 1.9 = 1.9 K. An uncooled batch allowed to warm by 20 K (**ASSUMED**) can thus take about 10.5 kWh/t. More energy than that needs a cooled vessel or mill.

**Bead-mill figures found do not transfer.** One US patent applies 0.50–1.50 kWh per kg of slurry, but to an organic pigment for ink-jet ink, in a homogeniser ahead of the bead mill [5, col. 9 l. 61–67; col. 10 l. 31–55]. An open-access study of a water-based printing ink reports a far lower net figure for a laboratory bead mill; its reuse licence was not established, so no value is used [12].

### Emissions, cleaning water and waste

| Item | Value | Basis and use |
| --- | --- | --- |
| Pigment dust before control | 10 kg per t of pigment, *calculated* 4.6 kg per t of paint filled (461.7 kg of pigment) | Upper end of the 0.5–1.0% range in AP-42, emission factor rating C [13, Table 6.4-1]. Extender dust is not included. Collected dust and stack emission are **OPEN** |
| Volatile organics | — | **OPEN**. The AP-42 paint factor describes solvent addition [13, § 6.4.1] and does not fit a waterborne paint. Glycol, amine and any coalescent are the sources to assess |
| Cleanup wastewater, small general paint plants | 0.02–0.23 L per L of paint, *calculated* 12–137 L/t | Plants with fewer than 50 employees [4, p. 56]; includes colour changes |
| Cleanup wastewater, two large plants | 0.08 and 0.86 L per L of paint, *calculated* 48 and 513 L/t | Plants of similar capacity [4, p. 56]; includes colour changes |
| **Wash water per changeover, waste paint per changeover** | — | **OPEN**. The sources report averages over production, not amounts per wash. Outside the dedicated train |
| **Wash water between white batches** | — | **OPEN**. The EPA report notes that a tub can be reused unwashed, or with little water, when the next batch has the same colour [4, p. 56] |

The per-tonne figures use 1.675 kg/L and are context only. The roughly tenfold spread among similar plants was put down to water-saving practice [4, p. 56], so a design needs its own washing recipe. Reuse of wash water in the next batch is limited by microbial spoilage: some producers avoided it for that reason [4, p. 56].

**Capacity is OPEN.** For scale only: 500 kg is 299 L, so Tri-Art's stated 50,000 L per month [7] would be about 167 such batches a month over all its product lines (*calculated*, at the density of this white).

**Hazards: not assessed.** Points to cover are TiO2 and carbonate dust at the charging point (the US limit for TiO2 is 15 mg/m³ as total dust [14]), preservatives and amine in handling and wash water, and the rotating mixer and tube crimper.

## Overlap check

Checked against `coverage.yaml`, `chemicals/chemicals.yaml`, the process folders and the discovery pages. No process or brief covers a paint.

| Repository item | Relation |
| --- | --- |
| [#1135 paints and coatings](https://github.com/ChemE-as-Code/process-library/issues/1135) | **Closest overlap.** Same unit operations at larger scale. If #1135 gets a waterborne paint process, artists' acrylic should be a variant of it, not a second folder |
| `titanium-dioxide-1` | Makes raw rutile only; coating, drying and micronising are outside it. It cannot feed this process without a finishing step, and must not be linked as if it could |
| `polyacrylic-acid-1` | Makes a sodium polyacrylate dispersant solution, a possible dispersant. It is neither the binder nor the thickener, and [1] uses other dispersants, so a match needs a check |
| `acrylic-acid-1`, `acrylate-esters-1`, `methyl-methacrylate-1` | Monomers for the binder. **The emulsion polymerisation between them and this process is missing from the library** and is the largest upstream gap besides pigment finishing |
| `propylene-glycol-1`, `demineralised-water-1` | Possible suppliers of the glycol and the water |
| [#742 alkyd resin](742-alkyd-resins.md) | A binder solution for solvent-borne paint. No shared feed with the acrylic case; only distantly related to Variant A |
| [#1685 pressure-sensitive tapes](1685-pressure-sensitive-tapes.md) | Continuous web coating with a bought-in hot melt. No shared unit |
| [#1616 photographic film and paper](1616-photographic-film-paper.md) | Its emulsion is silver halide in gelatin, not a polymer latex. No overlap beyond batch mixing |
| [#1413 bonded and coated abrasives](1413-bonded-coated-abrasives.md) | Grain with a binder, but pressed and fired. No overlap beyond weighing and mixing |
| [#1208](https://github.com/ChemE-as-Code/process-library/issues/1208), [#1209](https://github.com/ChemE-as-Code/process-library/issues/1209) | Inorganic and organic pigments for the coloured shades |
| [#964](https://github.com/ChemE-as-Code/process-library/issues/964), [#1329](https://github.com/ChemE-as-Code/process-library/issues/1329) | Drying oils, for Variant A |
| [#1221](https://github.com/ChemE-as-Code/process-library/issues/1221) | Printing inks: the same dispersion step in a different product |

## Open points

1. **Dispersion:** mill type, specific energy, time and end point for a tube-grade white, from a producer or a metered trial.
2. **Conventional formulation:** an open recipe without the auxiliary polymer of [1], with the solids of the emulsion and additives.
3. **Yield:** hold-up, strainer residue, filling loss and rejects, to replace the assumed 3%.
4. **Washing:** water and solids per wash between white batches; water and lost paint per colour change, for a real plant outside the dedicated train.
5. **Tube:** material, mass and filling speed.
6. **Emissions:** volatile organics from glycol, amine and coalescent; dust after the filter.
7. **Capacity and hours:** one named plant with acrylic output stated separately.
8. **Fate of wash water and waste paint:** treatment route and preservative load.

**Next bounded deliverable:** settle with #1135 whether one waterborne paint process will carry both decorative and artists' paint. If so, write its batch recipe card (charges, times, shaft power, temperature rise, wash volumes) for a white, with the balance above as the artists' variant. A process folder should wait until the dispersion energy and a loss figure have a source.

## Source register

All sources were accessed on 2026-12-29. Facts are restated in our own form. No text, table, figure or complete recipe is reproduced.

| # | Source | Used for | Licence and reuse |
| --- | --- | --- | --- |
| 1 | J. C. Cobb, Chroma Australia, [US 7,851,545 B2, *Paint composition*](https://patents.google.com/patent/US7851545B2/en), 2010; columns read on the page scan | Formulation by function, order of steps | US patent. The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) say patent text is typically not subject to copyright |
| 2 | A. F. Santini, Binney & Smith, [US 5,276,075, *Washable acrylic paint*](https://patents.google.com/patent/US5276075A/en), 1994 | Emulsion solids, pigment limit, mixing times of a craft paint | As 1 |
| 3 | NIST, [BEES documentation, *Generic Latex Paint Products*](https://ws680.nist.gov/Bees/ProductListFiles/Generic%20Latex%20Paint%20Products.pdf), PDF dated 2010, PDF page numbers | Plant-average energy | US government publication. [NIST](https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications) states that works of its employees are not subject to copyright in the United States; foreign rights may apply |
| 4 | US EPA, [*Development Document … Paint Formulating and the Ink Formulating Point Source Categories*](https://19january2021snapshot.epa.gov/sites/static/files/2020-02/documents/paint-formulating_ink-formulating_dd_1975.pdf), EPA 440/1-75/050-a, July 1975, printed page numbers | Cleanup water, reuse of tubs and wash water | US government report issued by the agency; survey data date from the early 1970s. Facts only |
| 5 | [US 8,216,355 B2, *Ink, ink jet recording method, ink cartridge, and ink jet recording apparatus*](https://patents.google.com/patent/US8216355B2/en), 2012 | Energy figure shown as not transferable | As 1 |
| 6 | C. Kreul, [*How is SOLO GOYA Triton Acrylic made?*](https://farben-blog.c-kreul.de/en/farben-blog/blog/kreul-insights/2022/5/25/how-is-solo-goya-triton-acrylic-made), company page | Batch size, number of shades, dissolver, straining | Copyright of the company, no open licence. Single facts only |
| 7 | Tri-Art Manufacturing, [*Our history*](https://www.tri-art.ca/pages/our-history), company page | Combined monthly volume | As 6 |
| 8 | Winsor & Newton, [*A guide to using oil colour*](https://www.winsornewton.com/education/a-guide-to-using-oil-colour), company page | Mill type for oil colour | As 6 |
| 9 | Royal Talens, [*Rembrandt Acrylic Colour Tube 40 ml*](https://www.royaltalens.com/products/rembrandt-acrylic-colour-tube-40-ml), product page | Tube size on sale | As 6 |
| 10 | ASTM, [D5098, *Standard Specification for Artists' Acrylic Dispersion Paints*](https://store.astm.org/d5098-16.html), public abstract only | Existence and scope of the standard | Copyright of ASTM. The standard was not read |
| 11 | [16 CFR 1500.14](https://www.ecfr.gov/current/title-16/section-1500.14), paragraph (b)(8) | US labelling rule for art materials | US federal regulation, public domain |
| 12 | S. Anchawale, M. Raghav Rao and Y. Nerkar, *J. Print Media Technol. Res.* 9(4), 217–227 (2020), [doi:10.14622/JPMTR-2007](https://doi.org/10.14622/JPMTR-2007) | **Set aside**; no value used | Free to read; no reuse licence found |
| 13 | US EPA, [AP-42, section 6.4, *Paint and Varnish*](https://www.epa.gov/sites/default/files/2020-10/documents/c06s04.pdf), 1983, reformatted 1995 | Pigment dust factor | US government publication. Facts only |
| 14 | [29 CFR 1910.1000](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1000.xml), Table Z-1, 2023 edition | TiO2 dust limit | US federal regulation, public domain |

**Read or named but not used for numbers.** The [Utrecht brochure](https://cdn.dick-blick.com/pdfs/PLbrochures/Utr-ArtistsAcrylics.pdf) linked in #854 is a copyrighted vendor document. It shows that a range of artists' acrylics including a titanium white is sold, and gives no process data. The [Ullmann article](https://doi.org/10.1002/14356007.a03_143.pub3) named in #854 is a discovery pointer only; nothing from it is used.
