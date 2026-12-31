# Industrial latex production by centrifuging natural rubber latex

[Issue #1345](https://github.com/ChemE-as-Code/process-library/issues/1345) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · **P3**.
No process ID reserved. Calculation maturity and review **not assessed**.

## Route screen

| Route | Commercial scale | Decision |
| --- | --- | --- |
| Centrifuged natural rubber latex | [Sri Trang, corporate profile, LTX panel](https://www.sritranggroup.com/misc/sustainability/20220512-sta-corperate-brochure-en.pdf#page=10) reports seven factories across concentrate grades and offers high-ammonia latex in bulk. Grade-specific throughput **OPEN**. | Screen the high-ammonia grade as a variant of [natural rubber #816](816-natural-rubber.md). The tree supplies the polymer. [Synthetic polyisoprene #1381](1381-polyisoprene.md) starts from monomer. |
| Emulsion styrene-butadiene (SB) latex | Carboxylated paper binder plant capacity **OPEN** | Retain as a synthetic candidate. Stop after stripping and stabilisation, before the coagulation and drying in [SBR #1155](1155-styrene-butadiene-rubber.md). |
| Carboxylated nitrile latex | Dipping-grade capacity **OPEN** | Defer until a liquid grade and recipe are paired. The [NBR route in #1134](1134-nitrile-chloroprene-rubber.md) isolates solid rubber. |
| Acrylic or vinyl-acetate dispersions | Comparable grade throughput **OPEN** | Keep acrylic binder in [#1271](1271-acrylic-ester-polymers.md). Vinyl acetate needs a separate recipe. [#967](967-emulsions.md) disperses existing bitumen for roads. |

[Kirk-Othmer](https://doi.org/10.1002/0471238961), *Latex Technology*, remains a title lead
(chapter DOI, edition and sections **OPEN**). The issue's scope note for
[Ullmann, Rubber, 10. Technology](https://doi.org/10.1002/14356007.a23_421.pub2),
§§1 and 1.2, informs the delivery boundary and quality checks. Neither chapter
was consulted for design values.

## Saleable grade and gate

Count **1 t of high-ammonia natural rubber latex at 60% dry rubber content
(DRC) by mass**, loaded into a bulk tanker (Sri Trang, LTX panel).
Specify 600 kg dry rubber per wet tonne. The remaining 400 kg includes
water, non-rubber solids and preservative. Total solids, mechanical stability
time and ammonia release limits are **OPEN**. Residual synthetic monomer
and polymerisation heat removal do not apply.

Buy preserved field latex at factory reception. Screen and bulk it, condition
and settle it, centrifuge, adjust ammonia, test, store and load. Include
purchased ammonia preservative, conditioning chemicals, any stabilising soap
and wash water. Send screenings, settling sludge and wash effluent to treatment.
Export wet skim as a co-product for separate rubber recovery (**ASSUMED**
offtake, no credit). Without a receiver, include skim treatment or extend
the boundary to crepe production as in #816. Exclude tapping, transport,
customer compounding and dipped-goods manufacture.

For a synthetic alternative, buy styrene (`styrene-1`) or acrylonitrile
(`acrylonitrile-1`), butadiene (`butadiene-1`) and, if selected for
carboxylation, acrylic acid (`acrylic-acid-1`). Include water, surfactant,
initiator, chain-transfer agent and preservative at the gate. Emulsion
polymerisation would precede residual-monomer stripping, stabilisation and
packing. Recovery versus destruction of stripped organics and the residual
monomer specification remain **OPEN**.

## Screening balance per wet tonne

The [Rubber Research Institute of Sri Lanka handbook, vol. 2, ch. 6, opening paragraphs](https://www.rrisl.gov.lk/content/files/downDoc/Hand%20Book-Volume%202-Technology.pdf#page=93)
gives approximately 30% field DRC and 60% concentrate DRC.
Use **ASSUMED** 4.5% skim DRC, midway through the 3–6% range reported in
[#816, process sequence](816-natural-rubber.md) from
[Dunuwila et al., pp. 2–3](https://doi.org/10.3390/resources13010005).
Direct verification of the publisher page is **OPEN** (inaccessible).
The [handbook, ch. 6, skim rubber discussion](https://www.rrisl.gov.lk/content/files/downDoc/Hand%20Book-Volume%202-Technology.pdf#page=103)
describes recovery by coagulation.

Close only the separator. **ASSUMED** feed DRC after conditioning equals
field DRC, with negligible mass change from conditioning, losses and final
ammonia adjustment. For feed F and skim S in kg, F = 1,000 + S and
0.30 F = 600 + 0.045 S. Thus S = 300 / 0.255 and the calculated split is

| Stream | Wet kg | Dry rubber kg | All other material kg |
| --- | ---: | ---: | ---: |
| Field latex in | 2,176.47 | 652.94 | 1,523.53 |
| Concentrate out | 1,000.00 | 600.00 | 400.00 |
| Skim out | 1,176.47 | 52.94 | 1,123.53 |

Skim carries 54.05% of feed mass and 8.11% of incoming rubber.
Both component columns close to rounding. Factory chemical doses, sludge,
wash losses and ammonia emissions remain **OPEN**. Electricity in kWh per
wet tonne should include separator, pumping, agitation and loading over
the same production interval. Meter readings and saleable output **OPEN**.

## Recommendation

Keep **P3**. Qualify this variant within #816 before reserving another
entry. Its low-ammonia inventory includes skim processing and uses a dry
rubber denominator. Confirm a high-ammonia plant's skim outlet, grade
certificate and matched utility records before transferring any inventory.
Deployment of this exact boundary remains **OPEN**.
