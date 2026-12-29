# Chloropropanes — recovery of 1,2-dichloropropane

## Overlap check

No product entry in `coverage.yaml` matches 1,2-dichloropropane
(propylene dichloride, PDC, CAS 78-87-5) [1]. The closest entry,
`allyl-chloride-1`, already forms PDC but exports it in crude dichloropropenes
(about 19 wt% PDC, DESIGN.md, C-202 bottoms). Recovering a separate grade
would extend that boundary. The commercial feed below requires another split
before it could be connected to that model.

`epichlorohydrin-1` consumes allyl chloride to make an epoxide.
`chloromethane-1` and `ethyl-chloride-1` make C1 and C2 chlorides.
The registry's `1-2-3-trichloropropane` has an extra chlorine and
`1-3-dichloropropene` is unsaturated. Neither denotes PDC.

## Product and route screen

**Functional unit** — 1 t of liquid PDC at the finishing plant gate,
unpackaged. A 99% catalogue grade exists [1]. **ASSUMED** for screening,
99.0 wt% PDC. The listing establishes neither tonne sales nor acceptance
of the impurities modelled below.

| Route | Demonstrated scale and relevance |
|---|---|
| Propane photochlorination | Experimental tubular flow reactor [2]. Substitution can give mixed chlorides. No isolated PDC rate established. |
| Propan-2-ol hydrochlorination | Still preparation described [3], charge size and commercial operation unverified. Substitution gives 2-chloropropane and water, so this stops one chlorine short. |
| Direct propene chlorination | Iron oxide catalysed addition to give high purity PDC is reported [4]. No route-specific throughput verified. Aggregate manufacturer reports cannot establish this route's scale. |
| Thermal propene chlorination for allyl chloride | Commercial crude PDC documented [5]. The competing addition C₃H₆ + Cl₂ → C₃H₆Cl₂ accounts for 1.38 mol% of converted propene in a separate example feeding 6,300 kg/h propene [6]. The downstream dark chlorination trial used only 400 mL/h crude [5]. |

**P3 reference for discovery** — recover the commercial side cut because
both its assay and a treatment run are available. Deployment of the complete
route to catalogue grade remains unverified. The patent subsequently cracks
PDC [5]. Our proposed outlet instead takes the purified distillate for sale.

## Boundary and chlorine balance

Start after removal of the 1,3-dichloropropene fraction. Receive crude PDC
and chlorine, chlorinate residual olefins in the dark, then distil PDC from
the higher chlorides [5]. Send chlorinated bottoms to
`chlorinated-residue-incineration-1` subject to feed acceptance.
Treatment and packaging lie outside the gate.

Upstream substitution C₃H₆ + Cl₂ → C₃H₅Cl + HCl leaves HCl with
`allyl-chloride-1` for absorption as 32 wt% acid (coverage entry
`allyl-chloride`). No transfer to `hydrogen-chloride-1` or
`chlorine-from-hcl-1`, and no acid credit here. The finishing reaction
below generates no HCl. Actual substitution and vent scrubbing remain open.

Use the measured 76.32 wt% PDC feed [5]. **ASSUMED** binary approximation
for chlorine demand, representing all remaining mass by dichloropropenes.
Assume complete conversion with 100% selectivity to addition,
C₃H₄Cl₂ + Cl₂ → C₃H₄Cl₄, no PDC reaction or chlorine slip and
95% PDC recovery by distillation (**ASSUMED** throughout). The trial
actually recovered 10 g free chlorine from 144 g charged and left olefins
[5]. This idealisation tests closure only.

Using rounded calculation masses C 12.01, H 1.008 and Cl 35.45
(**ASSUMED**, kg/kmol of atoms), crude demand is 990/(0.95 × 0.7632).
Chlorine demand is the surrogate mass times 70.90/110.962.

| Stream per functional unit | Mass (kg) | Elemental Cl (kg) |
|---|---:|---:|
| In, crude | 1,365.442 | 860.578 |
| In, chlorine | 206.598 | 206.598 |
| Out, product including 10 kg higher chlorides | 1,000.000 | 629.077 |
| Out, bottoms including 52.105 kg PDC | 572.040 | 438.099 |

**Residual (in minus out)** — mass 0.000 kg and chlorine 0.000 kg
at displayed precision. Both vanish before rounding. This balance excludes
the upstream plant and assigns no burdens between its products.

## Open questions by tier

- **Tier 1** — Verify bulk demand, assay method and impurity limits. Obtain
  annual side-cut yield, allocation basis and measured waste disposition.
- **Tier 2** — Reconcile the upstream mixed cut with the commercial feed.
  Measure competing substitution, vent losses and heat release. Validate
  the distillation split against isomer vapour–liquid data and product assays.
- **Tier 3** — Obtain operating campaigns, corrosion and relief design data,
  scrubber performance and incinerator chlorine loading limits.

## Source register

1. [Sigma-Aldrich 82270](https://www.sigmaaldrich.com/US/en/product/sial/82270), product heading, CAS and description.
2. [Photochlorination in a tubular reactor](https://doi.org/10.1002/aic.690120616), abstract, propane experiments.
3. [US1436377A](https://patents.google.com/patent/US1436377A/en), description, still operation and optional continuous replenishment.
4. [ATSDR, 1,2-dichloropropane](https://www.atsdr.cdc.gov/ToxProfiles/tp134.pdf#page=119), §5.2.1, production discussion before Table 5-1.
5. [US4319062A](https://patents.google.com/patent/US4319062A/en), Example 1, balance and Table III run 18469-24-A, and Example 2, furnace feed 18599-7-A.
6. [US6011186A](https://patents.google.com/patent/US6011186A/en), Example 1, propene feed and product selectivities.
