# Bismuth refining

**Unreviewed discovery brief for [#771](https://github.com/ChemE-as-Code/process-library/issues/771) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID, tier or maturity assigned.

**ASSUMED** marks a modelling choice, **OPEN** a missing observation and *calculated* arithmetic from stated inputs. Numbers in parentheses refer to the [source register](#source-register).

## Route selection

| Route | Industrial evidence | Decision |
| --- | --- | --- |
| Lead bullion | EPA records by-product Bi at ASARCO, Omaha, Nebraska (1, A). This is historical evidence. EPA describes both thermal and electrolytic lead routes separately. | Select Kroll–Betterton dross because (2) bounds the feed assay and (1) follows refining through to metal. The combined sequence below is a screening case. Its use at Omaha is **OPEN**. |
| Other primary metals | Masan reports Bi concentrate alongside tungsten and copper at Nui Phao, Vietnam (3). | Concentrate would require a separate conversion balance before metal refining. |
| Secondary Bi | Umicore collects Bi in an intermediate at Hoboken, Belgium. External toll processors produce bismuth metal from that intermediate (4). | The fraction originating in scrap and the grade of the recovered Bi stream are **OPEN**. Keep this feed separate. |

## Reference boundary

| Gate | Definition |
| --- | --- |
| Outside | Mining, smelting and lead refining through Ca/Mg addition and skimming at the host lead refinery (#1063). Also exclude subsequent alloy or compound manufacture and off-site residue treatment. |
| Feed | As-skimmed Kroll–Betterton dross from lead bullion, 3–6 mass % Bi with Pb dominant and residual Ca and Mg (2, claim 1). Confirm the receiving assay before sizing. |
| Inside | Remelt, upgrade with returned lead chloride, cupel to about 15–25 mass % Bi and skim PbO (2, claims 5–6). Apply the caustic and zinc separation sequence from (1, B, Refining) to the enriched alloy, then chlorinate. **ASSUMED** integration pending an impurity assay. Include fume capture and internal salt return. |
| Host returns | **ASSUMED** return of PbO cupel slag and surplus PbCl₂ slag after internal recycle to the host lead smelter for Pb recovery. |
| Intermediate | Crude molten bismuth metal after chloride skimming, before oxidative finishing. Mass and purity **OPEN**. |
| Product | Air and caustic finish, slag removal and casting. Functional unit of 1 t refined metal at the refinery gate at 99.999 mass % Bi (1, B, Refining). |

Claim 6 of (2) ties PbCl₂ reuse to the endpoint in claim 5. At 30% Bi or higher, the patent description indicates that Ca and Mg removal will probably require supplemental caustic or air. PbCl₂ recycle closure is **OPEN** pending measurement of chloride production and upgrading demand.

## Reaction bookkeeping

Idealised atom balances follow the operations in (1, B, Betterton-Kroll and Refining) and (2, claim 6). Phase identities beyond the cited ternary compound and chloride circuit are **ASSUMED** for screening.

- Host capture and dross skimming follow Ca + 2 Mg + 2 Bi → CaMg₂Bi₂. Entrained liquid Pb travels with the skim.
- Dross upgrading releases Bi through CaMg₂Bi₂ + 3 PbCl₂ → CaCl₂ + 2 MgCl₂ + 3 Pb + 2 Bi.
- Oxidative drossing removes lead through 2 Pb + O₂ → 2 PbO. Parkes skimming transfers Ag into a Zn-rich phase. Ag(in alloy) → Ag(in skim) conserves Ag without imposing a fixed Zn demand.
- Chlorination gives Pb + Cl₂ → PbCl₂ and Zn + Cl₂ → ZnCl₂. Track recycled PbCl₂ separately from any purge.
- For pyrometallurgical finishing, represent residual tin oxidation and caustic capture by Sn + O₂ → SnO₂ and SnO₂ + 2 NaOH → Na₂SnO₃ + H₂O. Actual tin loading and slag speciation are **OPEN**.

## Screening balance

Use kg of contained Bi per functional unit. Let F be kg of incoming dross, x its Bi mass fraction and R the overall fraction of feed Bi reaching saleable metal, after internal returns.

| Stream | Bi (kg) |
| --- | ---: |
| Incoming dross | Fx = 999.99/R |
| Refined metal | 1,000 × 0.99999 = 999.99 *calculated* |
| Net oxide and chloride slags | S **OPEN** |
| Other exported skims and dross | D **OPEN** |
| Net flue dust | P **OPEN** |
| Unreconciled residual including other losses and stock change | Fx − 999.99 − S − D − P **OPEN** |

At the theoretical limit R = 1, *calculated* feed is 16,666.5 kg at 6% Bi or 33,333 kg at 3% (2). Each is a lower bound at that assay. The total available for losses and residual is 999.99(1/R − 1) kg. Example 1 of (2) reports rising slag Bi concentration as the bath enriches. Without corresponding skim weights, concentration cannot establish S or R.

**Contained Pb per functional unit.** Both Pb and Bi require recovery from the dross (2, description). Taking Pb as the balance after Bi, 0.4–1.5% Ca and 1–2% Mg (2, claim 1), the *calculated* Pb input at R = 1 ranges from 16,666.5 × (1 − 0.06 − 0.015 − 0.02) to 33,333 × (1 − 0.03 − 0.004 − 0.01) kg, or about 15.1–31.9 t. Pb outputs are **OPEN**. Expect most Pb in the two host returns. Reconcile their contained Pb with Pb in product, other residues, losses and stock changes, excluding internally recycled PbCl₂.

Fresh Ca and Mg attributed at the host, and fresh Cl₂, NaOH and Zn inside the boundary, are each **OPEN** in kg per tonne of product. Resolve excess additions, chloride recycle and Zn recovery before converting reaction requirements into purchases.

## Co-product allocation

Follow [system model §2](../system-model.md). Subdivide dedicated Bi operations first. The host's main product is refined lead. For shared burdens at the split, **ASSUMED** mass allocation pending confirmation that dross is below 1% of output mass and lead is the only remaining comparator. Treat Pb returned in both slags as an internal transfer to the host. For the dross mass share, subtract the assayed mass of returned Pb from F, excluding oxygen and chlorine from the deduction. Use this net dross mass and actual outgoing refined lead mass for both the 1% test and allocation. Include other saleable outputs if present.

Exclude outputs below 1% by mass from the price test only. If qualifying products have a highest-to-lowest price per kg ratio above five, switch to economic shares proportional to mass times gate price. Otherwise retain mass. Obtain matched prices for dross (on the same net basis) and lead on the same market and date. Refined Bi price alone cannot value a Pb-rich skim. Check exported precious-metal skims for a further split.

## Next deliverable

Prepare a **linked lead-refinery and Bi campaign balance**. Pair bullion and skim weights with assays, weigh each residue and return, reconcile crude and finished metal against inventory changes, and record reagent purchases, fuel, electricity and stack losses. Verify the combined route at one site and document the host allocation calculation before design.

## Source register

All accessed 2026-12-28. Operator pages supply site facts only.

1. [US EPA, Bismuth](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/id4-bis.pdf), A and B. US federal report, public-domain agency text.
2. [US 5234492 A, Refining of bismuth](https://patents.google.com/patent/US5234492A/en), description, claims 1, 5 and 6, and Example 1. Public patent disclosure, factual use only.
3. [Masan High-Tech Materials, Nui Phao Mining Company](https://masanhightechmaterials.com/subsidiary/nui-phao-mining-company/), commercial product streams. Operator copyright.
4. [Umicore, Process](https://www.umicore.com/en/about/recycling/precious-metals-refining/process/), Hoboken feed description and base metals operations. Operator copyright.
