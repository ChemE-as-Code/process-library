# Isobutylbenzene from toluene and propylene

[isobutylbenzene-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/isobutylbenzene-1)
already covers this route at Tier 2. The concept has a DWSIM-solved process flow diagram,
a closed mass balance and a preliminary gate-to-gate life cycle inventory (LCI). It is
unreviewed and calculation maturity is unrecorded. **The remaining acceptance item for
[#1736](https://github.com/ChemE-as-Code/process-library/issues/1736) is to connect
ibuprofen-1 to that inventory.**

## What the concept establishes

The 5 kt/a design feeds two moles of toluene per mole of propylene to a slurry reactor
at 150 °C and 50 bar absolute over sodium on potassium carbonate. Three columns remove
light ends, recover toluene for recycle and separate the butylbenzene isomers. At the
design point, stream S20 delivers 637.717 kg/h of liquid containing 99.76 wt% isobutylbenzene
(IBB), 0.20 wt% n-butylbenzene and 0.04 wt% toluene. This is a simulated assay.

The balance closes at 762.8 kg/h in and out under assumed reaction splits. The model
converts 99% of incoming propylene per pass and assigns 73% of converted propylene to
IBB, 8% to n-butylbenzene and 19% to dimers. The underlying patents leave the selectivity
basis unclear. Catalyst separation sits outside the simulation. Decision D-016 supersedes
the catalyst gap still mentioned in the coverage note. It counts 0.133 kg of catalyst
per kg of product through a screening proxy with assumed energy and no Dy₂O₃ promoter.

## What WO2020240460A1 adds

The WO publication belongs to the same patent family as US12312290B2, already cited
as SRC-4 for catalyst reuse. Experiment 4 adds a comparison of supports. The discussion
of Table 5 reports about 43% toluene conversion on bulk potassium carbonate and 77%
on milled nanoscale carbonate, with 78% IBB selectivity for the latter. The Figure 1
discussion gives a broader 67–77% conversion range and 77% selectivity for modified
supports. The passages do not establish a single reproducible design point.

Compare those batch results with the model's **40% per-pass toluene conversion**.
At the model's 2:1 feed ratio, even sending all propylene to the 1:1 alkylation
would convert only 50% of the toluene. Applying 77% directly would violate that
balance. A support comparison needs matched feed ratios, a common selectivity basis,
catalyst lifetime, milling energy and isolated recovery. The screening data alone
give no reason to change the reactor split or the separation model.

## Open item — link the ibuprofen feed

The shared open mapping for `isobutylbenzene` still supplies `ibuprofen-1` exchange
`feed:IBBF` (0.967 kg/kg ibuprofen) from the Tier-0 activity
`isobutylbenzene-toluene-propylene-alkylation`. That estimate assumes perfect selectivity
and omits the catalyst. Follow producer review item I-01 in a separate decision and PR.

1. Confirm whether the consumer counts pure IBB or the delivered liquid and whether
   the S20 impurities meet its feed specification. For pure IBB demand, the equivalent
   liquid feed would be 0.967 / 0.9976 ≈ 0.9693 kg/kg ibuprofen.
2. Point the shared open entry in `lci/mappings.yaml` to
   `processes/isobutylbenzene-1/lca/dataset.yaml`, product `product:IBBP`.
   Use a consumer override if the assay correction is specific to `feed:IBBF`.
3. Rebuild the open LCI, verify that the exchange resolves to the producer once,
   and record the before/after ibuprofen footprint. Higher fresh feed requirements
   and catalyst burdens compete with lower electricity use.

## Source register

| Source | Locator and scope |
|---|---|
| [Coverage](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) and [reference catalogue](https://github.com/ChemE-as-Code/process-library/blob/main/REFERENCE.md) | Entries for `isobutylbenzene-1` establish tier, stage, review status and available files. |
| [Producer design record](https://github.com/ChemE-as-Code/process-library/blob/main/processes/isobutylbenzene-1/DESIGN.md) | SRC-1, SRC-2 and SRC-4 summarize US4952546A, US3291847A and US12312290B2. D-001–006, D-011, D-016 and I-01–02 document the assumptions and proposed link. US patent evidence here comes from that record. |
| [WO2020240460A1](https://patents.google.com/patent/WO2020240460A1/en) | English text checked directly. Priority entry US17/614,404 identifies the US grant. Experiment 4, prose surrounding Table 5 and Figure 1, supplies the batch comparisons. |
| [Producer dataset](https://github.com/ChemE-as-Code/process-library/blob/main/processes/isobutylbenzene-1/lca/dataset.yaml) | Hourly output and product key under `product:IBBP`. |
| [Consumer record](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ibuprofen-1/process.yaml) and [shared mappings](https://github.com/ChemE-as-Code/process-library/blob/main/lci/mappings.yaml) | Feed quantity under `feed:IBBF` and current activity under `isobutylbenzene.open`. |
