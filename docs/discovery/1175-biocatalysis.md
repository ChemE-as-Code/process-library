# Immobilised biocatalyst (dry lipase on a macroporous resin)

[Issue #1175](https://github.com/ChemE-as-Code/process-library/issues/1175) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed*

Numbers in parentheses point to the source register, which records the licence and the reuse limit of
each source. Every figure below is either marked *calculated* from a cited figure, marked **ASSUMED**
(our choice, not a sourced value) or marked **OPEN** (not available to us). Nothing is taken from an
encyclopedia or a licensed inventory database.

## The product this brief adds

The encyclopedia records listed on #1175 are technology chapters, not product chapters: they describe
how a biocatalyst is held in a reactor. The library already covers the *soluble* enzyme as a saleable
good — [#969](969-enzyme-production.md) selects a liquid cellulase concentrate and
[#971](971-glucoamylase.md) a liquid glucoamylase. The product that is missing is the step after
those: **a dry, carrier-bound biocatalyst, sold by the kilogram, that a customer loads into a column
and reuses.**

**Proposed product.** Free-flowing dry immobilisate consisting of a macroporous polymer carrier with a
lipase adsorbed in its pores.

| Property | Proposed specification | Where it comes from |
| --- | --- | --- |
| Carrier | Macroporous poly(meth)acrylate crosslinked with divinylbenzene, average pore radius 100–200 Å, total surface area 25–150 m²/g (N₂ adsorption), particles 100–1,000 µm and preferably 100–500 µm for column use (1, "Resin"); alternatively a macroporous weak anion exchanger with amine groups, more than 90 % of particles 100–1,000 µm and preferably 200–400 µm (2, col. 2) | Both patents, in our own words |
| Hydrolytic load | Offered at **5,000–50,000 LU/g of dry carrier** (2, col. 2). One LU liberates 1 µmol of titratable butyric acid per minute from tributyrin at 30 °C and pH 7.0 (1, assay section) | (2) states the range as the useful loading interval |
| Moisture | **2–40 wt% water, preferably 5–20 wt%** in the dried preparation (2, col. 3); the worked example lands at 8.0–9.5 wt% (2, Example 1) | (2) |
| Activity claim on the product | Interesterification activity, reported in the patents as BIU/g (batch interesterification units) measured by palmitic-acid incorporation into triolein (1, assay section) | Assay definitions only; no commercial grade is claimed |

**Deployment evidence (fixed bed, not plant capacity).** (1, Example 2) runs 4.5 g of the Mucor
immobilisate in a 1.5 cm column at 60 °C on a substrate of 71 % refined soybean oil and 29 % lauric
acid, holding incorporation at 14 ± 1 % by lowering the flow as the bed decays, and reports a
**half-life of about 1,800 h at 60 °C**. That is the constant-conversion policy the issue's scope note
describes, demonstrated at laboratory column scale. **No plant capacity, annual output or commercial
grade is verified here; the issue's "deployment unverified" line stands.** A pilot report of a 300 kg
interesterification reactor was seen in a search summary but not read, so it is not used.

## Functional unit and boundary

The functional unit is **1 t of dry immobilisate at 8.2 wt% water**, the pH 6.0 row of (2, Example 1),
leaving the sieving and packing station. At the offered load of that example this tonne carries
**16,200–17,600 LU/g** (*calculated* below), inside the range of (2).

| | Contents |
| --- | --- |
| **In** | Water-moist carrier resin as received, enzyme concentrate as purchased, dissolution and wash water, pH adjustment chemical (caustic or acid, amount **OPEN**), electricity and dryer heat |
| **Inside** | Carrier pre-wash and pH adjustment, enzyme dissolution, contacting (stirred, a few hours, near-ambient), filtration, water washing, vacuum or fluid-bed drying, sieving, packing |
| **Out** | Dry immobilisate; spent contacting liquor and wash water carrying unbound enzyme solids, to treatment; dryer vapour; carrier fines from sieving (quantity **OPEN**) |
| **Outside** | **Fermentation and recovery of the enzyme itself ([#969](969-enzyme-production.md), [#971](971-glucoamylase.md)) — the concentrate is purchased at this gate.** Also carrier manufacture ([#1051](1051-ion-exchange-resins.md) is the nearest library entry), strain development, the customer's column and its substrate, wastewater treatment, packaging manufacture and distribution |

The carrier and the enzyme are both bought in. This process is a formulation, not a fermentation, and
that is what separates it from #969 and #971.

## Material balance per tonne of product

Basis: (2, Example 1), pH 6.0 row, scaled by 1,000 kg / 9.56 g = **104.6 kg per gram of the example**.
The example contacts 2.0 g of lipase at 93,000 LU/g, dissolved in 20 mL of water, with 10 g of
water-washed anion-exchange resin of 8.5 g dry weight, for 4 h at about 5 °C, then filters, washes
with water and dries overnight in vacuum at room temperature, giving 9.56 g of product at 8.2 wt%
water. The filtrate before washing retains 10–17 % of the offered 186,000 LU, so **83–90 % of the
offered activity is adsorbed** (*calculated* from (2, Example 1)).

| Stream | kg per t of product | Basis |
| --- | ---: | --- |
| Moist carrier in | 1,046 | *calculated*: 10 g moist per 9.56 g product; it carries 157 kg of water, since 8.5/10 g is dry (2, Example 1) |
| Carrier, dry | 889 | *calculated*: 8.5 × 104.6 |
| Enzyme concentrate in, as purchased | 209 | *calculated*: 2.0 × 104.6. Taken as water-free (**ASSUMED**; (2) does not say whether the 93,000 LU/g preparation is a powder or a liquid) |
| Dissolution water in | 2,092 | *calculated*: 20 mL × 104.6 at 1.0 kg/L |
| Wash water in | 8,891 | **ASSUMED** from (2, Example 3), which washes with 2 × 25 mL per about 5 g of dry resin, i.e. 10 kg water per kg of dry carrier. (2, Example 1) only says "a small amount". An industrial wash ratio is **OPEN**; (2, Example 2) implies about 6 kg/kg |
| **Total in** | **12,238** | |
| Dry immobilisate out | 1,000 | 918 kg of dry matter and 82 kg of water (*calculated* at 8.2 wt%) |
| Spent liquor and wash water out | 10,479 | *calculated* by difference: 10,299 kg of water and 180 kg of enzyme-preparation solids |
| Dryer vapour out | 759 | *calculated*: 841 kg of water in the drained cake less the 82 kg left in the product |
| **Total out** | **12,238** | |

**Drainage.** The drained, water-washed resin of (2, Example 2) weighs about 16 g per 8.35 g of dry
resin, i.e. 1.92 kg wet per kg of dry matter, or 48 wt% water (*calculated*). Applying the same
drainage after immobilisation (**ASSUMED**) gives a cake of 1,759 kg holding 841 kg of water.

**Loading efficiency, and the gap in it.** 83–90 % of the *activity* is adsorbed (2, Example 1), so the
tonne carries 1.95 × 10¹⁰ LU offered × 0.83–0.90 = **1.62–1.76 × 10¹⁰ LU, or 16,200–17,600 LU/g of
product** (*calculated*, assuming no loss in washing and drying, which is **ASSUMED**). By *mass*,
however, the product gains only 918 − 889 = 29 kg of dry matter over the carrier, i.e. **3.1 wt% of the
finished dry mass** (*calculated*), while 180 kg of the 209 kg of purchased preparation leaves in the
liquor. Activity and mass therefore do not tell the same story: either most of the purchased
preparation is salts, carbohydrate and stabiliser rather than enzyme protein, or the wash removes
loosely held protein that the filtrate assay had already counted as adsorbed. (2) does not resolve
this, and **the protein content of the purchased concentrate and the protein loading of the product are
OPEN.** Until they are measured, treat the mass closure above as a carrier-and-water balance with an
enzyme term carried by difference.

For comparison, (1, Example 1) reports a load of 33 LU per mg of acrylic resin (33,000 LU/g) with 99 %
of the offered lipase removed from solution, and an interesterification activity of 171 BIU/g at 60 °C
for the Mucor enzyme, against about 30 LU/mg and about 30 BIU/g on the older phenolic resins. The two
patents agree on the order of the load; they do not agree on a single recipe, and (1) uses a different
carrier.

## Drying duty

An estimate, not a design. Evaporate 759 kg of water and heat the cake from 20 to 40 °C (**ASSUMED**
vacuum dryer near 40 °C; (2) dries at room temperature in vacuum and allows fluid-bed drying,
col. 3):

- Latent heat 759 kg × 2,406 kJ/kg at 40 °C = **1,826 MJ**.
- Sensible heat (918 kg solids at an **ASSUMED** 1.5 kJ/(kg·K) and 841 kg water at 4.18) × 20 K =
  **98 MJ**.
- Total **≈ 1.9 GJ per tonne of product** (*calculated*), excluding vacuum-pump work, dryer heat loss
  and any inert-gas heating. The heat source, the dryer type, the vacuum level and the maximum product
  temperature that the enzyme tolerates are **OPEN**; (2, col. 3) only requires a drying method that
  does not reach a deactivating temperature.

Electricity for the contactor, filter, dryer and sieve is **OPEN**.

## Library links

| Library entry | Connection |
| --- | --- |
| [#969 enzyme production](969-enzyme-production.md) | Upstream. Supplies the liquid concentrate this brief buys. Its gate is the formulation tank; this brief starts there. Do not double-count fermentation inside #1175 |
| [#971 liquid glucoamylase](971-glucoamylase.md) | Second soluble-enzyme product, same split of boundaries |
| [#729 glucose syrup](729-glucose-syrup-dextrose.md), [#730 high-fructose syrup](730-high-fructose-syrup.md) | Consumers. #730 already names #1175 as the shared unit operation for immobilised glucose isomerase. A glucose-isomerase immobilisate is a different carrier and a different assay from the lipase case selected here |
| [#1610 L-aspartic acid and L-alanine](1610-aspartic-acid-alanine.md) | Consumer opened from the same chapter: immobilised whole cells rather than an adsorbed enzyme |
| [#704 isomalt](704-isomalt.md) | Consumer: an immobilised-cell column |
| [#845 amino acids](845-amino-acids-glutamate.md) | Names #1175 as the generic unit; nothing product-specific |
| [#1051 ion exchange resins](1051-ion-exchange-resins.md) | Nearest entry to carrier supply. It covers softening resins, not macroporous adsorbents; a carrier grade would need its own evidence |
| `niacin-1` | Uses an immobilised whole-cell nitrile hydratase bed (its DESIGN.md, SRC-1). A built consumer of this operation |
| `bioethanol-1`, `cellulosic-ethanol-1`, `lactic-acid-1` | Enzyme users, but all with *soluble* enzyme dosed into a vessel. They are not consumers of this product and must not be mapped to it |
| `biodiesel-1` | Rejected the lipase route on rate and enzyme cost (its DESIGN.md). Revisit only if this product gets a price and a lifetime |
| `lci/mappings.yaml` → proxy `enzyme-preparation` | The only enzyme background in the library: a screening proxy built from the glucose and power of a fermentation, with formulation and effluent not counted. **It does not cover carrier manufacture or this immobilisation step**, so it is not a proxy for a kilogram of immobilisate |
| `lci/open/` | No carrier entry. The nearest items are the acrylic and styrenic polymer estimates in `chemicals-organics-b3.yaml` and `polymers.yaml`; neither is a macroporous bead. No LCI is proposed here |

## Open points

**Keep P3, and do not open a process folder.** What is missing before an engineering model:

1. **Enzyme and protein accounting** — protein content of the purchased concentrate, protein actually
   bound, and a matched activity assay before and after drying. Without it the balance has an
   enzyme term carried by difference.
2. **An industrial recipe** — contactor size and mode, wash ratio, filter type, drying method and
   cycle. Every quantity above is a laboratory example scaled linearly, which is a screening device,
   not evidence of plant behaviour.
3. **A commercial specification** — a published grade with activity per gram, moisture, particle size
   and bulk density. The grades we could find are vendor documents or non-commercially licensed
   reviews, from which no number is taken.
4. **Capacity and lifetime in service** — plant output per year, and decay data richer than a single
   half-life, so that the constant-conversion flow policy and the staggered bed replacement described
   in the issue's scope note can be modelled.
5. **Utilities and effluent** — electricity, the dryer's heat source, and the organic load and salts of
   the roughly 10 t of liquor and wash water per tonne of product.
6. **Carrier supply** — whether a macroporous acrylic bead can be sourced or modelled at all in this
   library.
7. **Hazards. Not assessed.** Points to resolve before any design: enzyme protein is a respiratory
   sensitiser, so dust from the dried product, the sieve and the packing station needs enclosure;
   also dryer vacuum, caustic for pH adjustment and microbial growth in warm dilute liquor.

## Source register

Facts and numbers are used in our own form with their source. No tables, figures or passages are
reproduced, and no encyclopedia or licensed-database value is used anywhere in this brief.

1. [US 5,156,963 A](https://patents.google.com/patent/US5156963A/en), *Immobilization of lipase by
   adsorption on a particulate macroporous resin*, P. Eigtved, Novo Nordisk A/S, filed as
   PCT/DK88/00158 (priority 28 September 1987), granted 20 October 1992. Read from the patent-office
   facsimile. Sections used: resin description, immobilisation process, LU and BIU assay definitions,
   Example 1 (loads and activities) and Example 2 (continuous column, half-life). Patent text is
   published for disclosure; individual engineering facts only.
2. [US 4,818,695 A](https://patents.google.com/patent/US4818695A/en), *Immobilized Mucor miehei lipase
   for transesterification*, P. Eigtved, Novo Industri A/S, filed 31 July 1987 as a continuation of a
   4 September 1984 application (priority 5 September 1983), granted 4 April 1989. Read from the
   patent-office facsimile. Sections used: col. 2–3 (particle size, LU/g loading interval, pH, contact
   time, water content, drying methods), Example 1 (the balance basis), Example 2 (drained weight and
   the effect of washing) and Example 3 (wash ratio). Same reuse limit.
3. [21 CFR 184.1372](https://www.ecfr.gov/current/title-21/section-184.1372), insoluble glucose
   isomerase enzyme preparations, cited in [#730](730-high-fructose-syrup.md). Listed here as the
   regulatory pointer for a food-grade immobilisate's permitted carriers and fixing agents. **Not read
   for this brief** — the eCFR fetch was redirected — so no detail of it is relied on above.

Leads left unopened: FDA GRAS notice letters on immobilised lipase preparations (GRN 000131, 000158,
000216 and 000708 appeared in a search summary and were not read), and the Novozym 435 literature,
whose open-access review carries a non-commercial licence, so no number is taken from it. All
calculations and prose here are original.
