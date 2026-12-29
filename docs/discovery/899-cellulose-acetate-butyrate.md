# Cellulose acetate butyrate, 37 wt% butyryl coating grade

[Issue #899](https://github.com/ChemE-as-Code/process-library/issues/899) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: for the cellulose ester family, take cellulose acetate butyrate (CAB) with 13.5 wt% acetyl and 37 wt% butyryl as the next reference case**, made from dissolving pulp by the acid solution process. Acetate and nitrate already have briefs. CAB adds two things they lack: a mixed-anhydride esterification and the separation of acetic from butyric acid.

This is an unreviewed discovery brief, not a design. Maturity is **not assessed** and no process ID is reserved.

Numbers in parentheses such as (1) point to the [sources](#source-register). **ASSUMED** marks a choice without a source, **OPEN** a gap, and *calculated* a value derived here. US patents are located as column:line, or page:line for (5), the European one by paragraph.

## The family

| Ester | Type | Status |
| --- | --- | --- |
| Cellulose acetate | Organic | Covered by [brief 731](731-cellulose-acetate.md) |
| **Cellulose acetate butyrate** | Organic, mixed | **Selected here** |
| Cellulose acetate propionate | Organic, mixed | Separate work: a close variant with propionic in place of butyric acid |
| Cellulose acetate phthalate and other organic esters | Organic | Separate work |
| Cellulose nitrate | Inorganic | Covered by [brief 1469](1469-cellulose-nitrate.md) |
| Cellulose xanthate | Inorganic | Not sold as such here: an intermediate inside `viscose-staple-1` |
| Sulfates, phosphates, borates and others | Inorganic | Separate work, if a saleable grade is found |

### Demonstrated scale

| Product or route | Evidence | Scale |
| --- | --- | --- |
| CAB, commercial | Eastman sells a range of CAB grades (1, Table 1, p. 7) | Eastman capacity **OPEN** |
| CAB, Sanwei Chemical (China) | Existing unit named in a news report of a company announcement, 21 March 2024 (7, project 2) | 1,000 t/a existing, 5,000 t/a planned. Route and completion **OPEN** |
| Butyric anhydride, same company | Same report (7, project 1) | 2,400 t/a existing, 10,000 t/a planned. Completion **OPEN** |
| Cellulose acetate propionate | Eastman sells grades (1, Table 1, p. 7). Sanwei plans a unit (7, project 2) | 3,000 t/a planned, existing capacity **OPEN** |
| CAB charged with butyric anhydride and acetic anhydride | Patent example with 80 g of cellulose (2, [0135]) | Laboratory. Plant use **OPEN** |
| CAB charged with butyric acid and acetic anhydride | Patent example with 3.5 lb of linters (3, 2:39–47) | Bench. Plant use **OPEN** |
| Cellulose acetate and nitrate | See their briefs | Not compared here |

The product is commercial, but no source read ties a plant capacity to a reagent choice. That is the main gap in the route evidence.

## Grade, feed and functional unit

**Grade.** Eastman CAB-381-20: 13.5 wt% acetyl, 37 wt% butyryl and 1.8 wt% hydroxyl, typical values (1, Table 1, p. 7). A distributor lists sales ranges of 12–15, 35–39 and 1.4–2.2 wt%, with at most 3.0 wt% moisture (6, property list). It is supplied as a dry, free-flowing powder (8, description).

**Feed.** Dissolving-grade softwood pulp with at least 94 % alpha-cellulose (2, [0135]). The same patent prefers 95–98 % and links low-alpha pulp to poor solubility of the ester (2, [0049]). Pulp moisture and hemicellulose are **OPEN**. The balance treats the feed as pure, dry cellulose (**ASSUMED**).

**Outlet.** Washed and dried CAB powder at the plant gate, before compounding or dissolution in solvent.

**Functional unit.** 1 t of CAB, dry basis, with the composition above. Report moisture separately.

### From weight per cent to degree of substitution

The degree of substitution (DS) counts groups per anhydroglucose unit (AGU).

**Molar masses.** Every molar mass in this brief is *calculated* from the abridged standard atomic weights H 1.008, C 12.011, O 15.999, Na 22.990, Mg 24.305 and S 32.06 (10, table rows for these elements).

| Group or compound | Formula | g/mol (*calculated*) |
| --- | --- | ---: |
| AGU | C6H10O5 | 162.141 |
| Acetyl | C2H3O | 43.045 |
| Butyryl | C4H7O | 71.099 |
| Hydroxyl | OH | 17.007 |
| Water | H2O | 18.015 |
| Acetic acid | C2H4O2 | 60.052 |
| Butyric acid | C4H8O2 | 88.106 |
| Acetic anhydride | C4H6O3 | 102.089 |
| Butyric anhydride | C8H14O3 | 158.197 |
| Sulfuric acid | H2SO4 | 98.072 |
| Magnesium sulfate, anhydrous | MgSO4 | 120.361 |
| Magnesium acetate, anhydrous | Mg(C2H3O2)2 | 142.393 |
| Magnesium acetate tetrahydrate | Mg(C2H3O2)2·4H2O | 214.453 |
| Sodium acetate, anhydrous | NaC2H3O2 | 82.034 |

Each acyl group replaces one hydrogen, so it adds 42.037 (acetyl) or 70.091 (butyryl).

```text
M      = 162.141 + 42.037 DS_Ac + 70.091 DS_Bu
w_Ac   = 43.045 DS_Ac / M          w_Bu = 71.099 DS_Bu / M
so M   = 162.141 / (1 - 0.135 x 42.037/43.045 - 0.37 x 70.091/71.099) = 322.09 g/mol
DS_Ac  = 0.135 x 322.09 / 43.045 = 1.010
DS_Bu  = 0.370 x 322.09 / 71.099 = 1.676
DS_OH  = 3 - 1.010 - 1.676       = 0.314   (1.66 wt% hydroxyl)
```

The listed 1.8 wt% hydroxyl gives DS_OH = 0.018 × 322.09 / 17.007 = 0.341, and a sum of 3.027 instead of 3. The three listed values are therefore slightly inconsistent, as rounded typical values can be. This brief uses **DS_OH = 0.314, by difference**. The patent describes the same convention, with a maximum DS of 3.0 for esters of conventional molecular weight (2, [0121]–[0122]).

## Process

1. **Activation.** Pulp is soaked in water, then the water is displaced with acetic acid and next with butyric acid (2, [0135]). Water left in the pulp consumes anhydride.
2. **Esterification.** Butyric and acetic anhydrides react with the pulp in butyric acid, with sulfuric acid as catalyst. The example starts at 15 °C and later holds 78.3 °C for 11.2 h (2, [0135]). The ester dissolves as it forms, giving a viscous "dope".
3. **Hydrolysis.** Aqueous acetic acid destroys the excess anhydride and removes combined sulfur and some acyl groups (2, [0050]). The example holds 65 °C for 7.5 h (2, [0135]). An older patent works at 100–110 °F (38–43 °C), with acid making up 88–98 % of the liquid (3, 2:24–33).
4. **Neutralisation.** Magnesium acetate, or another alkali or alkaline earth salt, converts the sulfuric acid to sulfate (2, [0051]).
5. **Precipitation and washing.** The filtered dope is poured into water, and the solid is washed free of acids and salts (2, [0135]). The older patent precipitates into aqueous acetic acid (3, 2:67–70).
6. **Drying** to powder: about 50 °C under vacuum in the example (2, [0135]).
7. **Acid recovery.** Spent liquor and strong washings are dewatered, and the acetic and butyric acids are separated. See [below](#acid-recovery).
8. **Anhydride exchange.** Recovered and fresh butyric acid react with acetic anhydride to butyric anhydride, and acetic acid distils off. A CC BY simulation study gives the reaction and a two-column scheme with a product above 94 mol% (9, section on the traditional process and Table 3).

**Warning on the recipe: Example 2 of (2) is not the selected grade.** It is close in acyl content only, and differs in two ways.

- **Hydroxyl.** The example reports DS_Ac 1.04 and DS_Bu 1.78 (2, [0135]), so M = 330.62 g/mol. This gives 13.5 wt% acetyl and 38.3 wt% butyryl (*calculated*), inside the sales ranges (6, property list). With a maximum DS of 3, as used for the grade here, DS_OH is 3 − 1.04 − 1.78 = 0.18, or 0.18 × 17.007 / 330.62 = **0.93 wt% hydroxyl** (*calculated*). That is **below the 1.4–2.2 wt% sales range** (6, property list). The patent prints 2.06 wt% (2, [0135]) because it assumes a maximum DS of 3.22 for its short chains (2, [0118]): (3.22 − 2.82) × 17.007 / 330.62 = 2.06 wt%. Both are values by difference. A titrated hydroxyl content for this example is **OPEN**, so it cannot be shown to meet the grade.
- **Chain length.** Its number-average molecular weight is 4,448 (2, [0135]). CAB-381-20 is listed at 70,000 (1, Table 1, p. 7).

The patent uses more catalyst, heat or time to shorten the chains on purpose (2, [0053]). Its temperatures, times and charge are therefore **not** design values for this grade. A recipe that gives the grade's hydroxyl content and viscosity is **OPEN**.

**Alternative charge.** The older patent uses no butyric anhydride: butyric acid, acetic anhydride and a little acetic acid go straight into the mixer (3, 2:39–54). It aims at lower-butyryl film grades (3, 1:58–65). Whether this reaches 37 wt% butyryl is **OPEN**. If so, step 8 disappears and the net balance below stays the same.

## Boundary

**Inside:** steps 1–8, solvent recovery for the acid extraction, vent treatment and wastewater pretreatment.

**Outside:** pulp, acetic anhydride, butyric acid, sulfuric acid and magnesium salt production, regeneration of acetic anhydride from the exported acetic acid, final wastewater treatment, compounding and use.

**Crossing the gate:** CAB, recovered acetic acid, sulfate-bearing wastewater, vents, and cellulose fines or degraded ester.

## Reactions

Per hydroxyl group, with Cell-OH one of the three on each AGU:

```text
Esterification   Cell-OH + (CH3CO)2O     -> Cell-OCOCH3 + CH3COOH
                 Cell-OH + (C3H7CO)2O    -> Cell-OCOC3H7 + C3H7COOH
Hydrolysis       Cell-OCOR + H2O         -> Cell-OH + RCOOH
Quench           (RCO)2O + H2O           -> 2 RCOOH
Exchange         2 C3H7COOH + (CH3CO)2O  -> (C3H7CO)2O + 2 CH3COOH
Neutralisation   H2SO4 + Mg(CH3COO)2     -> MgSO4 + 2 CH3COOH
```

The mixed acetic-butyric anhydride also forms and can transfer either group. It changes the kinetics and the acetyl to butyryl ratio, not the net balance.

## Screening mass balance per t of dry CAB

**Basis, all ASSUMED:** full esterification to DS 3, then hydrolysis to the target; acetyl and butyryl leave in the ratio of the product; each group comes from its own anhydride; no losses, side reactions or chain-end correction. Catalyst and excess are left out of this table and treated below.

- AGU per t: 1000 / 322.09 = 3.1047 kmol.
- DS before hydrolysis: acetyl 1.010 × 3 / 2.686 = 1.128, butyryl 1.676 × 3 / 2.686 = 1.872.
- Hydrolysis water: 0.314 × 3.1047 × 18.015 = 17.5 kg.

**Step balances** (*calculated*, kg/t CAB)

| Step | In | Out |
| --- | --- | --- |
| Exchange | Butyric acid 1,024.1, acetic anhydride 593.3 | Butyric anhydride 919.4, acetic acid 698.0 |
| Esterification and hydrolysis | Cellulose 503.4, acetic anhydride 357.6, butyric anhydride 919.4, water 17.5 | CAB 1,000.0, acetic acid 232.3, butyric acid 565.6 |

**Overall, with butyric acid and butyric anhydride recycled inside**

| In | kmol/AGU | kg/t | Out | kmol/AGU | kg/t |
| --- | ---: | ---: | --- | ---: | ---: |
| Cellulose | 1 | 503.4 | CAB, dry | 1 | 1,000.0 |
| Acetic anhydride | 3 | 950.9 | Acetic acid | 6 − 1.010 = 4.990 | 930.3 |
| Butyric acid, net | 1.676 | 458.5 | | | |
| Water, hydrolysis | 0.314 | 17.5 | | | |
| **Total** | | **1,930.3** | **Total** | | **1,930.3** |

**Closure residual: 0.0 kg/t** at the printed precision (below 10⁻⁹ kg/t unrounded). Carbon closes at 76.70 kmol/t on both sides. This checks the arithmetic, not the assumptions.

The overall result depends only on three acylations per AGU and the final composition, not on how the hydrolysis splits between the groups. **Acetic acid leaves in almost the mass of the CAB.** Its use decides much of the inventory.

### Excess, recycle and catalyst

Example 2 (2, [0135]) shows how far a laboratory charge can be from the stoichiometric demand. Its product is not the selected grade (see the [warning](#process) above), so it is used only for the size of the loops. It uses 80 g of cellulose (taken as dry, **ASSUMED**), or 0.4934 mol AGU. All results are *calculated*.

| Quantity | Stoichiometric, selected grade | Example 2 |
| --- | ---: | ---: |
| Butyric anhydride, mol/AGU | 1.872 | 246.4 / 158.197 / 0.4934 = 3.157 |
| Acetic anhydride, mol/AGU | 1.128 | 98.8 / 102.089 / 0.4934 = 1.961 |
| Total anhydride, mol/AGU | 3 | 5.118, an excess of 71 % |

- **Yield.** The product's AGU mass is 330.6 g/mol, so 0.4934 mol could give 163.1 g. The example isolated 132 g, or 81 %. The fate of the rest is **OPEN**.
- **Acid to recover.** Acyl groups charged less those in 163.1 g of product leave as free acid once the liquor is quenched. The charge includes 381.6 g of butyric acid (335 g in the wet pulp, **ASSUMED** all butyric acid, plus 46.6 g) and 114.25 g of acetic acid. The result is 579 g of butyric and 200 g of acetic acid, or **3.5 and 1.2 t per t of CAB** at full yield. The two displacement washes, about 2 L each, are not included.
- **Why losses matter.** Net butyric acid demand is 0.46 t/t, but about 3.5 t/t circulates. Losing 1 % of the circulating acid would add 35 kg/t, or 8 % of the net demand.
- **Catalyst.** 3.42 g of sulfuric acid (2, [0135]) per 163.1 g of product is 21.0 kg per t of CAB at full yield. It is taken as pure H2SO4 (**ASSUMED**). Complete neutralisation to anhydrous magnesium sulfate alone (**ASSUMED**) gives 21.0 × 120.361 / 98.072 = 26 kg/t of salt.
- **Neutraliser dose: OPEN.** The example adds 4.5 g of magnesium acetate and 1.7 g of sodium acetate (2, [0135]) to 2 × 3.42 / 98.072 = 0.0697 mol of acid equivalents. The sodium salt is taken as anhydrous (**ASSUMED**). If the magnesium salt is anhydrous, the base is 2 × 4.5 / 142.393 + 1.7 / 82.034 = 0.0839 mol, or 1.2 per acid equivalent. If it is the tetrahydrate, the base is 2 × 4.5 / 214.453 + 1.7 / 82.034 = 0.0627 mol, or 0.9. The patent does not say which, and prints the formula wrongly.

These figures come from one laboratory recipe. They show the size of the loops and are not plant consumption.

## Acid recovery

A DuPont patent states that both acetic and butyric acids are recovered when CAB is made (4, p. 2, right column, lines 61–67). It gives 20–30 % mixed acids for the filtrate from the related acetate propionate (4, p. 2, right column, lines 27–33). At 25 % (**ASSUMED** for CAB), the 4.8 t of acid above would carry 4.8 × 75 / 25 = 14 t of water per t of CAB (*calculated*). The laboratory method, 20–30 volumes of water (2, [0135]), would be far more dilute and is unsuitable for recovery.

Proposed order, **ASSUMED** until equilibrium data are found:

1. Heat-treat or filter the liquor. Dissolved ester otherwise precipitates and stabilises emulsions in the extractor (4, p. 1, left column, lines 37–46).
2. Extract both acids with a solvent, distil off the solvent and strip the raffinate.
3. Split the dry acids by distillation. An early patent reports that water must go first: butyric acid forms a constant-boiling mixture with water, whereas the anhydrous acids separate by simple fractional distillation (5, p. 1:16–31).
4. Send butyric acid to activation and anhydride exchange. Return part of the acetic acid to activation and hydrolysis, and export the net amount.

Magnesium sulfate stays in the raffinate. Acetate in the neutraliser adds to the acetic acid.

## Library links

| Stream | Entry | Status |
| --- | --- | --- |
| Acetic anhydride | `acetic-anhydride-1` | Producer exists. It uses 1.246 kg of acetic acid per kg (its `process.yaml`, input `feed:AA`), so 951 kg needs 1,185 kg. The exported 930 kg could cover 79 % of that (*calculated*), if its purity is accepted |
| Acetic acid, make-up | `acetic-acid-1` | Producer exists |
| Dilute acid recovery | `acetic-acid-recovery-1` | Design brief for 10–40 wt% acetic acid with methyl tert-butyl ether. It does not treat butyric acid, so the scheme cannot be reused unchanged |
| Butyric acid | None | **No library producer.** `n-butyraldehyde-1` makes the likely precursor, but the oxidation step is missing |
| Butyric anhydride | None | **No library producer.** Made inside this boundary |
| Dissolving pulp | None | **No library producer.** `viscose-staple-1` buys it, and `kraft-pulp-1` makes market pulp, which is not shown to be a substitute |
| Magnesium acetate, oxide or carbonate | None found | **No library producer** |
| Sulfuric acid | `sulfuric-acid-1` | Producer exists |

## Open questions

**Blocking a Tier 1 entry (balance and inventory)**

1. **Plant recipe** for a high-viscosity 37 wt% butyryl grade with 1.4–2.2 wt% hydroxyl (6, property list): anhydride excess, liquor ratio, catalyst, yield and pulp moisture.
2. **Reagent choice at scale:** purchased or on-site butyric anhydride, or butyric acid with acetic anhydride.
3. **Acid separation:** acid strength of the CAB liquor, recovery of each acid, solvent losses, and butyric acid in the exported acetic acid.
4. **Neutralisation:** magnesium compound, dose, residual sulfate in the product and salt load in the wastewater.
5. **Utilities:** steam for recovery, wash water, refrigeration for the esterifier and dryer duty. No plant data were found.
6. **Butyric acid background:** an oxidation process or a citable inventory.

**Also blocking a Tier 2 entry (simulated flowsheet)**

7. Liquid-liquid and vapour-liquid equilibria for water, acetic acid, butyric acid and solvent, including salt effects.
8. Kinetics of esterification, acyl exchange, hydrolysis and chain shortening, with the reaction heat.
9. Dope viscosity, precipitation behaviour and liquor held in the washed solid.
10. Safety and emissions: runaway from anhydride and water, corrosion by hot acids with sulfuric acid, dust explosion, and butyric acid odour in vents and wastewater. **Not assessed.**

**Next step:** find a plant-scale recipe and acid recovery data (questions 1–3), then repeat the balance with real excess, yield and losses. Propionate can follow as a variant.

## Source register

Only sources opened for this brief are listed. Facts are restated in our own form; nothing is reproduced.

| No. | Source | Read | Access and licence |
| --- | --- | --- | --- |
| 1 | [Eastman cellulose esters for formulated products](https://www.nagase.com/content/dam/nagase-www/ja/products/cellulose-ester/pdf/E325.pdf), hosted by Nagase | Table 1, p. 7, and nomenclature, p. 5 | Free to read, copyright Eastman. Facts only |
| 2 | [EP 2 301 973 A2](https://data.epo.org/publication-server/rest/v1.2/patents/EP2301973NWA2/document.pdf), low molecular weight cellulose mixed esters | [0045]–[0053], [0117]–[0123], Examples 1 and 2 | Free to read, published application. Facts only |
| 3 | [US 2,834,776](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/2834776), hydrolysed cellulose acetate butyrates, Eastman Kodak, 1958 | Whole patent | Free to read, expired US patent. Facts only |
| 4 | [US 2,138,582](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/2138582), recovery of lower aliphatic acids, DuPont, 1938 | Pages 1 and 2 | Free to read, expired US patent. Facts only |
| 5 | [US 1,835,700](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/1835700), separating acetic and butyric acids, Commercial Solvents, 1931 | Pages 1 and 2 | Free to read, expired US patent. Facts only |
| 6 | [ChemPoint, CAB-381-20](https://www.chempoint.com/products/eastman/eastman-cellulose-esters/cellulose-acetate-butyrate/cab-381-20) | Property list | Free to read, copyrighted page. Facts only |
| 7 | [Sohu news report on Sanwei Chemical (002469.SZ)](https://www.sohu.com/a/765825347_323087), 21 March 2024, in Chinese | Capacity statements, machine-extracted | Free to read, copyrighted. Facts only. Secondary source: check against the company's filing |
| 8 | [Eastman, CAB-381-20 product page](https://www.eastman.com/en/products/product-detail/71001229/eastman-cellulose-acetate-butyrate-cab-381-20) | Description | Free to read, copyrighted page. Facts only |
| 9 | [Chen et al. (2020), Processes 8(1), 1](https://www.mdpi.com/2227-9717/8/1/1), butyric anhydride by reactive distillation | Process description and Table 3 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Simulation, not plant data |
| 10 | [IUPAC CIAAW, abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm) | Rows for H, C, O, Na, Mg and S | Free to read, no open licence identified. Facts only |

The Ullmann and Kirk-Othmer chapters named in the issue were not opened, and no value here comes from them. Library facts come from the `process.yaml` and `DESIGN.md` files named in the text.
