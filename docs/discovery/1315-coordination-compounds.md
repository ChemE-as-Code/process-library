# Sodium iron(III) EDTA trihydrate (coordination compounds)

**P3 · Unreviewed discovery brief** · [Candidate #1315](https://github.com/ChemE-as-Code/process-library/issues/1315) · [Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) · [Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

No process ID reserved. The route is documented for a commercial product. Plant
capacity, yield and operating conditions remain OPEN.

## Product and coverage

Target **food-grade sodium iron(III) ethylenediaminetetraacetate trihydrate**,
Na[Fe(EDTA)]·3H₂O, sold as a dry powder for iron fortification. The complex is an
anion of charge −1 with one sodium counterion. All product masses below are on the
**trihydrate basis** unless stated otherwise.

The JECFA specification [1] sets the release limits. The right-hand column is
*calculated* from the formula.

| Property | JECFA limit | Pure trihydrate |
| --- | --- | ---: |
| Iron | 12.5–13.5 wt% | 13.26 wt% |
| EDTA | 65.5–70.5 wt% | 68.44 wt% as the 4− anion |
| pH, 1 in 100 solution | 3.5–5.5 | n/a |
| Water-insoluble matter | ≤ 0.1 wt% | n/a |
| Nitrilotriacetic acid (NTA) | ≤ 0.1 wt% | n/a |
| Lead and arsenic | ≤ 1 mg/kg each | n/a |

The formula also gives 5.46 wt% sodium and 12.83 wt% hydrate water. The anhydrous
salt would hold 15.21 wt% iron, so an iron assay means little without its hydration
basis. CAS numbers need the same care. JECFA lists 15708-41-5 for the trihydrate [1],
while the producer's dossier to EFSA gives 18154-32-0 for the trihydrate and
15708-41-5 for the anhydrous salt [2, §3.1.1].

No process folder, coverage entry or discovery brief covers an iron chelate product.
The nearest entries differ as follows.

- [EDTA #976](976-edta.md) ends at aqueous tetrasodium EDTA, the ligand feed here.
- [NTA #1626](1626-nitrilotriacetic-acid.md) covers a different ligand, which is a
  controlled impurity here.
- [Metal-complex dyes #1084](1084-metal-complex-dyes.md) covers a chromium dye.
- [Iron pentacarbonyl #1598](1598-iron-pentacarbonyl.md) covers a gas-solid carbonyl
  route to metal powder.
- `ferric-chloride-1` makes the 40 wt% iron(III) chloride solution used as the metal feed.

The [Kirk-Othmer](https://doi.org/10.1002/0471238961) chapter *Coordination Compounds*
is **unread** (chapter DOI, edition and sections OPEN) and supplies no data here.

## Route evidence

- **Selected: iron(III) chloride and tetrasodium EDTA.** EFSA reports the applicant's
  description of Ferrazone manufacture: aqueous FeCl₃ is added to aqueous tetrasodium
  EDTA and the product is crystallised [2, §3.1.3]. AkzoNobel was the applicant and the
  product was already on sale, so route, grade and commercial use are linked by one
  source. A finer grade, Ferrazone XF, adds a grinding step. Nouryon now lists
  Ferrazone [3].
- **Iron oxide or metallic iron with EDTA.** These routes would avoid the chloride
  by-product. Patents US 3,767,689 and EP 0471583 are leads only: the patent site
  refused our request and they are **unread**. Their use for this grade is OPEN.

Production site, annual output, batch or continuous operation, temperature, pH
programme, residence time and isolated yield are all **OPEN**. Marketplace capacity
claims were not used.

## Proposed gate to gate

**ASSUMED** scope, except for the feeds, complexation and crystallisation reported in [2].

| Stage | Included operations and streams |
| --- | --- |
| Purchased feeds | Tetrasodium EDTA solution (39 wt% active, the grade of #976), FeCl₃ solution (40 wt%), pH-adjustment chemical and wash water. |
| Complexation | Add FeCl₃ solution to the ligand solution with pH control. Free caustic in the ligand feed could precipitate iron hydroxide and raise insolubles. Acid or alkali demand and heat duty OPEN. |
| Separation | Crystallise the trihydrate, filter or centrifuge, and wash out sodium chloride. Wash ratio OPEN. |
| Finishing | Dry without removing hydrate water, sieve, test and pack. Grinding is optional. Dryer temperature limit OPEN. |
| Leaving as product | Trihydrate powder meeting [1]. |
| Leaving as waste | Mother liquor and washings with sodium chloride and dissolved iron chelate, filter residue, unrecovered off-spec powder and dryer dust. |

**Upstream ligand manufacture is outside the boundary.** Ethylenediamine, formaldehyde
and sodium cyanide chemistry, with its ammonia by-product, belongs to #976. Making
FeCl₃ belongs to `ferric-chloride-1`. Food blending and distribution are also excluded.

No saleable co-product is credited. The sodium chloride leaves in a liquor that also
holds chelate, so treat it as waste until a recovery scheme is sourced. The dissolved
chelate keeps iron in solution, and treatment must be shown to remove it.

## Screening balance

```text
Na4(EDTA) + FeCl3 + 3 H2O → Na[Fe(EDTA)]·3H2O + 3 NaCl
```

*Calculated* with rounded atomic masses (C 12.011, H 1.008, N 14.007, O 15.999,
Na 22.990, Fe 55.845, Cl 35.45). Molar masses in kg/kmol are Na₄EDTA 380.172,
FeCl₃ 162.195, trihydrate 421.092 and NaCl 58.440. Per 1,000 kg trihydrate,
n = 2.3748 kmol. A 1:1 feed ratio and complete complexation are **ASSUMED**.

**Case A** recovers all product. **Case B** is a single pass in which the liquor keeps
90 g trihydrate per kg of liquor water. The applicant reports a solubility of 90 g/L
at 20 °C [2, §3.1.2]. Applying it per kg of water and to a salt-laden liquor is
**ASSUMED**. Sodium chloride could change it. Neither case includes wash water,
evaporation, pH chemicals, impurities or handling losses.

| kg per 1,000 kg recovered trihydrate | Case A | Case B |
| --- | ---: | ---: |
| Na₄EDTA, 39 wt% solution | 2,314.9 | 2,780.8 |
| of which Na₄EDTA | 902.8 | 1,084.5 |
| FeCl₃, 40 wt% solution | 962.9 | 1,156.7 |
| of which FeCl₃ | 385.2 | 462.7 |
| **Total in** | **3,277.9** | **3,937.6** |
| Trihydrate recovered | 1,000.0 | 1,000.0 |
| Trihydrate dissolved in liquor | 0.0 | 201.3 |
| NaCl in liquor | 416.3 | 500.1 |
| Water in liquor | 1,861.5 | 2,236.2 |
| **Total out** | **3,277.9** | **3,937.6** |

Both cases close within rounding. Per kilogram of product, case A needs 0.903 kg
Na₄EDTA and 0.385 kg FeCl₃ and makes 0.416 kg NaCl. Case B recovers **83.2%** of the
product formed. This is an estimate, not a reported yield.

## What the balance shows

- **Liquor recycle matters.** Case B loses about 0.20 kg product per kg sold. Cooling
  further, evaporating or recycling liquor would recover more, but recycle builds up
  sodium chloride and needs a purge.
- **Washing matters.** The applicant proposed a chloride limit of 600 mg/kg [2, Table 2],
  which is absent from [1]. It equals 0.99 kg NaCl per tonne, or 0.24% of the
  salt formed in case A.
- **Standard drinking-water FeCl₃ is not proven suitable.** One 40 wt% grade allows up to
  13 mg/kg lead and 2.6 mg/kg arsenic [4]. If the crystals kept all of it, case A
  would give 12.5 mg/kg lead and 2.5 mg/kg arsenic, against limits of 1 mg/kg.
  Actual rejection to the liquor is OPEN. `ferric-chloride-1` lists scrap heavy metals
  as an open issue.
- **NTA must be controlled in the ligand feed.** With full carry-over in case A, the
  product limit allows about 0.11 kg NTA per 100 kg Na₄EDTA. The NTA content of the
  #976 liquor is OPEN.

## Before opening a process folder

Obtain a producing site and output, an isolated yield, and the crystallisation
temperature and pH. Measure solubility in the actual sodium chloride liquor. Confirm
feed impurity limits, wash demand, drying limits for the trihydrate and a treatment
route for chelated iron. **Keep P3** until yield and liquor treatment support a plant
balance.

## Sources

1. [JECFA, Sodium iron(III) ethylenediaminetetraacetate, trihydrate](https://fao.org/fileadmin/user_upload/jecfa_additives/docs/Monograph1/Additive-411.pdf), 53rd JECFA (1999), definition, assay and purity sections.
2. [EFSA ANS Panel, 2018 opinion on ferric sodium EDTA, PMC7009604](https://pmc.ncbi.nlm.nih.gov/articles/PMC7009604/), §3.1.1 identity, §3.1.2 and Table 2 specifications and solubility, §3.1.3 manufacturing process. Process and solubility statements come from the applicant.
3. [Nouryon, Ferrazone product page](https://www.nouryon.com/product/ferrazone-sodium-iron-iii-ethylenediaminetetraacetate-cas-15708-41-5-anhydrous/), product name and trihydrate molar mass.
4. [Brenntag, Ferric chloride 40% technical data sheet](https://royalbrinkman.com/product/attachment/956003880/TDS%20Ferric%20Chloride%2040%25%20%28EN%29%20_BD272735.pdf), MS12566, 13 June 2019, composition and chemical analysis.
