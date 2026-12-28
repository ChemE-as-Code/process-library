# Vitamin E (synthetic all-rac-α-tocopheryl acetate)

[Issue #1504](https://github.com/ChemE-as-Code/process-library/issues/1504) under
[#306](https://github.com/ChemE-as-Code/process-library/issues/306) and
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3 · defined brief for review.
No process ID is reserved and no `coverage.yaml` entry is proposed here. Calculation maturity and
review are **not assessed**: capacity, grade and the final boundary need a maintainer decision.

## Reference boundary

**Selected gate-to-gate chain:** purchased 2,3,6-trimethylphenol and purchased isophytol → oxidation
of the phenol to 2,3,5-trimethyl-*p*-benzoquinone and hydrogenation to 2,3,5-trimethylhydroquinone
(TMHQ) → acid-catalysed condensation of TMHQ with isophytol to all-rac-α-tocopherol → acetylation
with acetic anhydride → bulk all-rac-α-tocopheryl acetate oil at the plant gate.

Why this cut:

- It is the shortest chain that contains a *chemical* conversion of the aromatic ring and the
  isoprenoid chain into the sold molecule, so the brief can carry a closed elemental balance.
- Its aromatic feed and its acetylating agent both meet library entries that already exist (below),
  so those interfaces are purchase specifications rather than new chemistry. Isophytol does not,
  and is treated as bought in.
- One open patent, US 4,250,335, covers the whole TMHQ stage *including* the catalyst and solvent
  separation between the two steps, so the stage can be described without stitching sources (1).

**Out of scope, with the reason:**

- **Isophytol manufacture.** Isophytol (C20H40O) is a separate multistep terpenoid chain
  with no library coverage, and no source for it was collected for this brief.
  On the screening balance below it is about 53 wt% of the input mass, so including it unevidenced
  would dominate and mislead the inventory. It deserves its own candidate issue; this brief treats
  it as a purchased liquid of stated assay. The pinene/linalool interface noted in
  [1536-pinene-terpene-chemicals.md](1536-pinene-terpene-chemicals.md) is one possible upstream and
  is **OPEN**.
- **Natural tocopherol recovery from vegetable-oil deodoriser distillate** (#977, #964). That is a
  recovery and separation boundary on a refinery side stream, not a synthesis; it shares no unit
  with the chain above, has a different product mixture (α/β/γ/δ tocopherols) and a different
  allocation problem. It belongs with the oil-refining candidates.
- Feed-grade adsorbed powder and beadlet formulation. Product form is fixed here as the acetate oil;
  formulation would add a drying/encapsulation stage with its own carrier chemistry (**OPEN**).

## Route comparison for the aromatic building block

Both candidate routes end at the same C9H12O2 molecule, molar mass 152.190 kg/kmol (*calculated*,
molar masses throughout from the MIT-licensed `chemicals` package element data).

**Route A — trimethylphenol oxidation and hydrogenation (selected).**
US 4,250,335 oxidises 2,3,5- and/or 2,3,6-trimethylphenol with oxygen over a cobalt chelate
(*N,N'*-ethylenebis(salicylideneiminato)cobalt(II)) in dimethylformamide, then hydrogenates the
quinone over palladium (1, col. 2, lines 48–55; col. 4, lines 5–16). Reported conditions and results:

| Item | Reported value | Where |
| --- | --- | --- |
| Phenol in DMF | 5 to 50 wt% on DMF | (1) col. 2, lines 48–50 |
| Cobalt chelate | 1 to 15 wt% on the phenol | (1) col. 2, lines 50–52 |
| Oxidation | 20 to 100 °C, preferred 50 to 80 °C; oxygen 1 to 14 atm | (1) col. 2, lines 53–55 |
| Oxidation as run in the examples | 70 °C, oxygen at atmospheric pressure | (1) col. 4, lines 5–9 |
| Hydrogenation | 20 to 100 °C, hydrogen 1 to 15 atm | (1) col. 3, lines 19–21 |
| Hydrogenation as run | 3 atm abs, H2:quinone 1.25:1 mol/mol, 2 wt% Pd on γ-alumina, 40 °C rising to about 100 °C | (1) col. 4, lines 10–16 |
| Example I, quinone:DMF 1:3 by weight, 7.6 pbw di-*n*-butyl ether | TMHQ yield 69 wt% on quinone | (1) col. 4, lines 18–32 |
| Example 2, quinone:DMF 1:2, 5.67 pbw ether | 82 wt% | (1) col. 4, Table |
| Example 3, quinone:DMF 1:1.27, 3.55 pbw ether | 91 wt% | (1) col. 4, Table |
| Mother-liquor recycle | the crystalliser filtrate holds about 1.0 wt% TMHQ and is recycled; ultimate TMHQ recovery may then approach 100% | (1) col. 3, lines 65–66 |

The three example yields are stage yields **on the quinone**, not on the phenol: the patent gives no
conversion or selectivity for the oxidation itself, so the phenol demand per tonne of TMHQ is
**OPEN**.

**Route B — isophorone / ketoisophorone rearrangement (comparator, not selected).**
Ketoisophorone (2,6,6-trimethyl-2-cyclohexene-1,4-dione) is an isomer of TMHQ — same formula
C9H12O2 — and rearranges under acylating conditions to the TMHQ diester, which is then hydrolysed
(2). US 6,417,409 uses a boric acid / oxalic acid catalyst pair:

| Item | Reported value | Where |
| --- | --- | --- |
| Ketoisophorone : acylating agent | 1:2 to 1:3 particularly preferred | (2) col. 4, lines 20–22 |
| Solvent | solvent-free preferred; esters, hydrocarbons or ketones otherwise | (2) col. 4, lines 28–40 |
| Rearrangement temperature | −80 to +150 °C, preferred −30 to +50 °C | (2) col. 4, lines 41–45 |
| Example 1, 5.32 mol% catalyst, 3 mol Ac2O per mol ketoisophorone, 50 °C, 20 min addition + 1 h | quantitative conversion, diacetate yield and selectivity 88.2%, about 11.6% trimethylpyrocatechol diacetate | (2) col. 5, lines 16–36 |
| Example 2, 2.13 mol% catalyst, 30 °C | yield and selectivity 90.7%, by-products 8.8% | (2) col. 5, lines 40–47 |
| Example 3, 1.33 mol% catalyst | conversion only 39.7%, selectivity 85.6% | (2) col. 5, lines 50–58 |
| Example 4, 5.32 mol% catalyst, 10 to 15 °C | yield and selectivity 92.9%, by-products 6.9% | (2) col. 5, lines 61–67 |
| Diester hydrolysis | water added to the raw rearrangement mixture, the same catalyst serving as the saponification catalyst; TMHQ crystallised | (2) col. 4, lines 52–58 |
| Older acid routes it replaces | vapour-phase aromatisation 50% yield at 30% conversion; 30% yield with 5 equivalents of sulfuric acid; up to 66% with 150 mol% strong acid and 5 to 10 mol Ac2O per mol | (2) col. 1 (DE 26 46 172 C2 and Bull. Korean Chem. Soc. discussion) and col. 2, lines 2–9 |

**Choice and why.** Route A is the reference for the first model.

1. Interface: Route A's feed is 2,3,6-trimethylphenol, for which the library already has a
   `processes/trimethylphenol-1` design brief. Route B's feed is ketoisophorone, which is two
   further steps from the library's `isophorone-1` (β-isomerisation and oxidation of isophorone),
   and for neither step was evidence collected here — they are **OPEN**.
2. Acetyl accounting: Route B consumes 2 to 3 mol of acetic anhydride per mol of ketoisophorone to
   make a diester that is then hydrolysed away, so the acetyl loop and its acetic acid recovery
   would have to be modelled before any tonne-basis number means anything. Route A touches acetic
   anhydride only in the final acetylation, one mole per mole of product.
3. Evidence shape: Route A's single source gives both steps and the separation between them;
   Route B's rearrangement yields (88.2 to 92.9%) are lab GC yields on 0.1 mol charges with no
   hydrolysis yield reported, so the stage yield to isolated TMHQ is **OPEN**.

Route B is not dismissed on cost or burden. Its selectivity figures are good and it avoids the DMF
solvent loop; revisit it when `isophorone-1` can supply a ketoisophorone step.

## Condensation and acetylation

US 6,005,122 describes the industrial reaction as condensing TMHQ with isophytol in a solvent over a
Lewis acid, in particular zinc chloride, with a proton donor, in particular hydrogen chloride gas,
at elevated temperature (3, col. 1, lines 26–30). Its own contribution is recycling the zinc halide
as a concentrated aqueous solution instead of discarding it.

| Item | Reported value | Where |
| --- | --- | --- |
| Reaction temperature | 60 to 200 °C, preferably 80 to 140 °C, in particular 90 to 110 °C | (3) col. 4, lines 43–44 |
| Solvent | 1 to 10 times the weight of isophytol; heptane in all examples | (3) col. 4, lines 45–47 |
| Zinc halide | 0.04 to 0.5 parts by weight of the isophytol, more giving no advantage | (3) col. 4, lines 47–50 |
| Proton donor | mineral acids, hydrochloric acid preferred | (3) col. 4, lines 51–54 |
| Acid form | hydrogen chloride gas is preferred over aqueous acid because excess gas leaves the mixture and the acid concentration cannot run away; a high-boiling acid such as sulfuric acid favours by-products at excessive concentration | (3) col. 4, lines 60–67 |
| Example 2 charge | 1170 g heptane, 600 g TMHQ (>99% pure), 12 g tridecylamine, zinc chloride per Table 1; HCl about 20 g/h; 1210 g isophytol (98% pure) added over 1 h to the boiling mixture with water removal, then 1 h more | (3) col. 5, lines 56–67 |
| Washing and catalyst recovery | 98 to 100% of the zinc chloride recovered by three 100 ml water washes, then an aqueous methanol wash | (3) col. 6, lines 1–3 |
| Acetylation | the crude α-tocopherol esterified by refluxing with acetic anhydride | (3) col. 6, lines 4–6 |
| Acetate finishing | crude tocopheryl acetate distilled at <10⁻² mbar and about 200 to 250 °C | (3) col. 8, lines 28–30 |
| Table 1 series | yields 88 to 98% of theory, purities 94.9 to 97.8% (yields are of pure vitamin E acetate, based on TMHQ used) | (3) col. 6, Table 1, and col. 5, lines 44–46 |
| Water sensitivity | with 24 mol water per mol ZnCl2 and no water removal, only traces of α-tocopherol formed, yield below 5% | (3) col. 6, lines 59–61, and col. 7, Table 2 |
| Water tolerance | at 1.5 mol water per mol ZnCl2, water removal can be omitted: 97% yield, 97.3 and 97.5% purity | (3) col. 7, Table 3, and col. 7, lines 20–30 |
| Catalyst recycling | 10 successive batches at a mean degree of zinc chloride recycling of 78%: 97% yield, 97.9% purity, 1.0% distillation residue | (3) col. 8, Table 4, mean row, and col. 8, lines 40–47 |

Design values taken forward: none of these is a plant value. The reactor temperature, the solvent
ratio and the catalyst loading for a continuous plant are **OPEN**; the batch examples bound them.

The anhydride ratio, temperature and hold time of the acetylation are **not** given by (3), which says only that
the crude tocopherol is esterified by refluxing with acetic anhydride, so they are **OPEN**, and the screening balance below uses an
**ASSUMED** 1.15 mol acetic anhydride per mol tocopherol with the excess and the acetic acid
recovered by distillation.

### Stoichiometry (our notation, *calculated*)

- Oxidation: **C9H12O + O2 → C9H10O2 + H2O**
- Hydrogenation: **C9H10O2 + H2 → C9H12O2**
- Condensation: **C9H12O2 + C20H40O → C29H50O2 + H2O**
- Acetylation: **C29H50O2 + C4H6O3 → C31H52O3 + C2H4O2**

Molar masses used (kg/kmol): trimethylphenol 136.191, trimethylquinone 150.174, TMHQ 152.190,
isophytol 296.531, α-tocopherol 430.706, acetic anhydride 102.089, α-tocopheryl acetate 472.743,
acetic acid 60.052, water 18.015, O2 31.999, H2 2.016.

### Screening balance per tonne of all-rac-α-tocopheryl acetate

1 t of acetate on a 100% active basis is 2.11531 kmol (*calculated*). The ideal, loss-free charge is
321.93 kg TMHQ, 627.26 kg isophytol and 215.95 kg acetic anhydride, giving 1000.00 kg acetate,
38.11 kg water and 127.03 kg acetic acid; both sides total 1165.14 kg (*calculated*).

The scenario below applies the 97% of theory that (3) reports for pure vitamin E acetate on TMHQ
(col. 7, Table 3, Example 4a — that figure already spans condensation *and* acetylation), an
**ASSUMED** isophytol-to-TMHQ molar ratio of 1.02:1 and an **ASSUMED** 1.15 mol anhydride per mol
product. Every other split is **ASSUMED**.

The 1.02:1 needs its basis stated. The Example 2 charge is 1210 g of isophytol of 98% purity and
600 g of TMHQ of purity stated only as greater than 99% (3, col. 5, lines 56–67), so it fixes a
*range*, not a value: on a 100% basis the charge is 1.0143 mol isophytol per mol TMHQ if the TMHQ
is taken as pure, and 1.0246 if it is taken at the stated 99% floor (*calculated*). Taking the
gross charge masses as pure gives 1.035 mol/mol (*calculated*), an uncorrected molar ratio that
ignores both stated purities and is not used; the ratio of the gross charge masses themselves is
2.017 kg/kg (*calculated*), which is not a molar ratio at all. The 1.02:1
adopted here sits inside that calculated range but is a chosen value, hence **ASSUMED**; the
isophytol excess a plant would actually run is **OPEN**.

| Stream | kg per t acetate | Basis |
| --- | ---: | --- |
| In, TMHQ (100% basis) | 331.89 | 97% of theory on TMHQ (3) |
| In, isophytol (100% basis) | 659.59 | **ASSUMED** 1.02 mol/mol TMHQ |
| In, acetic anhydride | 248.34 | **ASSUMED** 1.15 mol/mol product |
| Out, α-tocopheryl acetate | 1000.00 | Basis |
| Out, reaction water | 38.11 | One mole per mole condensed |
| Out, acetic acid | 127.03 | One mole per mole acetylated |
| Out, recovered excess anhydride | 32.39 | **ASSUMED** fully recovered |
| Out, heavy residue and losses | 42.29 | By difference; composition **OPEN** |

Both sides total **1239.82 kg**. Carbon, hydrogen and oxygen close by construction because the
residue is taken as the unconverted TMHQ (9.96 kg) and isophytol (32.33 kg) carried into it without
further water loss — that is a placeholder, not a chemistry claim. The real residue contains
by-products of the condensation; (3) reports distillation residues of 0.5 to 2.2% across its
recycle series (col. 8, Table 4), which is not the same quantity as this lump. The zinc chloride and
hydrogen chloride are catalytic and do not appear: their make-up rate is **OPEN** and, with 78%
mean recycling reported over ten batches (col. 8, Table 4), is the main inorganic effluent term.

TMHQ stage, ideal and per tonne of TMHQ (*calculated*): 894.87 kg trimethylphenol, 210.26 kg oxygen
and 13.25 kg hydrogen in; 1000 kg TMHQ and 118.37 kg water out (both sides 1118.38 kg, the 0.01 kg
difference being molar-mass rounding). Actual demand needs the oxidation conversion and selectivity,
which are **OPEN**; only the hydrogenation-stage yields of 69 to 91 wt% on the quinone are evidenced (1).

## Interfaces to existing library entries

No `coverage.yaml` entry matches this product: `coverage.yaml` was searched for *tocopherol*,
*vitamin E* and *isophytol* and has none. The nearest entries are `vitamin-b12` and
`thiamine chloride hydrochloride`, which are unrelated routes, and the taxonomy still has no
vitamins family (noted in the thiamine entry). No folder is created and no entry is added here.

- `processes/trimethylphenol-1` — 2,3,6-trimethylphenol by ortho-methylation of *m*-cresol, itself a
  design brief without a flowsheet. It is the feed interface for Route A. Not edited.
- `processes/isophorone-1` — isophorone by acetone self-condensation, a modelled 40 kt/a plant. It
  is the head of Route B but is two unevidenced steps away from ketoisophorone. Not edited.
- `processes/acetic-anhydride-1` — acetic anhydride by the ketene route. It is the acetylating agent
  interface, and its product acetic acid returns to the same family. Not edited.
- Isophytol and the tocopherols have no entry in `chemicals/chemicals.yaml` and no library
  producer; treat isophytol as a purchased specification of stated assay.
- `coverage.yaml` already carries an unranked `trimethylphenol` entry that records issue #1503 as
  having no covering process and `trimethylphenol-1` as a design brief for the cresol-methylation
  variant only, so Route A's upstream is an already-recorded gap rather than a new one.

## Safety and effluent

- **Zinc chloride.** The condensation catalyst. US 6,005,122 states plainly that the customary use
  of relatively large amounts of zinc chloride causes great wastewater problems, that the Lewis acid
  is deactivated by the water formed in the reaction, and that recycling a 20 to 60 wt% aqueous
  solution gave poor yields while drying it to a powder is uneconomic (3, col. 1, lines 41–56). Any
  model must therefore carry both a zinc-bearing aqueous stream and the energy of reconcentrating
  it (the examples use an evaporator, col. 8, lines 34–39). OSHA lists zinc chloride fume at a
  1 mg/m³ 8-hour limit (4).
- **Hydrogen chloride.** Fed as a gas at about 20 g/h in the examples (3, col. 5, lines 63–64);
  OSHA lists it as a ceiling value of 5 ppm, 7 mg/m³ (4). It sets the materials of construction for
  the reactor and the vent, and the chloride load of the wash water.
- **Heptane.** The reaction solvent, 1170 g per 600 g TMHQ in the examples. OSHA limit 500 ppm,
  2000 mg/m³ (4). A boiling, HCl-sparged hydrocarbon under reflux needs inerting and an ignition
  review; the vapour and the water separator vent are the exposure points.
- **Acetic anhydride.** OSHA limit 5 ppm, 20 mg/m³ (4). Acetylation releases one mole of acetic acid
  per mole of product — 127 kg/t on the balance above — which is the main organic effluent or
  recovery stream.
- **Dimethylformamide** (Route A oxidation solvent) carries an OSHA limit of 10 ppm, 30 mg/m³ with a
  skin notation (4). US 4,250,335 recovers it by water washing in a scrubber column and
  fractional distillation, recycling both the water and the DMF (1, col. 3, lines 45–50). The
  wash water is the DMF-bearing stream.
- Hydrogen and oxygen are both handled in the TMHQ stage; the hydrogenation is noted as exothermic
  with the temperature rising from 40 to about 100 °C without external cooling (1, col. 4,
  lines 15–16), so the runaway case is a real one.
- The product acetate is itself a distillation at <10⁻² mbar and 200 to 250 °C (3, col. 8,
  lines 29–30): a thermal-stability and vacuum-integrity question that no source here answers.

## Next deliverable

A **block flow diagram** for review, with three blocks — TMHQ synthesis, condensation, acetylation
and finishing — and the catalyst, solvent and acetyl loops drawn as explicit recycles rather than
hidden inside the blocks. To draw it with any honesty, these are needed first:

1. The oxidation conversion and selectivity of 2,3,6-trimethylphenol to the quinone, and the phenol
   demand per tonne of TMHQ. Both **OPEN**.
2. The isolated-TMHQ yield of the crystallisation and the filtrate recycle at scale; (1) claims
   recovery approaching 100% only in a flow-scheme description.
3. The acetylation recipe: anhydride ratio, temperature, time, catalyst (if any), and whether the
   acid is recovered as acid or as anhydride. All **OPEN**.
4. The zinc chloride make-up and purge rates for a continuous plant and the zinc concentration of
   the discharged water, against a local limit. **OPEN**.
5. Capacity, site and grade. All **ASSUMED** absent. No openly licensed world- or plant-capacity
   figure for synthetic vitamin E was found for this brief, so no capacity is stated.
6. A property basis: the acetate, isophytol and tocopherol are high-boiling, thermally sensitive
   liquids with no vapour-pressure or VLE data collected here. Nothing below a literature search
   should be assumed.

Grade, boundary and the Route A/Route B choice need maintainer review before any `coverage.yaml`
entry, process folder or model is opened. No 3D work is proposed.

## Source register

1. **US 4,250,335** (1981), *Preparation of 2,3,5-trimethylhydroquinone* —
   [PDF](https://patentimages.storage.googleapis.com/pdfs/US4250335.pdf). Full text read from the
   scan; cited by column and line. US patent text; used for numbers. Columns 2, 3 and 4 were read
   in full, the claims only in part.
2. **US 6,417,409 B1** (2002), *Process for the production of 2,3,5-trimethylhydroquinone diesters* —
   [PDF](https://patentimages.storage.googleapis.com/pdfs/US6417409.pdf). Full text read from the
   scan; cited by column and line. US patent text; used for numbers. Its own citations of
   DE 26 46 172 C2, DE-OS 2 149 159, DE-OS 196 27 977 and Bull. Korean Chem. Soc. 1991, 12, 253 are
   reported as that patent reports them; those documents were not read.
3. **US 6,005,122** (1999), *Preparation of α-tocopherol or α-tocopheryl acetate by reacting
   trimethylhydroquinone and phytol or isophytol, with recycling of the zinc halide condensation
   catalyst* —
   [PDF](https://patentimages.storage.googleapis.com/pdfs/US6005122.pdf). Full text read from the
   scan; cited by column and line. US patent text; used for numbers.
4. **29 CFR 1910.1000, Table Z-1** — read 2026-12-28 as XML from the eCFR API
   (`https://www.ecfr.gov/api/versioner/v1/full/2026-01-01/title-29.xml?part=1910&section=1910.1000`).
   US federal regulation, public domain. Rows used: acetic anhydride, dimethylformamide,
   heptane (*n*-heptane), hydrogen chloride, zinc chloride fume.
5. **`chemicals` Python package** (MIT), element data, used only to compute the molar masses listed
   above. No value is reproduced from it.
6. [**Phenol Derivatives**, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a19_313)
   and the Ullmann *Vitamins* chapter it cross-refers to — **not accessed**. They enter this brief
   only through the issue description, as the pointer that named the trimethylphenols as vitamin E
   starting materials. No encyclopedia text, table, figure or value is used or reproduced.

Everything above is either a cited fact in our own words, a *calculated* quantity from the
stoichiometry and molar masses given, or marked **ASSUMED** or **OPEN**. No third-party text,
table or figure is reproduced.
