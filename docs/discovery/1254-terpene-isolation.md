---
stage: design-brief/v1
issue: 1254
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: bio-based-chemicals
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
# Terpene isolation from gum turpentine

[Issue #1254](https://github.com/ChemE-as-Code/process-library/issues/1254) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · P3 · unreviewed.
Calculation maturity not assessed. Discovery only. No process ID reserved.

Select **one tonne of bulk liquid α-pinene cut at 98 wt%** from delivered
*Pinus elliottii* gum turpentine. The mass specification is **ASSUMED** to
match [camphene #1536](1536-pinene-terpene-chemicals.md) at its purchased-feed gate.
No optical grade is specified.

## Route selection

| Candidate | Separation to investigate | Reason for decision |
| --- | --- | --- |
| Limonene from orange peel oil | Vacuum rectification (**ASSUMED**) | [Juice #1011](1011-juice-processing.md) groups peel oil and limonene in its yield estimate. Need separate quantities to avoid counting already recovered limonene as feed. |
| Menthol from mint oil | Cooling crystallisation and draining mother liquor (**ASSUMED**) | Feed stereochemistry, solubility curve and retained oil in crystals are **OPEN**. |
| α-Pinene from gum turpentine | Fractionation [C] | Species-specific feed estimate [A], industrial output [B] and a documented grade [C] support a screen with a separate β-rich cut. |

Foshan Sanshui Jingze reports annual production of 6,000 tons of α-pinene
and 3,000 tons of β-pinene [B]. Separately, Acros identifies a nominal
98% (1S)-(−)-α-pinene grade obtained by fractionating pine-resin turpentine [C].
The gas chromatography (GC) specification is at least 97.5%, and the lot
tested at 99.2% [C]. Neither figure establishes the assumed 98 wt% assay.
These establish scale and route independently. Deployment of the exact
species, operating conditions and mass assay together remains **OPEN**.

## Oil and hand-over

Farming, tapping, oil extraction and separation from [gum rosin #1229](1229-natural-resins.md)
are upstream. For this chain [#1264](https://github.com/ChemE-as-Code/process-library/issues/1264)
hands over bulk unfractionated oil at receipt. Charge the oil once and assign
all pinene fractionation here. If #1264 supplies finished cuts instead, omit
this block entirely. Pulping and sulfate recovery via the open activity
`turpentine-sulfate-digester-relief` are outside this gum route.

| Delivered oil | Screening wt% | Basis |
| --- | ---: | --- |
| α-Pinene | 60 | Approximate proportion [A], mass basis **ASSUMED** |
| β-Pinene | 30 | Approximate proportion [A], mass basis **ASSUMED** |
| Undetermined rest | 10 | *Calculated* by difference. Water and individual minor compounds **OPEN** |

## Separation and balance

**ASSUMED** batch sequence for screening. Charge a closed still, evacuate to
10 kPa absolute at the column head, establish reflux, then condense and
collect the α-rich overhead. Switch receivers on assay and take a β-rich
second cut. Cool each cut for bulk storage. Stop heating at an **ASSUMED**
120 °C pot ceiling to limit thermal exposure and drain the heel. The ceiling
is a modelling constraint. Degradation onset, allowable residence time,
pressure drop and achievable cut quality before shutdown are **OPEN**.
Heat remains **OPEN** pending charge temperature, heat capacities, boil-up
including reflux, latent heats and batch losses.

Oil-side kg per tonne of reference cut, before allocation. Feed charge and
all outlet component splits are **ASSUMED** to test closure. Feed components,
row totals and sums are *calculated*. Assume no reaction.

| Stream | α-Pinene | β-Pinene | Undetermined | Total |
| --- | ---: | ---: | ---: | ---: |
| Delivered oil | 1050 | 525 | 175 | 1750 |
| Reference cut | 980 | 15 | 5 | 1000 |
| β-rich co-product | 65 | 500 | 15 | 580 |
| Still residue to treatment | 4 | 9 | 153 | 166 |
| Unrecovered VOC to air | 1 | 1 | 2 | 4 |
| Total out | 1050 | 525 | 175 | 1750 |

*Calculated* closure error = (1750 − 1750) / 1750 = 0%.
Reference assay = 980 / 1000 = 98 wt%. α recovery to reference cut =
980 / 1050 = 93.33%. The β cut accounts for 65 of the 70 kg of α
missing from the reference cut. Test receiver timing against both assays.

## Separate downstream products

All conversion and finishing below are excluded. The following interfaces
use the route discussions in #1536 and [pine oil #1712](1712-pine-oil-terpineol.md).

| Product | Separate operation |
| --- | --- |
| Camphene | Isomerise the α cut in #1536. Verify whether its assumed inert impurities react. |
| Synthetic pine oil | Hydrate α-pinene via terpin hydrate and dehydrate in #1712. Rebase its pure feed on contained α and qualify impurities first. |
| Myrcene | Qualify or refine the β cut before pyrolysis. |
| Geraniol | Separate from the alcohol mixture after myrcene hydrochlorination and saponification. |
| Nerol | Track its own recovered cut from that shared conversion. |
| Linalool | Track its own recovered cut from the same mixture. Charge the shared conversion only once. |

## Joint burdens

Apply [system model §2](../system-model.md#2-multi-functionality).
Assign dedicated receiver cooling and transfers directly. Shared feed and
reflux remain joint. **ASSUMED** both saleable liquids leave at the same
temperature and pressure, with no distinct state-based exergy driver or fuel
service. Both exceed the 1% mass screen. Comparable gate prices per kg are
**OPEN**. Above a high/low ratio of 5 use economic shares based on revenue,
otherwise use mass (*calculated* 1000/1580 = 63.29% α cut and 36.71% β cut).
No CO₂ product or identified sector override. Confirm β marketability before
allocation. No credit for residue or vents.

## Sources and reuse

Public sources consulted 2026-12-30. Facts only in original wording and
calculations. No redistribution rights assumed for source material.
Repository briefs linked above supply the interface assumptions.

- [A — FAO, Gum naval stores](https://www.fao.org/4/v6460e/v6460e.pdf),
  specifications appendix, paragraph after Table 7 discussing chemical buyers and slash pine. Read for approximate composition.
- [B — Jingze company profile](http://www.jingze-chem.com/en/index-about_detail_4.html),
  annual production paragraph. Producer disclosure, units retained as reported.
- [C — Acros certificate](https://assets.fishersci.com/api/ecertificate/76cdcf5e-f287-41c3-9539-d343aaf94e23),
  catalogue 13127, lot A0473789, p. 1. See the product description, BSE/TSE
  entry for the fractionation route and GC row for the specification and result.

## Tier 1 gaps and next step

**OPEN** — obtain a matched feed and cut assay, vacuum equilibrium data,
reflux and temperature history, measured recoveries, throughput, utilities,
cleaning flows, waste destination and co-product prices. Verify VOC losses
at vacuum exhaust and transfers, including capture efficiency.

[NOAA CAMEO](https://cameochemicals.noaa.gov/report?key=CH1343) reports a
91 °F flash point for α-pinene. The [α-pinene autoxidation study](https://pubmed.ncbi.nlm.nih.gov/19817425/)
supports screening for peroxides during storage and in the concentrated heel.
Peroxide levels, cut-specific flash points, ignition controls and aquatic
hazards of each cut and contaminated drainage remain **OPEN**.

**Next step** — reconcile one documented slash-pine fractionation batch
against the stream table using measured weights and calibrated α and β
assays, reporting unmeasured loss separately from confirmed emissions.
