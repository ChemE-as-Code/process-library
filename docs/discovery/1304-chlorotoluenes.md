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

Reject direct isomer fractionation for this screen because the narrow boiling gap
(US2240962, same page) makes the required reflux and stage count a concern.
Instead use cyclic vapour adsorption on calcium-exchanged X zeolite, desorb with
toluene then monochlorobenzene, distil the solvents for reuse and recycle the
mixed fraction. [US4795839A](https://patents.google.com/patent/US4795839A/en),
claims 1–2, preferred adsorbents and discussion of Fig. 3, gives a way to recover both
isomers. Energy savings over fractionation remain unproven.

[Kirk-Othmer](https://doi.org/10.1002/0471238961), *Chlorotoluenes, Ring*, is
**unread**. Only the issue's title was available. Edition, chapter DOI and relevant
sections remain **OPEN**. No design data come from the encyclopedia.

## Gate-to-gate boundary

The proposed boundary includes reaction, gas recovery and scrubbing, separation,
solvent recovery and recycle. The following dispositions are **ASSUMED**.

- Purchase toluene, chlorine, ferric chloride, zeolite, monochlorobenzene makeup,
  water, caustic and utilities. Exclude their production and downstream uses.
- Ship ortho as main product and 4-chlorotoluene (para) as co-product.
  Absorb HCl in water for an acid co-product subject to buyer acceptance.
  Off-spec acid goes to waste treatment. Para and acid specifications are **OPEN**.
- Send dichlorotoluenes and heavier bottoms, spent catalyst and adsorbent,
  contaminated purges and scrubber liquor to waste treatment. Count residual
  scrubbed vents as emissions. Give no credit for these streams.

**Overlap.** In the library manifests, `benzyl-chloride-1` photochlorinates the methyl
side chain and `benzyl-alcohol-1` hydrolyses that benzyl chloride. Here chlorine
replaces ring hydrogen and the methyl group remains intact. `chlor-alkali-1` could
supply chlorine. HCl oxidation in `chlorine-from-hcl-1` is outside the gate and
would require checking feed compatibility before diverting acid.
[Brief #906](906-chlorobenzenes.md) chlorinates benzene and could supply the
desorbent. [Brief #933](933-cresols-xylenols.md) methylates phenol to xylenol
via cresol and shares no product cut.

## Screening balance

**ASSUMED basis** of 1,000 kg contained ortho in shipped product, with complete
isomer recovery and toluene recycle. GC assay is not a mass fraction.
Use only C₇H₈ + Cl₂ → C₇H₇Cl + HCl. Meta and over-chlorination yields are
**OPEN** and omitted, as are solvent losses and vent losses. Each further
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

Closure covers reacting material only. Absorption water, catalyst, adsorbent,
scrubber and solvent inventories require separate balances.

## Before starting a process folder

Confirm a producer and throughput, obtain a catalyst-specific conversion and full
isomer and higher-chloride analysis, and measure how meta partitions on recycle.
Check bed life, recovery at the target assay, solvent carryover and utilities
against direct distillation. Establish co-product buyers, vent loads and waste
treatment requirements. **Keep P3** until plant evidence and a separation
balance support the proposed product slate.
