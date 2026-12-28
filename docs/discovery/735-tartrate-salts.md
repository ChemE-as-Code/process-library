# Tartrate salts from L(+)-tartaric acid

Unreviewed discovery brief for [#735](https://github.com/ChemE-as-Code/process-library/issues/735)
under #174. **P3.** Start with food-grade Rochelle salt tetrahydrate.
Pahí lists commercial production [3]. Its capacity by salt and its operating
conditions are **OPEN**. The following are separate product cases.

## Product choices

All three target EU food-additive grade [1, 2]. Technical grades would need
separate buyer specifications. The formula determines the tonne basis even
where the specification expresses assay on a dry basis.

| Product | Cations per tartrate | Crystal form | Grade |
| --- | --- | --- | --- |
| Potassium sodium tartrate (Rochelle salt) | 1 K⁺ and 1 Na⁺ | KNaC₄H₄O₆·4H₂O, tetrahydrate | E 337 |
| Monopotassium hydrogen tartrate (cream of tartar) | 1 K⁺ | KC₄H₅O₆, anhydrous | E 336(i) |
| Sodium tartrate (disodium) | 2 Na⁺ | Na₂C₄H₄O₆·2H₂O, dihydrate | E 335(ii) |

## Boundary and proposed route

Begin at receipt of purchased crystalline E 334, immediately before dissolution.
For integrated production the same stream leaves section B of
[#734](734-tartaric-acid.md). That brief owns both recovery from wine dregs
through washed calcium tartrate tetrahydrate and conversion to purified acid.
Calcium tartrate is solely an upstream intermediate here. Count only the acid
crossing the boundary.

**ASSUMED** aqueous routes. Dissolve the acid and neutralise with the bases
below, venting CO₂ for carbonate feeds. Stop after one acid equivalent for
cream of tartar. For Rochelle salt add KOH first and then NaOH to convert
the hydrogen tartrate to the mixed salt. The latter step and subsequent
cooling have patent precedent [4]. The proposed full sequence is not attributed
to Pahí. Clarify the liquor as needed, concentrate and cool to crystallise,
centrifuge, wash and dry off surface moisture while retaining the specified
hydrate. End at bulk crystals before packaging.

## Theoretical demand per tonne of crystals

Let H₂T denote C₄H₆O₆. Net reactions after allocating water to crystals are

- H₂T + KOH + NaOH + 2 H₂O → KNaT·4H₂O
- 2 H₂T + K₂CO₃ → 2 KHT + CO₂ + H₂O
- H₂T + Na₂CO₃ + H₂O → Na₂T·2H₂O + CO₂

Calculated here from rounded atomic weights [5] (H 1.008, C 12.011,
O 15.999, Na 22.990, K 39.098). Molar masses in kg/kmol are 150.086
for acid, 56.105 for KOH, 39.997 for NaOH, 138.204 for K₂CO₃,
105.988 for Na₂CO₃, 18.015 for water and 44.009 for CO₂.
Multiply 1,000 divided by crystal molar mass by each species' moles per
mole of crystals and its molar mass.

| Case | Crystal kg/kmol | Acid kg | Pure bases kg | Net water kg (+ in, − out) | CO₂ out kg | Water within tonne kg | Residual kg |
| --- | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| E 337 | 282.218 | 531.809 | 198.800 KOH + 141.724 NaOH | +127.667 | 0 | 255.335 | 0.000 |
| E 336(i) | 188.176 | 797.583 | 367.220 K₂CO₃ | −47.867 | 116.936 | 0 | 0.000 |
| E 335(ii) | 230.080 | 652.321 | 460.657 Na₂CO₃ | +78.299 | 191.277 | 156.598 | 0.000 |

Residual = acid + bases + signed net water − CO₂ − 1,000 kg before rounding.
Crystal water is already in the tonne. For example, neutralisation supplies
two of the four waters in Rochelle salt. These ideal balances exclude
circulating solvent, wash water, free moisture and recovery losses.

## OPEN before modelling

- Obtain equilibrium solubilities for KHT–water, Na₂T–water and KNaT–water
  over **ASSUMED** 10–80 °C for screening from cold separation to hot dissolution.
  Identify the stable solids and hydrate transitions before choosing any
  crystalliser temperatures. Check competing solids in mixed K/Na liquors
  and sensitivity to residual acid.
- Measure mother-liquor composition and cake retention to set recycle,
  impurity purge and net tartrate recovery for each product.
- Determine cake moisture, allowable temperature and humidity for each
  crystal form, and drying duty at the required final free moisture.
- Measure product fines in centrifuge liquor and dryer exhaust. Quantify
  collection and redissolution before crediting recovery.

## Source register

1. [Commission Regulation (EU) 231/2012](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02012R0231-20240423),
   entries E 334, E 335(ii), E 336(i) and E 337. EU legal text, specification facts only.
2. [EFSA FAF Panel (2020)](https://doi.org/10.2903/j.efsa.2020.6030),
   product identities and specifications. CC BY-ND, facts in our own words only.
3. [Pahí](https://www.tartaricchemicals.com/), manufacturer and range.
   Commercial website, no open licence assumed.
4. [US 2303605 A](https://patents.google.com/patent/US2303605A/en)
   on Rochelle salt from bitartrate and [US 2303603 A](https://patents.google.com/patent/US2303603A/en)
   on upstream acid recovery. Public patent disclosures, process facts only,
   no licence to reproduce assumed.
5. [CIAAW abridged atomic weights](https://ciaaw.org/abridged-atomic-weights.htm).
   Public scientific reference, individual facts only, no open licence assumed.
6. [Ullmann’s, section 10](https://doi.org/10.1002/14356007.a26_163).
   Licensed encyclopedia, derivative-family pointer only.
