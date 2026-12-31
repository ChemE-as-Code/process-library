# Biotin by hydrogenation and acid deprotection

[Issue #1374](https://github.com/ChemE-as-Code/process-library/issues/1374) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · **P3**.
No process ID reserved. Calculation maturity and review **not assessed**.

## Route screen

The *Biotin* title in [Kirk-Othmer](https://doi.org/10.1002/0471238961)
is a lead only. Chapter edition, DOI and relevant sections remain **OPEN**.

| Route | Deployment evidence | Decision |
| --- | --- | --- |
| Chemical finishing from dibenzylbiotin | [EFSA renewal assessment, §3.1.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11815321/) reports 15 production batches across the ADISSEO, DSM and NHU submission. | Commercial benchmark. Stage recoveries and solvent inventories for those plants are **OPEN**. |
| Hydrogenation of a benzyl- and phenylethyl-protected unsaturated acid followed by deprotection | [US4876350A, examples E and F](https://patents.google.com/patent/US4876350A/en) gives laboratory isolations. The protecting groups differ from the EFSA route. Producer adoption and capacity **OPEN**. | Select for screening because the isolated intermediate links the examples. |
| Fermentation | [Microbial biotin study, abstract](https://pubmed.ncbi.nlm.nih.gov/31085296/) reports research-scale production. Commercial deployment **OPEN**. | Defer pending evidence of isolated feed-grade product, recovery and waste treatment at plant scale. |

## Product and process boundary

Target **1 kg of bulk crystalline D-(+)-biotin** for feed, before dilution
or premixing. Use the minimum 97% purity reported in
[EFSA §3.1.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11815321/) as the
screening specification. Water content is **OPEN**. Loss on drying alone
does not identify water. Release requires evidence of assay, optical identity
and residual solvent compliance for this route.

**ASSUMED** purchase of the stereochemically defined ylidene pentanoic acid
in [example E](https://patents.google.com/patent/US4876350A/en) to start
at the first of the linked finishing steps. Supplier availability is **OPEN**.
Upstream ring formation, diastereomer separation and side-chain installation
stay with the supplier. Carry rejected diastereomers and resolution mother
liquors as upstream organic waste pending evidence of recycle (amounts and
actual destinations **OPEN**). No resolution occurs inside the finishing train.

Hydrogenate over supported palladium, filter and evaporate the alcohol.
Remove the protecting groups with hydrobromic acid. Extract with toluene,
strip the aqueous phase under vacuum, redissolve the residue in water and
extract with chloroform. Concentrate and cool the aqueous phase to form
crystals ([examples E–F](https://patents.google.com/patent/US4876350A/en)).
Include final filtration and drying to the bulk product gate (**ASSUMED**
to deliver a handleable solid). Packaging and feed blending are downstream.

## Screening balance

[Example E](https://patents.google.com/patent/US4876350A/en) reports 72%
hydrogenation yield and [example F](https://patents.google.com/patent/US4876350A/en)
reports 72% through deprotection and crystallisation. Their nominal cumulative
molar yield is **0.72 × 0.72 = 51.84%**. **ASSUMED** full retention during
final solids handling and on-spec crystals for this first screen because
there is no separate finishing yield or demonstrated release assay.

Scale the actual isolated masses directly to avoid compounding rounding in
the reported yields. Example F gives 40 mg crystals from 100 mg protected
acid, requiring 2.50 kg intermediate per kg crystals. Example E gives
56.1 mg intermediate from 78.6 mg feed, hence 2.50 × 78.6 / 56.1 =
**3.50 kg purchased unsaturated acid**. The intermediate stays internal.

| Purchased charge | Laboratory basis | Gross requirement per kg crystals |
| --- | --- | --- |
| Hydrogen, isopropanol and palladium on carbon | [E](https://patents.google.com/patent/US4876350A/en), per 56.1 mg isolated oil, 5 mL alcohol and 39 mg catalyst with 5% Pd | Hydrogen including flushing **OPEN**, 223 L alcohol and 1.74 kg supported catalyst |
| Aqueous hydrobromic acid and toluene | [F](https://patents.google.com/patent/US4876350A/en), per 40 mg crystals, 4 mL of 48% acid and 5 mL toluene | 100 L acid solution and 125 L toluene |
| Water and chloroform | [F](https://patents.google.com/patent/US4876350A/en), 10 mL each per 40 mg crystals | 250 L each |

These are gross laboratory ratios. **ASSUMED** destinations for screening
are metals reclamation for filtered catalyst, solvent recovery for condensed
alcohol and the toluene extract, segregated hazardous waste treatment for
chloroform extract and recovery bottoms containing organic cleavage products,
and neutralisation followed by wastewater treatment for acidic condensate
and crystal mother liquor. Route hydrogen purge to controlled gas disposal
and acid vapours to scrubbing. Scrubber and neutralisation reagents, wash
water, utilities, losses, recovery fractions and net purchases are **OPEN**.
Credit no recycle or saleable co-product.

## Qualification and priority

Retain **P3**. Seek a producer balance linking the actual protected feed to
released crystals, especially catalyst reuse, solvent recovery, stereochemical
losses and bromide disposal. The laboratory catalyst charge makes extrapolation
particularly uncertain. Batch campaigns and multipurpose scheduling are outside
this brief. A later Tier 2 batch entry would need a dedicated train, batch
cycle and per-batch cleaning and purge inventory under
[proposed ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md).

Keep [vitamin E](1504-vitamin-e.md), [vitamin D3](1665-vitamin-d3.md),
[niacin](https://github.com/ChemE-as-Code/process-library/tree/main/processes/niacin-1)
and [thiamine](https://github.com/ChemE-as-Code/process-library/tree/main/processes/thiamine-1)
as separate product systems. Their yields and equipment duties do not
establish a biotin design basis.
