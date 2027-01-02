---
stage: design-brief/v1
issue: 1175
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: catalysts
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Immobilised biocatalyst (dry lipase on a macroporous resin)

[Issue #1175](https://github.com/ChemE-as-Code/process-library/issues/1175) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed*

Numbers in parentheses point to the source register, which records the publisher, the licence status
and the reuse limit of each source. Every figure below is either marked *calculated* from a cited
figure, marked **ASSUMED** (our choice, not a sourced value) or marked **OPEN** (not available to us).
Nothing is taken from an encyclopedia or a licensed inventory database. Every number used below comes
from a source whose reuse status is recorded in the register as permitting it: the two US patents
(1, 2), whose text is not under copyright, and the MIT-licensed `chemicals` package (4).

## The product this brief adds

The encyclopedia records listed on #1175 are technology chapters, not product chapters: they describe
how a biocatalyst is held in a reactor. The library already covers *soluble* enzymes as saleable goods
— [#969](969-enzyme-production.md) selects a liquid *Trichoderma reesei* cellulase concentrate and
[#971](971-glucoamylase.md) a liquid *Aspergillus niger* glucoamylase. What is missing is the product
*form* those two do not cover: **a dry, carrier-bound biocatalyst, sold by the kilogram, that a
customer loads into a column and reuses.** The enzyme selected here is a *Mucor miehei* (Rhizomucor)
lipase, which is neither of those two enzymes; **#969 and #971 are not suppliers of this feed**, they
are the library's precedents for how an enzyme product is bounded and specified.

**Proposed product.** Free-flowing dry immobilisate consisting of a macroporous polymer carrier with a
lipase adsorbed in its pores.

| Property | Proposed specification | Where it comes from |
| --- | --- | --- |
| Carrier | Macroporous poly(meth)acrylate crosslinked with divinylbenzene, average pore radius 100–200 Å, total surface area 25–150 m²/g (N₂ adsorption), particles 100–1,000 µm and preferably 100–500 µm for column use (1, heading "Resin"); alternatively a macroporous weak anion exchanger with amine groups, more than 90 % of particles 100–1,000 µm and preferably 200–400 µm (2, col. 2) | Both patents, in our own words |
| Hydrolytic load | Offered at **5,000–50,000 LU/g of dry carrier** (2, col. 2). One LU liberates 1 µmol of titratable butyric acid per minute from tributyrin at 30 °C and pH 7.0, with gum arabic as emulsifier (1, heading "Assays for activity of soluble lipase (LU)") | (2) states the range as the useful loading interval |
| Moisture | **2–40 wt% water, preferably 5–20 wt%** in the dried preparation (2, col. 3); the worked example lands at 8.0–9.5 wt% (2, Example 1) | (2) |
| Activity claim on the product | Interesterification activity, reported in the patents as BIU/g (batch interesterification units) measured by palmitic-acid incorporation into triolein (1, heading "Acidolysis activity of immobilized lipase (BIU)") | Assay definitions only; no commercial grade is claimed |

**Deployment evidence (fixed bed, not plant capacity).** (1, Example 2, col. 3, l. 59–67 and col. 4,
l. 1–7) runs 4.5 g of the Mucor immobilisate in a water-jacketed column of 1.5 cm internal diameter at
60 °C on a substrate of 71 % highly refined soybean oil and 29 % analytical-grade lauric acid, holding
incorporation at 14 ± 1 % by lowering the flow as the bed decays, and reports a **half-life of about
1,800 h at 60 °C** (1, col. 4, l. 30–31). That is the constant-conversion policy the issue's scope note
describes, demonstrated at laboratory column scale. **No plant capacity, annual output or commercial
grade is verified here; the issue's "deployment unverified" line stands.** A pilot report of a 300 kg
interesterification reactor was seen in a search summary but not read, so it is not used.

## Functional unit and boundary

The functional unit is **1 t of dry immobilisate at 8.2 wt% water**, the pH 6.0 row of (2, Example 1),
leaving the sieving and packing station. That example offers **about 21,900 LU per gram of dry
carrier** (*calculated*: 186,000 LU / 8.5 g), inside the 5,000–50,000 LU/g of dry carrier of
(2, col. 2). The activity retained is a separate figure on a different basis: an estimated
**16,100–17,500 LU per gram of finished product** (*calculated* below, under an **ASSUMED** lossless
wash and drying).

| | Contents |
| --- | --- |
| **In** | Water-moist carrier resin as received, freeze-dried lipase powder as purchased, dissolution and wash water, pH adjustment chemical (caustic or acid, amount **OPEN**), electricity and dryer heat |
| **Inside** | Carrier pre-wash and pH adjustment, enzyme dissolution, contacting (stirred, a few hours, near-ambient), filtration, water washing, vacuum or fluid-bed drying, sieving, packing |
| **Out** | Dry immobilisate; spent contacting liquor and wash water carrying unbound enzyme solids, to treatment; dryer vapour; carrier fines from sieving (quantity **OPEN**) |
| **Outside** | **Fermentation, recovery, diafiltration and freeze-drying of the lipase itself — the powder is purchased at this gate. No library entry supplies it:** [#969](969-enzyme-production.md) is a cellulase and [#971](971-glucoamylase.md) a glucoamylase, so an upstream model for *this* enzyme is **OPEN**. Also carrier manufacture ([#1051](1051-ion-exchange-resins.md) is the nearest library entry), strain development, the customer's column and its substrate, wastewater treatment, packaging manufacture and distribution |

The carrier and the enzyme are both bought in. This process is a formulation, not a fermentation, and
that is what separates it from #969 and #971 — which produce different enzymes, by fermentation, and
neither of which feeds this process.

## Material balance per tonne of product

Basis: (2, Example 1, col. 6, l. 13–32 and its result table, col. 6), pH 6.0 row, scaled by
1,000 kg / 9.56 g = **104.6 kg per gram of the example**. The example contacts 2.0 g of *Mucor miehei*
lipase at 93,000 LU/g, dissolved in 20 mL of water, with 10 g of water-washed Duolite ES 562 anion
exchange resin of 8.5 g dry weight, for 4 h at about 5 °C, then filters, washes with a small amount of
water and dries overnight in vacuum at room temperature, giving 9.56 g of product at 8.2 wt% water.
The filtrate before washing holds 10–17 % of the offered 186,000 LU, so **83–90 % of the offered
activity leaves the drained liquor** (*calculated* from (2), col. 6, l. 25–28).

The 93,000 LU/g preparation is described in the same patent as *Mucor miehei* lipase "diafiltrated,
and freeze-dried" (2, Example 9, col. 10, l. 66–68), so taking it as a dry powder is **sourced**, not
assumed; the residual moisture of a freeze-dried powder is **OPEN** and is taken as negligible
(**ASSUMED**).

| Stream | kg per t of product | Basis |
| --- | ---: | --- |
| Moist carrier in | 1,046 | *calculated*: 10 g moist per 9.56 g product; it carries 157 kg of water, since 8.5 of the 10 g is dry (2, col. 6, l. 18–20) |
| Carrier, dry | 889 | *calculated*: 8.5 × 104.6 |
| Freeze-dried lipase powder in, as purchased | 209 | *calculated*: 2.0 × 104.6 (2, col. 6, l. 17) |
| Dissolution water in | 2,088 | *calculated*: 20 mL × 104.6 at 998.2 kg/m³ (4) |
| Wash water in | 8,875 | **ASSUMED** from (2, Example 3, col. 7, l. 22–28), which washes with 2 × 25 mL per about 5 g of dry resin, i.e. 9.98 kg water per kg of dry carrier (*calculated* at 998.2 kg/m³, (4)). (2, col. 6, l. 28–29) only says "a small amount". An industrial wash ratio is **OPEN**; (2, Example 2, col. 6, l. 63) implies about 6 kg/kg |
| **Total in** | **12,218** | |
| Dry immobilisate out | 1,000 | 918 kg of dry matter and 82 kg of water (*calculated* at 8.2 wt%) |
| Spent liquor and wash water out | 10,459 | *calculated* by difference: 10,279 kg of water and 180 kg of powder-derived solids |
| Dryer vapour out | 759 | *calculated*: 841 kg of water in the drained cake less the 82 kg left in the product |
| **Total out** | **12,218** | |

**Drainage.** The drained, water-washed resin of (2, Example 2, col. 6, l. 46–51) weighs about 16 g per
8.35 g of dry resin, i.e. 1.92 kg wet per kg of dry matter, or 48 wt% water (*calculated*). Applying
the same drainage after immobilisation (**ASSUMED**) gives a cake of 1,759 kg holding 841 kg of water.

### Protein balance and loading efficiency

Neither patent reports a protein content or a specific activity in LU per mg of protein: the word
*protein* does not occur anywhere in either text as we read it, and every load they report is an
activity load. The protein balance below is therefore **ASSUMED** on three stated cases, bounded by
one *calculated* result that holds in all three.

**The bound that does not depend on an assumption.** The product's dry matter exceeds the dry carrier
by 918 − 889 = **28.9 kg per tonne** (*calculated* from (2), col. 6, l. 20 and the pH 6.0 row of its
result table). Everything the carrier gained — enzyme protein, carbohydrate, stabiliser and any
retained salt — sits inside that 28.9 kg. Hence, whatever the composition of the powder:

- **Protein in the product ≤ 28.9 kg/t = ≤ 2.9 wt% of the product, ≤ 3.2 wt% of its dry matter**
  (*calculated*).
- Taking the activity that left the liquor as the activity in the product (**ASSUMED**: no loss in
  washing and drying), the tonne carries 1.946 × 10¹⁰ LU × 0.83–0.90 = **1.62–1.75 × 10¹⁰ LU, or
  16,100–17,500 LU/g of finished product** (*calculated*). This is not the quantity to compare with the
  5,000–50,000 LU/g interval of (2, col. 2), which is activity *offered* per gram of *dry carrier*; on
  that basis the example stands at 186,000 / 8.5 ≈ **21,900 LU/g of dry carrier** (*calculated*),
  inside the interval.
- Dividing the two gives a *lower* bound on the specific activity of the bound enzyme of
  **≥ 560–610 LU per mg of protein** (*calculated*), and, since the powder assays 93,000 LU/g, an
  *upper* bound on its protein content of **≤ 15–17 wt%** (*calculated*: 28.9 / (209 × 0.83…0.90)).

**The three cases.** Let *p* be the protein mass fraction of the purchased powder and assume protein
leaves the liquor in the same proportion as activity, 83–90 % (**ASSUMED**; the patents measure
activity, not protein).

| Case | *p*, protein in the powder | Protein offered, kg/t | Hypothetical protein bound at 83–90 % efficiency, kg/t | Hypothetical binding against the 28.9 kg/t dry-matter gain | Maximum feasible protein loading efficiency, 28.9 kg/t / protein offered |
| --- | ---: | ---: | ---: | --- | ---: |
| **A** — all of the dry-matter gain is enzyme protein (**ASSUMED**) | 15–17 % (*calculated* bound) | 32.1–34.8 (*calculated*: 28.9/0.90 to 28.9/0.83) | 28.9 | closes by construction | 83–90 % (limit reached by construction) |
| **B** — a half-protein powder (**ASSUMED** 50 wt%) | 50 % | 105 | 87–94 | 58–65 kg/t too much | ≤ 28 % |
| **C** — a pure protein powder (**ASSUMED** 100 wt%) | 100 % | 209 | 174–188 | 145–159 kg/t too much | ≤ 14 % |

**How to read the last three columns.** They hold two different calculations. The *hypothetical
protein bound* applies the assumed 83–90 % efficiency to the protein offered; it is a test of that
assumption, not a prediction. In cases B and C it exceeds the 28.9 kg/t by which the dry matter grew,
so protein cannot bind at 83–90 % efficiency in either case. The *maximum feasible protein loading
efficiency* does not use the 83–90 %: it divides the whole 28.9 kg/t dry-matter gain by the protein
offered, 28.9 / 104.5 = 27.6 % in case B (the table rounds the 104.5 kg/t offer to 105) and 28.9 / 209 = 13.8 % in case C (*calculated*). These are
upper limits, not estimates: any carbohydrate, stabiliser or salt in the gain lowers the real
efficiency further. In case A the two calculations coincide, because that case assumes that the whole
gain is protein and sets the protein offered from the 83–90 %.

**Which case the patent points to.** In its own description (2, col. 4, l. 53–62) the patent makes two
statements, which we restate in our own words: that the immobilisate can be made straight from a
rather crude lipase product, unlike the prior art which needed a purified one; and that the impurities
the prior art removed do not bond to the weak anion exchange resin, leaving instead with the spent
lipase solution and the wash water. A crude powder whose impurities are not retained is case A: a
low-protein powder of which essentially only the protein stays on the carrier. The patent also states
(2, col. 5, l. 10–11) that lipase already on the carrier does not come off readily and that almost no
lipase activity turns up in the wash water, which closes the other route to cases B and C. Against
that, the same patent shows that washing raises the interesterification activity of the product and
concludes that the wash is needed to take off unbound lipase (2, Example 2, col. 6, l. 61–64 and its
result table). The two are reconcilable — adsorbed lipase stays, lipase merely carried in the drained
liquor is washed out — but the second means the filtrate assay overstates what is adsorbed by an
amount the patent does not quantify, so the 83–90 % is an **upper bound** on the activity loading
efficiency.

**What this means for a model.** Take case A as the working estimate — it closes on measured mass and
the patent's own account of a crude feed supports it — i.e. **29 kg of enzyme protein per tonne of
product (2.9 wt% of the product, 3.3 kg per 100 kg of dry carrier), at a protein loading efficiency of
83–90 %**, with 3.2–5.9 kg/t of protein lost to the liquor and a powder that is 83–85 wt% non-protein
(**ASSUMED**, bounded as *calculated* above). The purchased-powder demand is 209 kg/t in every case,
because the recipe fixes it; what the cases change is the protein throughput and the protein in the
effluent. Carry cases B and C as the downside: the protein leaving in the liquor and wash water rises
from 3.2–5.9 kg/t in case A to at least 76 kg/t in case B and at least 180 kg/t in case C (*calculated*:
protein offered minus the 28.9 kg/t that the product's mass can hold). That comparison covers
**protein discharge only**. The powder-derived solids in the effluent are about 180 kg/t in every case,
because the mass balance fixes them; the cases differ in how much of those solids is protein. The
organic fraction of the non-protein remainder is unknown, so the **total organic load of the effluent,
and how it differs between the cases, is OPEN**. A protein assay on the powder, on the filtrate, on the
wash water and on the finished product settles the protein split; that measurement is **OPEN** and is
open point 1 below. No value in this subsection comes from outside (1), (2) and (4).

For comparison, (1, Example 1 table, col. 3–4, Mucor row) immobilises 2.6 g of a 112 LU/mg lipase
preparation on 8.5 g of dry Lewatit E 2001/85 at pH 6.1 for 21 h, removes 99 % of the offered activity
from solution and reports a load of 33 LU per mg of resin and 171 BIU/g at 60 °C — a closed activity
balance (*calculated*: 2,600 mg × 112 LU/mg × 0.99 / 8,500 mg = 34 LU/mg, against the patent's 33).
The same table gives about 30 LU/mg and about 30 BIU/g on the older phenolic resins. (1) reports no
product mass, so it cannot be used to check the protein question above. The two patents agree on the
order of the activity load; they do not agree on a single recipe, and (1) uses a different carrier.

## Drying duty

An estimate, not a design. Evaporate 759 kg of water and heat the cake from 20 to 40 °C (**ASSUMED**
vacuum dryer near 40 °C; (2, col. 3) dries at room temperature in vacuum and allows fluid-bed drying):

**Property provenance.** Each water property below is computed here from the IAPWS-95 formulation as
implemented in the `chemicals` package (4), not taken from a handbook or a licensed database. The
version, the functions called and the underlying work are recorded in register entry (4).

| Property | Value used | How it was obtained |
| --- | ---: | --- |
| Enthalpy of vaporisation of water at 40 °C | 2,405.98 kJ/kg | *calculated* (4): saturated-vapour minus saturated-liquid enthalpy at *T* = 313.15 K, from `iapws95_Psat`, `iapws95_rhol_sat`, `iapws95_rhog_sat` and *h* = *RT*(1 + τ(φ⁰_τ + φʳ_τ) + δφʳ_δ) using `iapws95_dA0_dtau`, `iapws95_dAr_dtau`, `iapws95_dAr_ddelta`. Saturation pressure at that temperature is 7,384.9 Pa, i.e. the assumed dryer runs at about 7.4 kPa |
| Mean specific heat of liquid water, 20–40 °C | 4,181 J/(kg·K) | *calculated* (4): mean of `iapws95_properties(T, 101325)` isobaric *C*ₚ at 293.15, 303.15 and 313.15 K (4,184.1, 4,179.8 and 4,179.4) |
| Density of liquid water at 20 °C, used for the volumetric charges of the balance above | 998.21 kg/m³ | *calculated* (4): `iapws95_properties(293.15, 101325)` |
| Specific heat of the dry immobilisate | 1.5 kJ/(kg·K) | **ASSUMED**; no source was read for it. The carrier is a crosslinked (meth)acrylate bead and no measured value is in our sources. A ±0.5 kJ/(kg·K) swing moves the total duty by ±9 MJ/t, i.e. ±0.5 % |

- Latent heat 759 kg × 2,405.98 kJ/kg = **1,826 MJ**.
- Sensible heat (918 kg of solids at 1.5 kJ/(kg·K) and 841 kg of water at 4.181) × 20 K = **98 MJ**.
- Total **≈ 1.9 GJ per tonne of product** (*calculated*), excluding vacuum-pump work, dryer heat loss
  and any inert-gas heating. The heat source, the dryer type, the vacuum level and the maximum product
  temperature that the enzyme tolerates are **OPEN**; (2, col. 3) only requires a drying method that
  does not reach a deactivating temperature. The 20 °C start, the 40 °C end point and the absence of
  boiling-point rise over the wet solid are **ASSUMED**.

Electricity for the contactor, filter, dryer and sieve is **OPEN**.

## Library links

| Library entry | Connection |
| --- | --- |
| [#969 enzyme production](969-enzyme-production.md) | **Not a supplier of this brief's feed.** #969 is a *T. reesei* cellulase for lignocellulose hydrolysis; this brief buys a *Mucor miehei* lipase, which no library entry makes. What #969 gives us is the boundary convention — its gate is the formulation tank, and a formulation step such as this one starts after such a gate — and a method for an enzyme product's functional unit. If an upstream lipase model is ever built, it is a new entry, not #969 |
| [#971 liquid glucoamylase](971-glucoamylase.md) | Second soluble-enzyme product, same split of boundaries. Also a different enzyme (*A. niger* glucoamylase) and likewise not a supplier here |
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

1. **Enzyme and protein accounting** — the protein balance above is bounded but not measured. Needed:
   the protein content of the purchased freeze-dried powder (bounded here at **≤ 15–17 wt%**,
   *calculated*), the protein in the filtrate and in the wash water separately, and a matched activity
   assay before and after drying. That decides between case A (a crude, low-protein powder, 29 kg of
   bound protein per tonne, 3.2–5.9 kg/t of protein to effluent) and cases B and C (a protein-rich powder
   most of which is washed out, at least 76 and at least 180 kg/t of protein to effluent). It settles the protein
   discharge, not the total organic load, which also needs the organic fraction of the non-protein
   solids (open point 5). Also **OPEN**: an upstream model for the lipase itself, since neither #969 nor #971 makes it.
2. **An industrial recipe** — contactor size and mode, wash ratio, filter type, drying method and
   cycle. Every quantity above is a laboratory example scaled linearly, which is a screening device,
   not evidence of plant behaviour.
3. **A commercial specification** — a published grade with activity per gram, moisture, particle size
   and bulk density. The grades we could find are vendor documents or non-commercially licensed
   reviews, from which no number is taken.
4. **Capacity and lifetime in service** — plant output per year, and decay data richer than a single
   half-life, so that the constant-conversion flow policy and the staggered bed replacement described
   in the issue's scope note can be modelled.
5. **Utilities and effluent** — electricity, the dryer's heat source, and the total organic load and
   salts of the roughly 10 t of liquor and wash water per tonne of product. That stream carries about
   180 kg/t of powder-derived solids in all three protein cases; the split of the non-protein part
   between organic matter and salts is unknown.
6. **Carrier supply** — whether a macroporous acrylic bead can be sourced or modelled at all in this
   library.
7. **Hazards. Not assessed.** Points to resolve before any design: enzyme protein is a respiratory
   sensitiser, so dust from the dried product, the sieve and the packing station needs enclosure;
   also dryer vacuum, caustic for pH adjustment and microbial growth in warm dilute liquor.

## Source register

Facts and numbers are used in our own form with their source. No tables, figures or passages are
reproduced, and no encyclopedia or licensed-database value is used anywhere in this brief. Each entry
below states its licence or reuse status and whether numbers were taken from it.

1. [US 5,156,963 A](https://patents.google.com/patent/US5156963A/en), *Immobilization of lipase by
   adsorption on a particulate macroporous resin*, P. Eigtved, Novo Nordisk A/S, filed as
   PCT/DK88/00158 (priority 28 September 1987), granted 20 October 1992. Read from the patent-office
   facsimile (`patentimages.storage.googleapis.com/pdfs/US5156963.pdf`), column and line numbers taken
   from the printed margin markers of that facsimile. Sections used: resin description, immobilisation
   process, LU and BIU assay definitions, Example 1 table (loads and activities) and Example 2
   (continuous column, half-life).
   **Reuse status: granted US patent.** The USPTO's terms of use state that the text and drawings of a
   US patent are typically not subject to copyright, apart from any author's notice preserved under
   37 CFR 1.71(d)–(e) or 1.84(s); none appears in this document. **Numbers are taken from it**, each
   restated in our own words with a column and line locator. Patent term and copyright are separate
   questions and nothing here turns on the patent's expiry.
2. [US 4,818,695 A](https://patents.google.com/patent/US4818695A/en), *Immobilized Mucor miehei lipase
   for transesterification*, P. Eigtved, Novo Industri A/S, filed 31 July 1987 as a continuation of a
   4 September 1984 application (priority 5 September 1983), granted 4 April 1989. Read from the
   patent-office facsimile (`patentimages.storage.googleapis.com/pdfs/US4818695.pdf`), same method for
   column and line numbers. Sections used: col. 2–3 (particle size, LU/g loading interval, pH, contact
   time, water content, drying methods), col. 4, l. 53–62 and col. 5, l. 10–11 (crude feed, impurities
   and wash water), Example 1 at col. 6 (the balance basis), Example 2 at col. 6 (drained weight and
   the effect of washing), Example 3 at col. 7 (wash ratio) and Example 9 at col. 10 (the preparation
   is diafiltrated and freeze-dried). **Reuse status: granted US patent, as for (1). Numbers are taken
   from it.**
3. [21 CFR 184.1372](https://www.ecfr.gov/current/title-21/section-184.1372), insoluble glucose
   isomerase enzyme preparations, cited in [#730](730-high-fructose-syrup.md). Listed here as the
   regulatory pointer for a food-grade immobilisate's permitted carriers and fixing agents.
   **Reuse status: US Government edition of the Code of Federal Regulations, a US Government work and
   therefore not under copyright.** It would be usable for numbers, but it was **not read for this
   brief** — the eCFR fetch was redirected — so **no number or detail of it is used above**.
4. `chemicals`, version 1.5.2, by Caleb Bell and contributors, the chemical-properties component of
   the Chemical Engineering Design Library
   ([github.com/CalebBell/chemicals](https://github.com/CalebBell/chemicals)), installed from PyPI for
   this brief. Module `chemicals.iapws`; functions called: `iapws95_Psat`, `iapws95_rhol_sat`,
   `iapws95_rhog_sat`, `iapws95_dA0_dtau`, `iapws95_dAr_dtau`, `iapws95_dAr_ddelta` and
   `iapws95_properties`. **Reuse status: MIT licence** (declared in the package metadata: `License:
   MIT`, classifier "License :: OSI Approved :: MIT License"), so its outputs may be published here.
   The method is IAPWS-95; its underlying publications — IAPWS R6-95(2018) and W. Wagner and A. Pruß,
   "The IAPWS Formulation 1995 for the Thermodynamic Properties of Ordinary Water Substance for
   General and Scientific Use", *Journal of Physical and Chemical Reference Data* **31**(2) (2002)
   387–535 — were **not read here**; the values used are the package's own output, listed with their
   conditions in the drying-duty section. No handbook, no NIST WebBook value and no DIPPR or Perry
   correlation is used: the IAPWS-95 functions were called directly for that reason, rather than a
   general property object whose default correlation for water could be a handbook fit.

Leads left unopened, and why no number comes from them:

- FDA GRAS notice letters on immobilised lipase preparations (GRN 000131, 000158, 000216 and 000708
  appeared in a search summary and were not read). **Reuse status: US Government works, not under
  copyright, so they would be usable** — they are simply unread.
- The Novozym 435 literature. The open-access review we found carries a **non-commercial (CC BY-NC)
  licence**, which this library's CC BY 4.0 publication cannot accommodate, so **no number is taken
  from it** and it is set aside rather than cited.
- Vendor product datasheets for commercial immobilised lipase grades. **Reuse status: no open licence
  found on them**, so no grade, activity, moisture or bulk density is taken from them; that is why
  open point 3 remains open.

All calculations and prose here are original.
