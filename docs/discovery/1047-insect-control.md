# Insect control: technical cypermethrin from 3-phenoxybenzaldehyde, sodium cyanide and DV acid chloride

Discovery brief for [#1047](https://github.com/ChemE-as-Code/process-library/issues/1047), under coverage tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Library priority **P3**.
**Proposed brief, unreviewed.** No process ID is reserved, no `coverage.yaml` entry is created, and design
maturity, calculation maturity and review status are **not assessed**.

Labels used throughout: **ASSUMED** is our own choice or estimate, *calculated* is arithmetic done here from
cited inputs, **OPEN** is a quantity no source read for this brief supplies. Numbers in brackets point to the
[source register](#source-register), which also records what was read and on what terms. Patent facts are cited
as **column:line** of the printed grant, read from the official patent facsimile; a condition without a printed
locator is marked **OPEN** rather than guessed. Sources were read on 2026-12-29.

## Choice

"Insect control" is a class, not a product. This brief takes **technical cypermethrin** (CAS 52315-07-8, CIPAC
332) as the one saleable active ingredient of the class to carry forward, and the **one-pot cyanide
esterification of 3-phenoxybenzaldehyde with 3-(2,2-dichlorovinyl)-2,2-dimethylcyclopropanecarbonyl chloride
("DV acid chloride", CMAC) in n-hexane over a phase-transfer catalyst** as the reference route. The boundary
ends at **drummed technical cypermethrin**; formulation of the finished insecticide is outside, as in
[885-carbamates.md](885-carbamates.md).

**Main findings:**

- **Two independent plant material balances exist in open government filings, both per tonne of product.** An
  Indian environmental-clearance filing for Dhanuka Agritech at Dahej-III [2] gives a closed input/output table
  at **6,772 kg in = 6,772 kg out per MT** of technical cypermethrin, and a pre-feasibility report for Heranba
  Industries at Saykha [3] gives a second one at **6,580 kg in = 6,580 kg out per 1,000 kg**. Nothing comparable
  was found for any other insecticide active in this work.
- **The plant bill is stoichiometrically consistent to 0.05 kg per tonne.** The three reactants of [2] exceed
  the product and its sodium chloride co-product by **93.58 kg/t**, and the three reagent excesses computed from
  the same bill come to **93.63 kg/t** (*calculated*). The cyanide excess and the peroxide charged to destroy it
  also match within 35% ([material balance](#material-balance-per-tonne-of-technical-cypermethrin)).
- **The published specification fingerprints the route.** WHO specification 332/TC caps **hexane at 6 g/kg**,
  **permethrin at 6 g/kg** and **m-phenoxyphenylacetonitrile at 13 g/kg** in the technical material [1,
  pp. 7–8]. The first is the reaction solvent of both plant filings [2, 3]; reading the other two as the
  des-cyano ester and a cyanohydrin-derived nitrile is **ASSUMED** here from their structures, since no source
  read states their origin. Either way the specification can be used to check a balance, not merely to describe
  the product.
- **The patent record closes a balance at kilogram scale, and the residual is the reagent excess.** US 5,028,731
  Example 2 charges 1.505 mol of acid chloride and 1.462 mol of cyanohydrin and isolates 631.1 g of residue
  assaying 92.4% cypermethrin [5, 4:11–37]; Table I of the same patent repeats it at **3.5 mol, 1,494.4 g of
  residue** [5, Table I, cols 5–6, Ex. 11]. Scaled to a tonne, inputs less outputs leave **0.1 kg/t**, and the
  whole of the 64.4 kg/t gap between charge and product is the unreacted excess of the two reactants
  ([the patent case](#the-patent-case-us-5028731-example-2)).
- **Energy is a complete blank.** No open source read here gives steam, power or cooling for any cypermethrin
  unit. The plant filings give only site-wide boilers shared across a dozen products [2, PDF pp. 24–25]. The
  distillation of **1.77 to 3.0 t of hexane per tonne of product** [2, 3] is the duty that matters and it is
  **OPEN**.
- **The hazard that governs the design is cyanide, not the product.** The route dissolves sodium cyanide in
  water beside an acid chloride; the aqueous layer is detoxified with hydrogen peroxide [2, PDF p. 35] or with
  sodium hypochlorite down to below 0.2 ppm [3, PDF p. 165]. Sodium cyanide carries a NIOSH ceiling of 5 mg/m3 (as CN)
  and an IDLH of 25 mg/m3, and contact with acids releases hydrogen cyanide [8]. Those are facts with sources,
  not an assurance that any control is sufficient.
- **The product is a current product in both large markets.** EPA's reregistration eligibility decision records
  US use of about **1.0 million lb a.i. per year** and names four technical registrants [7, PDF p. 10]; the EU
  renewed the approval on **1 February 2022 to 31 January 2029**, as a candidate for substitution, at a purity
  of **920 g/kg** with **hexane capped at 5 g/kg** as an impurity of toxicological concern [18, Annex I and
  Annex II (2)]; and the named Indian site is permitted for **3,600 t/a** of cypermethrin alone
  [2, Annexure-1].

## Overlap check

Checked against `processes/`, `coverage.yaml` and `chemicals/chemicals.yaml` on 2026-12-29: **no process folder,
no coverage entry and no registry chemical covers cypermethrin, any other pyrethroid, 3-phenoxybenzaldehyde or
the DV acid chloride.** `coverage.yaml` contains no insecticide, pesticide or agrochemical row at all. The
discovery briefs named in the issue plan were each read and none covers the selected product:

| Brief | What it selects | Why cypermethrin does not duplicate it |
| --- | --- | --- |
| [885-carbamates.md](885-carbamates.md) | **Carbaryl**, 1-naphthyl *N*-methylcarbamate, from 1-naphthol and methyl isocyanate; boundary ends at dried technical carbaryl | **The adjacent scope that must not be repeated.** Also an insecticidal active ending at technical grade, but a carbamate ester of a naphthol, not a cyclopropanecarboxylate; no shared feed, reagent or unit operation. Its exclusion of formulation is the boundary convention followed here. |
| [869-benzofurans.md](869-benzofurans.md) | Coumarone-indene **resin** from coke-oven oils | Not a pesticide. It names the carbofuran intermediate "furan phenol" as the best *synthetic* benzofuran candidate and proposes a separate issue for it; carbofuran is a carbamate, not a pyrethroid, and is not selected here either. |
| [957-dithiocarbamates.md](957-dithiocarbamates.md) | Aqueous **sodium dimethyldithiocarbamate** at ~40 wt%, a microbiocide | Different product class, sold as a solution with no isolation step. Shares only the fact of being a crop-protection chemical. |
| [1546-mancozeb.md](1546-mancozeb.md) | Technical **mancozeb**, an ethylenebis(dithiocarbamate) **fungicide** | Fungicide, not insecticide; manganese/zinc polymer precipitated in water. No overlap of feed or step. |
| [917-chlorophenoxyalkanoic-acids.md](917-chlorophenoxyalkanoic-acids.md) | **2,4-D** technical acid, a **herbicide** | Herbicide; alkaline condensation of a chlorophenol with chloroacetic acid. No overlap. |

None of those five briefs selects a pyrethroid, and none claims cypermethrin, permethrin, deltamethrin or
imidacloprid, so the product selected here is free.

## Which active ingredient out of the class

Six candidates were compared on three things the issue asks for: demonstrated scale, a named producing site,
and whether the open record supports a per-tonne balance.

| Candidate | Demonstrated scale and named site | Open-data availability | Decision |
| --- | --- | --- | --- |
| **Cypermethrin** (52315-07-8) | **3,600 t/a** permitted at M/s Dhanuka Agritech Ltd, Plot D-3/1/A, Dahej-III, Bharuch [2, Annexure-1]; also listed at M/s Heranba Industries Ltd (Unit VI), GIDC Saykha, Vagra, Bharuch [3, §1.3]. US use ~1.0 million lb a.i./a; first registered 1984 by FMC; technical registrants FMC, Syngenta, United Phosphorus International, Valent BioSciences [7, PDF p. 10]. EU approval renewed to **31 January 2029** [18] | **Best.** Two closed plant balances [2, 3]; three patents with worked examples at 10 mmol to 3.5 mol [4, 5, 6]; a WHO specification whose impurity clauses name the solvent and the by-products [1]; an EU purity and impurity entry to check them against [18] | **Reference case.** |
| Alpha-cypermethrin (65731-84-2) | 600 t/a at the same Dhanuka site [2, Annexure-1]; a raw-material bill and an epimerisation description at Heranba [3, §1.3, PDF p. 166] | Same chemistry with a cis-enriched acid chloride, plus a triethylamine epimerisation and a second crystallisation | **Variant**, not the reference: one more separation and an isomer loop. |
| Permethrin (52645-53-1) | 1,200 t/a at the same Dhanuka site [2, Annexure-1], with its own closed balance at 6,485 kg/MT [2, PDF p. 38]. FAO 331/TC reference material is produced by Bilag Industries Pvt Ltd (India), specification proposed by Sumitomo Chemical Co. Ltd [10, p. 7 of 19] | Good: no cyanide at all, one bond formed, and the same acid chloride. Specification ≥ 950 g/kg with the cis:trans ratio in 30:70 to 50:50 [10, p. 5 of 19] | **Nearest variant.** Recorded in [routes](#the-reaction-and-its-variants) as the no-cyanide case. Not selected: smaller permitted tonnage at the one site with public numbers, and no impurity clause to check a balance against. |
| Deltamethrin (52918-63-5) | Listed at Heranba Saykha [3, §1.3]; FAO/WHO publishes evaluation reports for TC from Bayer CropScience, Gharda, Heranba, ISAGRO, Rotam, Tagros, Jiangsu Yangnong and Sharda [11] | Worst of the four actives with plant data. The one plant bill carries entries that are not stoichiometrically possible as printed: 2.841 t of "cypermethric acid" per tonne of deltamethrin is **6.9 molar equivalents**, and 5.065 t of bromine is **16 times** the 316 kg of bromine bound in a tonne of product (both *calculated* from [3, §1.3] on a molar mass of 505.2 g/mol). There is no flowsheet to reconcile them against, and the solvent table reports only **75.9%** recovery of methylene dichloride [3, PDF p. 130]. Specification ≥ 985 g/kg [11] | **Not selected.** A balance built on it would not be defensible. |
| Imidacloprid (138261-41-3) | **1,000 t/a** at M/s Coromandel International Ltd, Plot Z/103/G, SEZ-2, Dahej [9, PDF p. 7], with an annual raw-material bill for the product and for its nitro-imino-imidazolidine intermediate [9, PDF pp. 23–24]. FAO specification ≥ 970 g/kg, no relevant impurities [12] | Strong runner-up: the bill gives 831 kg CCMP, 822 kg NIM, 246 kg NaOH and 5,700 kg DMF per tonne [9], which matches the ratios of a granted process patent [13, 3:4–20] | **Not selected.** Its EU plant-protection approval **expired on 1 December 2020** after the applicants withdrew support for renewal [14, Annex (1), row 216], and the route needs a second reaction section for the imidazolidine from guanidine nitrate. Cypermethrin keeps an EU approval ([regulatory position](#regulatory-position)). |
| Carbaryl (63-25-2) | — | — | **Excluded by rule.** Already the subject of [885-carbamates.md](885-carbamates.md); a product covered there may not be selected here. |

**Why not a formulated insecticide.** Both plant filings read here stop at the technical material and drum it
[2, PDF p. 35]. Emulsifiable concentrates, suspension concentrates and dusts are blending operations with their
own adjuvant lists, and the specification clauses that make a balance checkable (hexane, permethrin,
m-phenoxyphenylacetonitrile) are written for the **TC** [1]. The technical grade is therefore the saleable
state this library should model.

## Product

| Item | Value | Source |
| --- | --- | --- |
| Product | Cypermethrin, technical material (TC), C22H19Cl2NO3, relative molecular mass 416.3, CAS 52315-07-8, CIPAC 332 | [1, pp. 6–7] |
| Description as sold | A yellow to brown viscous liquid, free of visible foreign matter and of added modifying agents; drummed as it comes off the stripper | [1, p. 7, clause 1]; [2, PDF p. 35] for drumming |
| Active content | Declared, **not less than 930 g/kg**; the average measured content may not fall below the declared minimum | [1, p. 7, clause 2.2] |
| Isomer ratio | The **cis**-isomer content is declared and must lie **between 40% and 60%** of the total cypermethrin | [1, p. 7, clause 2.3] |
| Relevant impurities | water **max 1 g/kg**; hexane **max 6 g/kg**; permethrin **max 6 g/kg**; m-phenoxyphenylacetonitrile **max 13 g/kg** | [1, p. 7, clauses 3.1–3.4] |
| Conditional impurity | Permethric acid anhydride can arise from some manufacturing processes; above **0.1 g/kg** in another manufacturer's product it may be designated relevant and would then need its own clause | [1, p. 8, Note 1] |
| Basis of the specification | Evaluation report 332/2024, on data from Hemani Industries Ltd; 5-batch mass balances 990.6–995.9 g/kg | [1, p. 7 header, appraisal] |
| Molar mass | 416.298 g/mol | *calculated* from the formula and the IUPAC 2021 abridged atomic weights |

**What the impurity clauses mean for a flowsheet.** Hexane is the reaction and extraction solvent of both plant
filings [2, 3], so the 6 g/kg clause is a **stripping specification**: the last 6 kg of hexane per tonne of
product has to come out of a viscous liquid. Permethrin is the ester of the same acid with 3-phenoxybenzyl
**alcohol** instead of the cyanohydrin, and m-phenoxyphenylacetonitrile is the cyanohydrin without its hydroxyl;
reading the clauses as limits on a cyanide-side side reaction is therefore plausible but **ASSUMED** — no source
read here states where either impurity comes from. What the WHO appraisal does state is that hexane was
considered relevant at **3 g/kg or above** and permethrin above 1 g/kg with 10 g/kg acceptable, the published
limits being set at 6 g/kg in both cases [1].

**Functional unit for a future model: 1 t of technical cypermethrin at the plant gate**, at the declared
minimum of 930 g/kg active with the cis fraction inside the 40–60% band [1]. Both plant balances read here are
already drawn per tonne of product [2, 3], so they can be used directly. Where this brief needs a contained-active
basis (the patent case), it says so.

## Proposed boundary

| Inside | Purchased at the fence | Outside |
| --- | --- | --- |
| Cyanohydrin formation and esterification in one pot; phase separation; detoxification of the cyanide-bearing aqueous layer; soda-ash and water washes; hexane stripping under vacuum; hexane recovery and recycle; drumming | 3-phenoxybenzaldehyde (MPBAD); DV acid chloride (CMAC); sodium cyanide; n-hexane make-up; phase-transfer catalyst; hydrogen peroxide or sodium hypochlorite; sodium bicarbonate or soda ash; process water | Manufacture of the DV acid and its chloride; manufacture of 3-phenoxybenzaldehyde; manufacture of sodium cyanide, hexane and the oxidant; isomer enrichment to alpha-cypermethrin; **formulation and packing of the finished insecticide**; effluent treatment (ETP, stripper, MEE) and residue incineration; utility generation |

Both filings read here buy the two organic feeds rather than make them: the acid chloride and the aldehyde
appear in the raw-material tables, not in the product tables [2, Annexure-4; 3, §1.3]. The reference boundary is
drawn the same way, so the reaction section can be modelled on sourced numbers without inventing an acid
chloride plant.

```text
  3-phenoxybenzaldehyde     sodium cyanide (aq)      DV acid chloride (CMAC)
   (purchased)                 (purchased)              (purchased)
        |                           |                        |
        +---------> one-pot reactor, n-hexane + phase-transfer catalyst <---+
                    (temperature and time per example: OPEN at plant scale)
                                    |
                     +--------------+---------------+
                     |                              |
              organic layer                  aqueous layer
                     |                              |
            soda ash / water washes     cyanide detoxification
                     |                   (H2O2 [2] or NaOCl [3])
            vacuum hexane strip                     |
                     |                      aqueous waste
          +----------+----------+           952 kg/t high-TDS
          |                     |           3,050 kg/t to ETP  [2]
   technical cypermethrin   recovered hexane
      1,000 kg, drummed      1,566 kg/t recycled [2]
                                  + 158 kg/t distillation loss
                                  + 46 kg/t residue
```

## The reaction and its variants

**Reference reaction (one pot, two bond-forming steps).** The aldehyde and cyanide form the cyanohydrin, whose
alkoxide is acylated in the same vessel; the chloride leaves as sodium chloride in the aqueous phase [2, PDF
p. 35; 3, PDF p. 165]:

```text
  C13H10O2 + NaCN + C8H9Cl3O  ->  C22H19Cl2NO3 + NaCl
  MPBAD      NaCN   CMAC          cypermethrin
  198.221   49.008  227.509        416.298     58.44   (g/mol, calculated)
```

Every element closes on this equation as written. **The route puts no hydrogen chloride
in the plant**: the chlorine that leaves the acid chloride leaves as sodium chloride dissolved in water, which
is why the Dhanuka balance shows no acid stream and no vent [2, PDF p. 36] while the permethrin unit on the
same site scrubs evolved HCl into 390 kg/t of dilute acid [2, PDF p. 38].

| Variant | What the open record shows | Decision |
| --- | --- | --- |
| **A. One pot, aldehyde + cyanide salt + acid chloride in a hydrocarbon with a surfactant or phase-transfer catalyst** | Both plants [2, 3]. Laboratory: 10 mmol aldehyde, 12 mmol NaCN, 20 mL n-heptane, water, optional catalyst; without catalyst the ester yield runs 49% at 3 h, 94% at 21 h and 99% at 44 h, and with 2 mol% of a non-ionic surfactant 62% at 1 h, 80% at 2 h and 99% at 18 h [6, 7:2–31] | **Reference case.** The only variant with plant balances. |
| B. One pot in a water-miscible aprotic solvent with aqueous cyanide | NaCN 2.40 g (0.049 mol) in 50 mL of 1:1 water/THF at 15 °C; the aldehyde (7.00 g, 0.035 mol) and acid chloride (10.00 g, 0.042 mol) added together over 30 min; 2 h at 15 °C; three 40 mL dichloromethane extracts, a 2 N NaOH wash and four water washes to pH about 6; **13.9 g, 95.5% yield** [4, 3:52–66]. Envelope: cyanide:aldehyde 1.2–1.6, solvent:water 0.25–6, acyl halide:aldehyde 0.9–1.3, −20 to 60 °C [4, 3:1–19]. Solvent/water composition moves the yield from 7% to 98% [4, Table 1, 4:42–54] | Kept as the **solvent variant**: it is the cleanest small-scale yield in the record, but THF and dichloromethane are not what either plant uses. |
| C. Two steps through the isolated cyanohydrin, no acid acceptor | Acid chloride solution refluxed in heptanes, cyanohydrin fed in, HCl expelled; 1.5 mol and 3.5 mol examples with weights and assays [5, 4:11–37; Table I, cols 5–6] | **The patent balance below.** Reaches kilogram scale, but needs a cyanohydrin plant and a vent for 87.6 kg/t of HCl (*calculated*). |
| D. Esterification of 3-phenoxybenzyl **alcohol** (permethrin) | Same acid chloride, no cyanide; closed plant balance at 6,485 kg/MT, with evolved HCl scrubbed to 390 kg/t of dilute acid [2, PDF p. 38] | **Adjacent product**, see the [candidate table](#which-active-ingredient-out-of-the-class). |
| E. Epimerisation to alpha-cypermethrin | High-cis cypermethrin plus triethylamine at 28 °C, filtration, acidification with dilute sulfuric acid in hexane, recrystallisation at 10 °C [3, PDF p. 166] | Variant, not modelled here. |
| F. The route to the DV acid and its chloride | Ring-closure chemistry with charges and yields is published [15, cols 5–8], and one plant lists thionyl chloride for an acid chloride step [3, §1.3] | **Outside the boundary**; recorded so a later brief can pick it up. |

## Reported operation

No plant temperature, time or pressure for a cypermethrin reactor was found in an open source: both filings
describe the sequence without conditions [2, PDF p. 35; 3, PDF p. 165], so **plant conditions are OPEN**. What
follows is laboratory operation with its printed locators.

| Quantity | Observation | Locator |
| --- | --- | --- |
| Charge ratios (envelope) | cyanide:aldehyde 1.2–1.6, preferably 1.5–1.6; acyl halide:aldehyde 0.9–1.3, preferably 1.1–1.2; aprotic solvent:water 0.25–6 by volume, preferably 0.5–5, most preferably about 2.0 | [4, 3:1–13] |
| Temperature (envelope) | −20 to 60 °C, preferably about 40–50 °C | [4, 3:15–17] |
| Reference small-scale run | 15 °C, 30 min addition, 2 h hold, 95.5% isolated | [4, 3:52–66] |
| Solvent effect | Water alone 7% (0 °C) and 12% (30 °C); 1:1 water/THF 98% at 0 °C and 92% at 30 °C; 5:1 THF/water 92%; near-dry THF 3–5% | [4, Table 1, 4:42–54] |
| Hydrocarbon one-pot run | 10 mmol aldehyde, 12 mmol NaCN, 20 mL n-heptane, 1.0 mL water, 10.0–10.2 mmol acid chloride; the cyanide dissolved completely | [6, 7:7–17] |
| Catalyst effect | No catalyst: 49% / 94% / 99% at 3 / 21 / 44 h. With 2 mol% non-ionic surfactant: 62% / 80% / 99% at 1 / 2 / 18 h | [6, Table I, 7:18–31] |
| Two-step reflux run (1.5 mol) | 733.2 g of a 46.7% acid chloride solution (1.505 mol) + 175 mL mixed heptanes under nitrogen, heated to reflux; 354.1 g (1.462 mol) of 93% cyanohydrin added over 104 min; 1 h further reflux; quench with 375 mL of 10% sodium carbonate, 30 min; 375 mL water wash; solvent stripped under reduced pressure | [5, 4:11–27] |
| Its result | Residue 631.1 g, 92.4% cypermethrin by LC, cis/trans 53.2/46.8, **yield 95.8%** on the cyanohydrin | [5, 4:27–37] |
| Largest open example | 3.534 mol acid chloride, 3.506 mol cyanohydrin, heptanes 820 mL, **95–97 °C**, 139 min addition, 44 min hold, **1,494.4 g** residue at 92.8%, **95.0%** yield, cis/trans 52.1/47.9 | [5, Table I, cols 5–6, Ex. 11] |
| Reaction end point | Completion is followed by the cessation of hydrogen chloride evolution; solvent chosen to reflux at about 75 to 115 °C | [5, 3:20–30] |
| Work-up at plant scale | Layers separated; organic washed with soda ash solution and water to remove acidity; hexane distilled under vacuum; product drummed | [2, PDF p. 35] |
| Cyanide destruction | Aqueous layer treated with hydrogen peroxide to decompose cyanide traces [2, PDF p. 35]; the second plant uses 8–10% sodium hypochlorite and states a target below 0.2 ppm [3, PDF p. 165] | [2], [3] |

## Material balance per tonne of technical cypermethrin

### The plant case

From the filed material balance of [2] (PDF p. 36), headed "Input Kg/MT / Output kg/MT". The figures are the
filing's; the checks under the table are ours.

| Input | kg/t | Output | kg/t |
| --- | ---: | --- | ---: |
| DV acid chloride (CMAC) | 590 | Technical cypermethrin | 1,000 |
| 3-Phenoxybenzaldehyde (MPBAD) | 504 | Aqueous waste, high TDS | 952 |
| Sodium cyanide | 140 | Aqueous waste to ETP | 3,050 |
| Phase-transfer catalyst | 6 | Recovered hexane | 1,566 |
| Water | 3,700 | Hexane distillation loss | 158 |
| n-Hexane | 1,770 | Residue | 46 |
| Hydrogen peroxide, 50% | 42 | | |
| Sodium bicarbonate | 20 | | |
| **Total** | **6,772** | **Total** | **6,772** |

**Check 1 — the balance is stoichiometrically consistent.** For 1,000 kg of product the extent is
1,000 / 416.298 = **2.4021 kmol** (*calculated*), which consumes 476.2 kg of aldehyde, 117.7 kg of sodium
cyanide and 546.5 kg of acid chloride and releases 140.4 kg of sodium chloride. The three reactants charged
(590 + 504 + 140 = 1,234 kg) exceed product plus salt (1,140.42 kg) by **93.58 kg**. Computed instead from the
charges, the excesses are 0.1912 kmol of acid chloride (43.50 kg), 0.1405 kmol of aldehyde (27.85 kg) and
0.4546 kmol of cyanide (22.28 kg), which sum to **93.63 kg** (*calculated*). The two routes to the same residual
agree to **0.05 kg/t**, so the filing's reactant figures and the reaction equation are mutually consistent. In
molar terms the bill runs at **1.080 eq of acid chloride, 1.058 eq of aldehyde and 1.189 eq of cyanide** per mol
of product, i.e. **1.020 eq of acid chloride and 1.124 eq of cyanide per mol of aldehyde** (*calculated*). On
the aldehyde basis the acyl halide ratio sits inside the 0.9–1.3 window of [4, 3:10–13] but **the cyanide ratio,
1.12, is below that patent's 1.2–1.6 window** [4, 3:1–4]: the plant runs leaner on cyanide than the patent
prescribes, which is consistent with it destroying the excess afterwards rather than carrying it.

**Check 2 — the peroxide matches the cyanide excess.** 42 kg of 50% hydrogen peroxide is 21 kg, or 0.617 kmol.
Oxidising the 0.4546 kmol of excess cyanide to cyanate takes 0.4546 kmol, i.e. 15.5 kg of H2O2 (*calculated*),
so the charge carries about 35% margin over the stoichiometric minimum. Nothing in [2] states the target
residual cyanide; the second plant states < 0.2 ppm with hypochlorite instead [3, PDF p. 165].

**Check 3 — chlorine closes.** The acid chloride brings 275.8 kg of chlorine per tonne; 170.3 kg leaves in the
product, 85.2 kg in the sodium chloride and 20.3 kg in the unreacted acid chloride, summing to 275.8 kg
(*calculated*).

**What the balance does not resolve.** The 93.6 kg/t of excess reagents is assigned to "unreacted" only because
mass and stoichiometry permit it; **no source read here reports a by-product analysis, a mother-liquor
composition or an organic load for either aqueous stream**, so the split between unreacted feed, hydrolysed acid
(permethric acid), the des-cyano ester and tars is **OPEN**. The 46 kg/t "residue" is the only organic waste
line in the filing and its composition is not stated.

**Second plant, same product, independent numbers** [3, PDF pp. 165–166], per 1,000 kg of cypermethrin:
3-phenoxybenzaldehyde 500, acid chloride 585, sodium cyanide 135, n-hexane 3,000, catalyst 10, water for
reaction 500, 4% soda ash solution 500, 2% acetic acid solution 500, 10% sodium hypochlorite solution 850 —
against outputs of 1,000 product, 2,900 recovered hexane, 100 solvent loss and 2,580 detoxified aqueous layer to
ETP, totalling **6,580 kg in and out**. The reactant ratios, **1.070 eq acid chloride, 1.050 eq aldehyde,
1.147 eq cyanide** (*calculated*), are within 1–4% of the first plant's. Two filings, two sites, one recipe.

### The patent case: US 5,028,731 Example 2

Basis: 1 t of **contained** cypermethrin, scaled from the example's own masses (631.1 g of residue at 92.4%
= 583.14 g contained, factor 1,714.9) [5, 4:11–37]. The yield the patent states, 95.8% on the cyanohydrin,
reproduces exactly from those masses (*calculated*), so the example is internally consistent.

| Input | kg/t | Output | kg/t |
| --- | ---: | --- | ---: |
| DV acid chloride, contained (1.505 mol → 2.581 kmol/t) | 587.2 | Cypermethrin, contained | 1,000.0 |
| Cyanohydrin, contained (1.462 mol → 2.507 kmol/t) | 564.7 | Hydrogen chloride evolved | 87.6 |
| | | Unreacted acid chloride (0.179 kmol/t) | 40.7 |
| | | Unreacted cyanohydrin (0.105 kmol/t) | 23.7 |
| **Total** | **1,151.9** | **Total** | **1,152.0** |

**Residual: 0.1 kg/t**, which is rounding, not a measurement: as in the plant case, the gap between charge and
product has been *assigned* to the two reagent excesses because the example reports no by-product. What the
example does give independently is the **mass of the isolated residue, 1,082.3 kg/t**. Predicted non-volatile
matter is 1,000.0 kg of product plus 64.4 kg of unreacted organics plus the 42.5 kg/t of non-cyanohydrin matter
that enters with the 93%-pure charge, i.e. **1,106.9 kg/t** — **24.6 kg/t (2.2%) more than was weighed**
(*calculated*). That gap is the real residual of this balance and it is unexplained: it could be
cyanohydrin-charge impurity leaving with the solvent, loss in the two aqueous washes, or assay error.

Other per-tonne figures from the same example (*calculated*): acid chloride **solution** as charged 1,257.3 kg
(the balance of that stream, 670.2 kg/t, is the solvent it is supplied in); cyanohydrin as charged 607.2 kg;
mixed heptanes 300.1 L; 10% sodium carbonate quench 643.1 L, i.e. about 64.3 kg of Na2CO3 if the solution is
10 wt% (**ASSUMED**); water wash 643.1 L. **The quench cannot be the main sink for the acid**: neutralising
87.6 kg of HCl needs 127.3 kg of Na2CO3 (*calculated*), twice what the quench carries, which is consistent with
the patent's own statement that the reaction is followed by HCl evolution at reflux [5, 3:20–30]. A plant on
this variant therefore needs a scrubbed vent for the order of **87.6 kg of HCl per tonne**; the one-pot
reference route has none.

## Consumption, waste and energy per tonne

| Item | Reference plant [2] | Second plant [3] | Note |
| --- | ---: | ---: | --- |
| n-Hexane circulating | 1,770 kg | 3,000 kg | Solvent inventory, not consumption |
| n-Hexane recovered | 1,566 kg (88.5%) | 2,900 kg (96.7%) | Recovery fraction *calculated* from the balances; [3, PDF p. 130] states 96.7% directly |
| n-Hexane net loss | **204 kg** (158 distillation + 46 residue) | **100 kg** | *calculated*; the two filings disagree by a factor of two and nothing read here explains it |
| Phase-transfer catalyst | 6 kg | 10 kg (benzyltriethylammonium chloride, CAS 56-37-1) | No recovery is claimed in either |
| Sodium cyanide | 140 kg | 135 kg | 1.19 / 1.15 eq per mol of product, 1.12 / 1.09 per mol of aldehyde (*calculated*) |
| Oxidant for cyanide | 42 kg of 50% H2O2 | 850 kg of 10% NaOCl | Different oxidants, same duty |
| Alkali wash | 20 kg sodium bicarbonate | 500 kg of 4% soda ash | |
| Acid wash | — | 500 kg of 2% acetic acid | Only the second plant washes with acid |
| Process water | 3,700 kg | 500 kg + the wash solutions | |
| Aqueous effluent | **952 kg high-TDS + 3,050 kg to ETP** | **2,580 kg to ETP** | [2] routes high-TDS liquor through a stripper and a four-stage MEE with ATFD, the salt to a common TSDF, and the low-TDS stream through an on-site ETP to a GIDC drain [2, PDF pp. 19–21] — a site scheme, not a cypermethrin unit |
| Organic residue | 46 kg | — | Disposal route for site process residue is TSDF or common incineration [2, Annexure-6] |
| Vent / process gas | **none assigned** | not stated | The one-pot route evolves no HCl; the site's scrubbers are shared and plant-wise, not product-wise [2, PDF pp. 24–25] |
| Steam, power, cooling | **OPEN** | **OPEN** | No per-tonne energy figure for cypermethrin was found in any open source. [2] lists only site boilers of 5, 15, 20 and 30 TPH serving about a dozen products |

The two aqueous streams of [2] are specific to the product and sum to **4.0 t of effluent per tonne of
cypermethrin**, which is the single largest output of the process. Their composition — organic load, COD,
residual cyanate, chloride — is **OPEN** in every source read here.

## Safety-relevant facts

Facts with sources. Nothing here is a mitigation decision, and no statement that a control is sufficient is
made or implied; that belongs in a `DESIGN.md` with a HAZOP behind it.

| Fact | Value | Source |
| --- | --- | --- |
| Sodium cyanide, exposure limits | NIOSH REL ceiling **5 mg/m3 (4.7 ppm) [10-minute]**; OSHA PEL TWA 5 mg/m3; both as CN and both applying to other cyanides except hydrogen cyanide | [8] |
| Sodium cyanide, IDLH | **25 mg/m3 (as CN)** | [8] |
| Sodium cyanide, reactivity | Incompatible with strong oxidizers including acids, acid salts, chlorates and nitrates; absorbs moisture from air forming a syrup; a noncombustible solid, but the page adds that contact with acids releases highly flammable hydrogen cyanide | [8] |
| Hydrogen cyanide, limits | NIOSH REL ST **4.7 ppm (5 mg/m3) [skin]**; OSHA PEL TWA 10 ppm (11 mg/m3) [skin]; IDLH **50 ppm** | [8] |
| Hydrogen cyanide, flammability | Flash point 0 °F (96%); LEL 5.6%, UEL 40.0%; vapour pressure 630 mmHg; can polymerize at 122–140 °F | [8] |
| Hydrogen cyanide, incompatibilities | Amines, oxidizers, **acids**, sodium hydroxide, calcium hydroxide, sodium carbonate, caustics, ammonia | [8] |
| n-Hexane, limits | NIOSH REL TWA **50 ppm (180 mg/m3)**; OSHA PEL TWA 500 ppm (1,800 mg/m3); IDLH 1,100 ppm [10% LEL] | [8] |
| n-Hexane, flammability | Flash point **−7 °F**; LEL 1.1%, UEL 7.5%; boiling point 156 °F; vapour pressure 124 mmHg | [8] |

Three of these bear directly on the flowsheet as it is drawn. First, the reaction deliberately brings aqueous
cyanide and an **acid chloride** into the same vessel, and cyanide salts are listed as incompatible with acids,
with hydrogen cyanide as the release product [8]; what the actual headspace concentration is in this chemistry
is **OPEN** in every source read here, and neither plant filing reports a cyanide vent or a scrubber for the
reactor: the process-gas table of [2] (PDF pp. 24–25) lists alkali scrubbers by plant, not by product, and
assigns none to this one. Second, the solvent is a Class IB flammable with a
flash point well below ambient [8] and circulates at 1.8–3.0 t per tonne of product [2, 3] through a vacuum
still. Third, the specification itself caps residual hexane in the sold product at 6 g/kg [1, clause 3.2],
which is a product-quality limit and must not be read as an exposure or emission limit.

Classification of the product itself was not taken from any source: no harmonised classification entry was read
for this brief, so **hazard classification of technical cypermethrin is OPEN** here and must be sourced before
any design statement is made about it.

## Regulatory position

- **United States.** Cypermethrin was first registered in 1984 by FMC Corporation, which also registered
  zeta-cypermethrin in 1992; technical registrants at the time of the review were FMC, Syngenta, United
  Phosphorus International and Valent BioSciences. Total US use is about **1.0 million lb a.i./a**, of which
  roughly 140,000 lb is agricultural (mainly cotton, 110,000 lb on about 13% of planted acres) and the majority
  non-agricultural (about 110,000 lb indoor and nearly 750,000 lb outdoor structural, perimeter and turf)
  [7, PDF pp. 10 and 14]. The Reregistration Eligibility Decision is dated **14 June 2006**, List B, Case
  No. 2130 [7, PDF pp. 2–3].
- **European Union.** The approval was renewed by Commission Implementing Regulation (EU) 2021/2049 of
  24 November 2021 (OJ L 420, 25.11.2021, p. 6), **as a candidate for substitution**, applying from
  **1 February 2022** and expiring **31 January 2029** [18, Art. 3 and Annex I]. Annex II deletes the old Part A
  entry 103 and inserts **Part E entry 14**, whose columns give: CAS 52315-07-8, CIPAC 332; **purity 920 g/kg**;
  **cis:trans 40/60 to 60/40**; and, as the only impurity of toxicological concern that the entry says must not be
  exceeded in the technical material, **hexane at 5 g/kg**. Authorisations are limited to professional users, and
  outdoor spray uses require drift reduction to ≤ 5.8 mg a.s./ha off-crop (and, for spring applications,
  ≤ 0.0038 µg a.s./L in water bodies) and are allowed only outside crop flowering with no flowering weeds
  present [18, Annex I, specific provisions]. The candidate-for-substitution designation is justified by the
  substance being a mixture of eight isomers with a significant proportion of non-active isomers [18,
  recital 13]. **Two limits therefore apply to the same impurity**: 5 g/kg of hexane under EU law [18] against
  6 g/kg in the WHO specification [1, clause 3.2], and 920 against 930 g/kg of active. A design that targets
  the WHO clause does not automatically meet the EU one.
- **Not to be confused with zeta-cypermethrin.** That separate entry (row 281) had its approval expire on
  **1 December 2020** after the applicant withdrew support for renewal, as did imidacloprid's (row 216)
  [14, recital and Annex (1) and (4)]. Nothing about cypermethrin follows from either.
- **FAO/WHO.** The current specification for the technical material is WHO 332/TC of **December 2024**, based on
  evaluation report 332/2024 [1]. FAO and WHO hold the manufacturing process and the 5-batch impurity limits as
  confidential, so no route detail can be taken from the specification [1, appraisal table]. The permethrin [10]
  and imidacloprid [12] specifications say the same of their own manufacturers.

## Library links and overlap

Nothing in the library makes a pyrethroid or any crop-protection active, but several existing entries would
sit directly against this one:

| Library process | Relation |
| --- | --- |
| `sodium-cyanide-1` (Andrussow HCN to NaCN) | **Supplies the cyanide feed**: 135–140 kg per tonne of cypermethrin [2, 3]. The registry already carries `sodium-cyanide`. |
| `cyanide-detoxification-1` | Its design brief proposes peroxide oxidation of a segregated cyanide-bearing wastewater — exactly the duty the reference plant performs with 42 kg of 50% H2O2 per tonne [2, PDF p. 35]. The closest existing match to a stream of this process. |
| `hydrogen-peroxide-1` and `sodium-hypochlorite-1` | The two oxidants the two plants use for that duty [2, 3]. |
| `soda-ash-1` / `sodium-bicarbonate-1` | The alkali of the acid wash, 20 kg/t as bicarbonate [2] or 500 kg/t of 4% soda ash [3]. |
| `thionyl-chloride-1` | Would serve the **outside** step that makes the acid chloride from the DV acid; one filing lists thionyl chloride for that duty on a neighbouring product line [3, §1.3]. |
| `waste-incineration-1`, `wwtp-*` / `utility-wwtp` | The site routes process residue to incineration and the low-TDS stream to an effluent plant [2, Annexure-6 and PDF pp. 19–21]. Both are outside this boundary but are the natural receivers. |

Not in the library and needed as purchased feeds: **3-phenoxybenzaldehyde**, the **DV acid and its chloride**,
and **n-hexane** (the registry has `n-hexane` as a chemical; no process makes it, and `linear-paraffins-1`
covers C10–C13, not C6). Each is a candidate for a later issue; the DV acid route has published examples with
charges and yields [15] if one is wanted.

## Before building the process

1. **Design to the tighter hexane limit.** EU law caps hexane in the technical material at **5 g/kg** [18] and
   the WHO specification at 6 g/kg [1]; the active content floors are 920 and 930 g/kg respectively. A stripping
   duty has to be set against the stricter pair, and no source read here reports the residual solvent actually
   achieved.
2. **Fix the reaction conditions.** The plant filings give no temperature, time, pressure or hold for the
   one-pot reactor. A design built on the laboratory envelope of [4, 3:15–17] (−20 to 60 °C, preferably 40–50)
   and the 2 h hold of [4, 3:52–66] would be using small-scale numbers at plant scale, and must say so.
3. **Decide which hexane number is right.** 88.5% recovery [2] and 96.7% recovery [3] differ by a factor of two
   in make-up, 204 against 100 kg/t. That single number sets the VOC loss, the still duty and part of the cost.
4. **Get an effluent analysis.** 4.0 t of aqueous waste per tonne of product [2] with no composition is the
   biggest gap: without it neither the detoxification step nor the evaporator can be sized, and no LCI row for
   water emissions can be written honestly.
5. **Source the energy.** There is no steam, power or cooling figure for any cypermethrin unit in the open
   record. A Tier 1 inventory would have to mark every energy row **ASSUMED**.
6. **Keep the cyanide question open until it is answered with evidence.** Whether the acid-chloride feed can
   liberate hydrogen cyanide from the aqueous phase, and what the reactor headspace actually contains, is
   unsourced here. That is a HAZOP question with its own evidence, and nothing in this brief should be read as
   settling it.
7. **Do not start a process folder on the strength of this brief alone.** It reserves no ID and claims no
   maturity; a person has to accept the product choice first.

## Open questions

- **Has any act after Regulation (EU) 2021/2049 changed the EU entry?** Not established here: only the 2021 act
  itself was read [18], not the consolidated version of Regulation (EU) No 540/2011, so a later amendment to
  Part E entry 14 would not have been seen (**OPEN**). The 31 January 2029 expiry is also inside the plausible
  life of a design, and a renewal decision is a person's risk to weigh.
- **What are the plant reaction conditions?** **OPEN.** Neither filing gives one temperature or time for the
  cypermethrin reactor [2, 3].
- **What is in the two aqueous streams and in the 46 kg/t residue?** **OPEN.** No analysis was found, so the
  93.6 kg/t of excess reagents cannot be split between unreacted feed, hydrolysed acid, the des-cyano ester and
  tars.
- **Why do the two filings disagree on hexane recovery, and on whether an acetic acid wash is needed?** **OPEN.**
- **Does the reference route meet the hexane clauses (5 g/kg in the EU [18], 6 g/kg at WHO [1]), and at what
  stripping duty?** **OPEN**: no source read here reports residual solvent in a stripped technical material.
- **What cis:trans ratio does the reference route deliver?** The patent runs give 51–53% cis from a cis/trans
  acid chloride [5, Table I], inside the 40–60% band of [1], but neither plant filing states the ratio of its
  product or of its purchased acid chloride (**OPEN**).
- **Is the Dhanuka or the Heranba figure a built plant or a permitted one?** Both documents are applications to
  an environmental authority stating permitted or proposed capacity, not measured output. Actual production at
  either site is **OPEN**, and no production or capacity figure for cypermethrin outside India was obtained from
  any open source read here.
- **Where would the two organic feeds come from?** The DV acid chloride and the aldehyde are imported or bought
  in both filings. Whether a library model should stop at the fence or reach back to [15] is a scope decision for
  a person.

## Source register

| Key | Source | What was taken | Access and reuse |
| --- | --- | --- | --- |
| [1] | WHO, *Specifications for public health pesticides: Cypermethrin*, **WHO Specification 332/TC (December 2024)**, WHO Prequalification Unit — Vector Control Product Assessment Team, [PDF](https://extranet.who.int/prequal/sites/default/files/doc_parts/WHOVC-SP_Cypermethrin_2024.pdf) | Description, declared minimum content 930 g/kg, cis-isomer band 40–60%, the four relevant-impurity limits and Note 1 (doc pp. 7–8); the 5-batch mass balance range and the relevance thresholds discussed in the appraisal; the statement that the manufacturing process and impurity limits are confidential | Published WHO specification, read as the PDF WHO publishes. Values restated in our own form with clause locators; no table or figure reproduced. |
| [2] | M/s **Dhanuka Agritech Limited**, Plot No. D-3/1/A, Dahej-III, Tal. Vagra, Dist. Bharuch — *Additional Documents for Proposed Project for manufacturing of Technical grade pesticide*, filed on the MoEFCC/Parivesh environmental clearance portal, [PDF](https://environmentclearance.nic.in/writereaddata/online/EC/17092021v0xrw130ms329971759ADD.pdf) | Annexure-1 product capacities (cypermethrin 300.00 TPM / 3,600.00 TPA; permethrin 100/1,200; alpha-cypermethrin 50/600), Annexure-4 raw-material quantities in TPM, Annexure-8 process description and the closed material balance in kg/MT for cypermethrin (PDF pp. 35–36) and permethrin (PDF p. 38), the site water and effluent scheme (PDF pp. 19–21), hazardous-waste routes (Annexure-6) and the site stack/boiler tables (PDF pp. 24–25) | Public filing on an Indian government portal, downloaded and read as text (the host serves an incomplete TLS chain). Facts and numbers used in our own form with page locators; no table, figure or passage reproduced. Capacity figures are **permitted or proposed**, not measured output. |
| [3] | M/s **Heranba Industries Limited (Unit VI)**, Plot T-108/T-109, GIDC Saykha, Tal. Vagra, Dist. Bharuch — *Pre-Feasibility Report, Proposed Project for Pesticide*, filed on the same portal, [PDF](https://environmentclearance.nic.in/writereaddata/online/tor/03_jun_2022_12175179014921353pfr.pdf) | §1.3 raw-material consumption in MT per MT of product for cypermethrin, alpha-cypermethrin and deltamethrin (PDF pp. 25–26); Annexure-3 process description, stoichiometry and the closed mass balance per 1,000 kg of cypermethrin (PDF pp. 165–166); the alpha-cypermethrin epimerisation description (PDF p. 166); the product-wise solvent consumption and recovery table (PDF p. 130) | As above. Note the document's own inconsistency: the solvent-recovery table is on a 1,000 MT/month basis while §1.3 computes on 500 MT/month, so only the ratios and the recovery percentages are used here. |
| [4] | [US 4,299,776 A](https://patents.google.com/patent/US4299776A/en), "Preparation of esters", **FMC Corporation**, inventor C. E. Hatch III, appl. 162,479 filed 1980-06-24, granted 1981-11-10 | Process envelope (3:1–19), Example 1A(2) charges, conditions, washes and 95.5% isolated yield (3:52–66), and the solvent/temperature yield table (Table 1, 4:42–54) | Public patent document, read from the official facsimile; column and line numbers taken from the printed marginal numbering. Facts and numbers only, in our own form. No patent clearance or freedom to operate is implied or assessed. |
| [5] | [US 5,028,731 A](https://patents.google.com/patent/US5028731A/en), "Preparation of mixtures of cypermethrin or cyfluthrin isomers enriched in more active species", **FMC Corporation**, inventor M. S. Glenn, appl. 438,657 filed 1989-11-17, granted 1991-07-02 | Reflux window and HCl end point (3:20–30); Example 2 charges, times, quench, wash and result (4:11–37); Table I run data including Example 11 (cols 5–6) | As above. |
| [6] | [US 4,110,361 A](https://patents.google.com/patent/US4110361A/en), "Preparation of esters", **Shell Oil Company**, inventors R. A. Sheldon and J. A. Been, appl. 765,185 filed 1977-02-03, granted 1978-08-29 | Example I: the one-pot hydrocarbon charge (7:7–17) and the catalysed and uncatalysed yield-versus-time results (Table I, 7:18–31) | As above. |
| [7] | US EPA, *Reregistration Eligibility Decision for Cypermethrin*, List B, Case No. 2130, 14 June 2006 (equivalent to EPA-HQ-OPP-2005-0293-0036), [PDF](https://archive.epa.gov/pesticides/reregistration/web/pdf/cypermethrin_red.pdf) | Date and case number (PDF pp. 2–3); first registration in 1984 by FMC, the four technical registrants, and the US use figures by sector (PDF pp. 10 and 14) | US federal government work, public domain. Read as the PDF EPA publishes. Use figures are pounds **applied**, not production. |
| [8] | NIOSH *Pocket Guide to Chemical Hazards*: [Sodium cyanide](https://www.cdc.gov/niosh/npg/npgd0562.html) (143-33-9), [n-Hexane](https://www.cdc.gov/niosh/npg/npgd0322.html) (110-54-3), [Hydrogen cyanide](https://www.cdc.gov/niosh/npg/npgd0333.html) (74-90-8), pages last reviewed 30 October 2019 | Exposure limits, IDLH values, flash points and flammable limits, vapour pressures and the listed incompatibilities in [safety-relevant facts](#safety-relevant-facts) | US federal government work, public domain. Values read from the pages, not from memory. |
| [9] | M/s **Coromandel International Limited**, Plot Z/103/G, SEZ-2, Dahej — *Pre-Feasibility Report* annexure to a terms-of-reference application, MoEFCC/Parivesh, July 2022, [PDF](https://environmentclearance.nic.in/writereaddata/Online/TOR/21_Jul_2022_17575082385177120Annexure-Pre-feasibilityReport(PFR)File.pdf) | Imidacloprid comparison row only: Group E capacities (PDF p. 7) and the per-annum raw-material bills for imidacloprid and for nitro-imino-imidazolidine (PDF pp. 23–24); the process-emission table entry recording none for imidacloprid (PDF p. 39); the site water and effluent paragraphs (PDF p. 29) | As [2]. Used only to rank the alternative candidate, not to build a balance here. |
| [10] | FAO, *Specifications and evaluations for agricultural pesticides: Permethrin (40:60 cis:trans isomer ratio)*, FAO specification 331/TC (March 2009), evaluation report 331/2008, [PDF](http://www.fao.org/fileadmin/templates/agphome/documents/Pests_Pesticides/Specs/Permetrhin08.pdf) | Permethrin comparison row only: minimum content 950 g/kg and the 30:70 to 50:50 isomer range (doc p. 5 of 19); the recommendation naming Sumitomo Chemical Co. Ltd as proposer and Bilag Industries Pvt Ltd (India) as the producer of the reference material (doc p. 7); Table 2 mass balances and the finding that no impurity is relevant (doc p. 13) | Published FAO specification. Facts in our own form with locators. |
| [11] | FAO/WHO, *Specifications and evaluations for deltamethrin*, FAO specification 333/TC (November 2017), [PDF](https://www.fao.org/fileadmin/templates/agphome/documents/Pests_Pesticides/Specs/Deltamethrin_2017_12_20.pdf) | Deltamethrin comparison row only: minimum content 985 g/kg (doc p. 5, clause 2.2) and the list of manufacturers with their evaluation reports (Part Two contents, doc p. 29) | As above. |
| [12] | FAO, *Specifications and evaluations for imidacloprid*, FAO specification 582/TC (April 2006), [PDF](https://www.fao.org/fileadmin/templates/agphome/documents/Pests_Pesticides/Specs/Imidacloprid08.pdf) | Imidacloprid comparison row only: identity and molar mass (doc p. 3), minimum content 970 g/kg (doc p. 4), and Table 2 — no relevant impurities, mass balances 99.6–99.7%, melting range 142–144 °C, manufacturing process held confidential (doc pp. 26–27) | As above. |
| [13] | [US 7,297,798 B2](https://patents.google.com/patent/US7297798B2/en), "Process for the preparation of the insecticide imidacloprid", **Excel Crop Care Limited**, appl. 11/349,461 filed 2006-02-07, granted 2007-11-20 | Imidacloprid comparison row only: Example 1 charges, 50 °C, 4 h addition plus 4 h hold, sodium chloride residue and isolated mass (3:4–20); the claimed window of 1:1 to 1:1.12 molar ratio, alkali metal hydroxide in an aprotic solvent at 45–60 °C (4:22–39) | As [4]. The yield percentages stated in its examples do not reconcile with the stated masses and moles, so only the masses would be usable. |
| [14] | Commission Implementing Regulation **(EU) 2020/1643** of 5 November 2020 amending Implementing Regulation (EU) No 540/2011 as regards the approval periods of the active substances calcium phosphide, denathonium benzoate, haloxyfop-P, imidacloprid, pencycuron and zeta-cypermethrin, OJ L 370, 6.11.2020, [text as adopted](https://www.legislation.gov.uk/eur/2020/1643/pdfs/eur_20201643_adopted_en.pdf) | The recital statement that the applicants confirmed they no longer support renewal, and Annex points (1) and (4) setting the expiry of approval of **imidacloprid** (row 216) and **zeta-cypermethrin** (row 281) to 1 December 2020 | EU legal text, read as the adopted-text PDF. Facts in our own form. It says nothing about cypermethrin itself. |
| [15] | [US 4,440,955 A](https://patents.google.com/patent/US4440955A/en), "Process for the preparation of 2,2-dimethyl-3-vinyl-cyclopropanecarboxylic acids and esters", **Bayer AG**, inventors M. Jautelat and D. Arlt, appl. 443,840 filed 1982-11-22, granted 1984-04-03 | Named only as the open route to the DV acid, with charges and yields in its preparation examples (cols 5–8; Example 1 begins at 5:54). No number from it is used in any balance in this brief | As [4]. Locators read from the printed facsimile; the examples were not re-derived here. |
| [16] | This library: `processes/sodium-cyanide-1`, `cyanide-detoxification-1`, `hydrogen-peroxide-1`, `sodium-hypochlorite-1`, `soda-ash-1`, `sodium-bicarbonate-1`, `thionyl-chloride-1`, `waste-incineration-1`, `linear-paraffins-1`; `chemicals/chemicals.yaml`; `coverage.yaml`; and the five discovery briefs named in the [overlap check](#overlap-check) | The overlap check and the library links | This library's own data and designs, CC BY 4.0. |
| [17] | The encyclopedia cross-reference on [#1047](https://github.com/ChemE-as-Code/process-library/issues/1047) and tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174) | **Nothing but the scope of the issue.** The referenced encyclopedia article was **not** read and no text, table, figure or value from it is used anywhere in this brief | Public issue text in this repository. |
| [18] | **Commission Implementing Regulation (EU) 2021/2049** of 24 November 2021 renewing the approval of the active substance cypermethrin as a candidate for substitution and amending the Annex to Implementing Regulation (EU) No 540/2011, OJ L 420, 25.11.2021, p. 6. Read as the authentic English Official Journal file served by the EU Publications Office at [publications.europa.eu/resource/celex/32021R2049](http://publications.europa.eu/resource/celex/32021R2049) (internal file `L_2021420EN.01000601.xml`), because EUR-Lex itself returned empty responses to every request from this environment | Title and candidate-for-substitution status; recital 13 (eight isomers, significant proportion of non-active isomers, fourth indent of point 4 of Annex II to Regulation (EC) No 1107/2009); Article 3 (application from 1 February 2022); Annex I and Annex II (2) Part E entry 14 — CAS and CIPAC numbers, IUPAC names, purity 920 g/kg, cis:trans 40/60 to 60/40, hexane 5 g/kg as the impurity of toxicological concern, approval and expiry dates, and the specific provisions (professional users only, drift-reduction thresholds of 5.8 mg a.s./ha and 0.0038 µg a.s./L, flowering restriction) | EU legal text. Facts, figures and dates restated in our own form with their Annex and recital locators; no passage reproduced. The renewal report that the purity footnote refers to was **not** read. |

**Reuse terms for the numbers.** The five patents were read as the official facsimiles published by the United
States Patent and Trademark Office and mirrored by Google Patents; only facts and numbers are taken, in our own
form, each with its printed column:line locator. No table, figure, drawing or passage is reproduced from any of
them, and no patent clearance or freedom to operate is assessed or implied. The EPA document and the NIOSH
pages are works of the US federal government and are in the public domain. The FAO and WHO specifications and
the Indian environmental-clearance filings are published documents of international organisations and of an
Indian government portal respectively; their figures are restated here in our own form with locators rather than
copied as tables, and none of them discloses a manufacturing process — FAO and WHO state explicitly that they
hold it confidential. The block diagram above was drawn for this brief from the operations described in [2] and
[3]. Nothing here comes from an encyclopedia, a market report or a licensed database.
