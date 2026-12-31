# Ring chlorination of toluene for 2- and 4-chlorotoluene

**P3 · Unreviewed discovery brief** · [#1304](https://github.com/ChemE-as-Code/process-library/issues/1304)
· [Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174)
· [Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306).
No process ID is reserved. Calculation maturity is unassessed.

## Product and route choice

Target **2-chlorotoluene (ortho), CAS 95-49-8, minimum 98.0% by GC**
([TCI C0295](https://www.tcichemicals.com/US/en/p/C0295), CAS RN and specification, Purity (GC)).
This catalogue grade gives a test for the main product. Producer, capacity and commercial
deployment of the combined route are **OPEN**.

Select liquid toluene chlorination with gaseous chlorine and ferric chloride
([US5993607A](https://patents.google.com/patent/US5993607A/en), chlorination description and claims 2 and 4).
Remove HCl, recover unreacted toluene for recycle and distil a monochlorotoluene cut away
from higher chlorides. [US2240962, PDF p. 2, opening paragraphs](https://patentimages.storage.googleapis.com/7b/5b/56/38048b9a1ea263/US2240962.pdf#page=2)
reports approximately **60% ortho and 40% para** in that cut, with little meta.
Applying this historical split to the selected catalyst is **ASSUMED**.

[US4795839A](https://patents.google.com/patent/US4795839A/en) reports about
**0.3% meta** (col. 1, lines 22–23) and identifies superfractionation as the
most common method for isolating ortho (col. 1, lines 27–30).
Despite the narrow boiling gap,
[US2240962, PDF p. 3](https://patentimages.storage.googleapis.com/7b/5b/56/38048b9a1ea263/US2240962.pdf#page=3)
reports **99.5% ortho** with 120 plates, about 55 mm Hg top pressure and about
20:1 reflux. For 98% purity, reflux could be as low as **10.6:1**.

Cyclic adsorption offers an alternative. US4795839A specifies calcium-exchanged
X zeolite in claim 3 and reports **80 kg zeolite per kg mixture fed** for 99%
purity (col. 7, lines 1–3). Select **vacuum fractionation** as the reference
because it demonstrates the target purity and avoids the zeolite inventory
and desorbent recovery. Relative energy costs remain **OPEN**.

**Over-chlorination.** US5993607A, Example 1 (col. 3), reports FeCl₃ crude with
80.7 wt% monochlorotoluenes, 18.6 wt% dichlorotoluenes and 0.7 wt% trichlorotoluenes.
The example and claim 4 target dichlorotoluenes and recycle monochlorotoluenes
(col. 4, lines 1–3). Selectivity for a monochlorotoluene campaign remains **OPEN**.

[Kirk-Othmer](https://doi.org/10.1002/0471238961), *Chlorotoluenes, Ring*, is
**unread**. Only the issue's title was available. Edition, chapter DOI and relevant
sections remain **OPEN**. No design data come from the encyclopedia.

## Gate-to-gate boundary

The proposed boundary includes reaction, gas recovery and scrubbing, toluene recycle,
higher-chloride removal and vacuum fractionation. The following dispositions are **ASSUMED**.

- Purchase toluene, chlorine, ferric chloride,
  water, caustic and utilities. Exclude their production and downstream uses.
- Ship ortho as main product and 4-chlorotoluene (para) as co-product.
  Absorb HCl in water for an acid co-product subject to buyer acceptance.
  Off-spec acid goes to waste treatment. Para and acid specifications are **OPEN**.
- Send dichlorotoluenes and heavier bottoms, spent catalyst,
  contaminated purges and scrubber liquor to waste treatment. Count residual
  scrubbed vents as emissions. Give no credit for these streams.

**Overlap.** In the library manifests, `benzyl-chloride-1` photochlorinates the methyl
side chain and `benzyl-alcohol-1` hydrolyses that benzyl chloride. Here chlorine
replaces ring hydrogen and the methyl group remains intact. `chlor-alkali-1` could
supply chlorine. HCl oxidation in `chlorine-from-hcl-1` is outside the gate and
would require checking feed compatibility before diverting acid.
[Brief #906](906-chlorobenzenes.md) chlorinates benzene and shares chlorine and HCl
handling. Vacuum fractionation needs no monochlorobenzene from that route.
[Brief #933](933-cresols-xylenols.md) methylates phenol to xylenol
via cresol and shares no product cut.

## Screening balance

**ASSUMED basis** of 1,000 kg contained ortho in shipped product, with complete
isomer recovery and toluene recycle. GC assay is not a mass fraction.
Use only C₇H₈ + Cl₂ → C₇H₇Cl + HCl. Retain the rounded 60:40
split for the binary balance below. Taking meta as 0.3% of the full cut
and keeping 60:40 among the other isomers would add approximately
(1,000 / 0.60) × 0.003 / 0.997 = **5.0 kg meta** per 1,000 kg ortho.
Treat this as a separate estimate because the split and trace concentration
come from different sources. Omit higher chlorides and vent losses.
Each further
ring substitution would consume another mole of chlorine and release another
mole of HCl per mole substituted.

All figures below are **calculated** from the cited split and **ASSUMED** rounded
atomic masses C 12.011, H 1.008 and Cl 35.450 kg/kmol. Isomers have equal molar mass.

- Total monosubstitution extent n = 1,000 / (0.60 × 126.583) = 13.16659 kmol.
- Net toluene = n × 92.141 = 1,213.183 kg. Chlorine = n × 70.900 = 933.511 kg.
- Para = 1,000 × 0.40 / 0.60 = 666.667 kg. Dry HCl = n × 36.458 = 480.028 kg.
- Total mass in = n × (92.141 + 70.900) = n × (126.583 + 36.458)
  = 2,146.694 kg out before rounding individual streams.
- Elemental chlorine in = n × 70.900 = 933.511 kg. Organic chlorine and HCl
  each carry n × 35.450 kg, together 933.511 kg before rounding.

Closure covers reacting material only. Absorption water, catalyst and
scrubber inventories require separate balances.

## Before starting a process folder

Confirm a producer and throughput, obtain a catalyst-specific conversion and full
isomer and higher-chloride analysis, and measure how meta partitions
between product cuts. Verify plate efficiency, vacuum and reflux requirements,
utilities and isomer recoveries at the target GC assay.
Establish co-product buyers, vent loads and waste
treatment requirements. **Keep P3** until plant evidence and a separation
balance support the proposed product slate.
