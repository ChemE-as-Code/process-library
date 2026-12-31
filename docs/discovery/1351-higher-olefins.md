# Higher olefins from isobutene

[Issue #1351](https://github.com/ChemE-as-Code/process-library/issues/1351) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**P3 · unreviewed · maturity not assessed · no process ID reserved.**
Discovery priority pending qualification. Commercial deployment of the selected configuration is **OPEN**.

## Product decision

Select **diisobutene** for the missing alkylation feed in
[4-tert-octylphenol](1276-4-tert-octylphenol.md). This gives a specific downstream
grade to investigate and a laboratory run on a feed available in the library.
Propylene trimers and tetramers would give C9 and C12 respectively by carbon count
and cannot supply this C8 requirement.

**Functional unit** — 1,000 kg bulk diisobutene at the plant gate, modelled as
100 wt% C8 olefins (ASSUMED sharp separation), with over 99.9 wt% of that cut
as 2,4,4-trimethylpentenes (A, Example 4). The individual positional isomer
ratio and buyer limits on residual lights and heavies are **OPEN**.

The reactor makes a mixed branched oligomer stream. After C4 removal it contains
C8 dimers, C12 trimers and C16+ higher oligomers in the proportions below.
Distilling out C8 retains the branched isomers. In contrast, the SHOP-type
`processes/linear-alpha-olefins-1/DESIGN.md` describes nickel-catalysed ethylene
oligomerisation and fractionation to linear terminal olefins including 1-octene.
Matching carbon numbers alone would substitute the wrong carbon skeleton.
Fuel hydrogenation and downstream phenol alkylation are outside this boundary.

## Route evidence

| Isobutene route | Demonstrated scale | Decision |
| --- | --- | --- |
| Sodium-exchanged acidic resin, neat feed | Laboratory jacketed tube (A, Examples 1 and 4) | Select. At 80% exchange the run gives high C8 isomer purity without a paraffin diluent. |
| Unmodified acid resin, butane-diluted feed | Laboratory tube (A, Examples 1 and 2) | Reject. Only 67 wt% of C8 was trimethylpentenes despite 99.7% conversion. |
| Potassium-exchanged resin, butane-diluted feed | Laboratory tube (A, Examples 1 and 5) | Higher reported dimer selectivity (94%) but only 13% conversion per pass and a larger C4 separation load. |

All commercial scales remain **OPEN**. Feed and operating conditions vary across
these experiments, so differences cannot be attributed solely to ion exchange.

## Gate balance

Purchase neat isobutene (100 wt% as in A, Example 4). Mix with recovered C4,
react over purchased conditioned resin, distil off unreacted C4 for recycle,
then separate C8, C12 and C16+ (A, description of diluent recycle and oligomer
distillation). Example 4 reports a jacket at 110 °C and liquid hourly space
velocity of 4 per hour. The experimental setup after Example 1 gives 23 bar.
The integrated recycle and separation performance is **ASSUMED**.

No paraffin enters the ideal balance. For actual feed, assay the butanes and
other inerts and bleed C4 overhead to recovery or treatment to prevent buildup.
Purge rate, olefin losses, vent treatment, spent resin disposal, cooling,
reboiler heat and electricity are **OPEN**. The calculation covers steady-state
hydrocarbons only, with complete recovery and no side losses **ASSUMED**.

Example 4 gives 67% conversion, 82% dimer and 17% trimer selectivity with
less than 1% higher material. **ASSUMED** selectivities on converted mass
are 82.0%, 17.4% and 0.6% respectively, one possible closure within rounding.
The heavy fraction is especially uncertain.

| Calculated stream | Arithmetic | kg per functional unit |
| --- | --- | ---: |
| Fresh isobutene = reacted mass M | 1,000 / 0.820 | 1,219.5 |
| Total reactor feed F | M / 0.67 | 1,820.2 |
| Internal C4 return | F − M | 600.7 |
| C8 product | M × 0.820 | 1,000.0 |
| C12 cut | M × 0.174 | 212.2 |
| C16+ cut | M × 0.006 | 7.3 |

Calculated gate residual = 1,219.5 − 1,000.0 − 212.2 − 7.3 = **0.0 kg**.
For addition of n isobutene molecules, n C4H8 → C(4n)H(8n).
Every cut therefore has the same carbon mass fraction as the feed,
M(C) / [M(C) + 2 M(H)] using atomic molar masses. Multiplying the mass
residual by this common fraction gives **0.0 kg carbon**.

## Library interfaces and allocation

- `processes/isobutene-1/DESIGN.md` (route and boundary) targets at least
  99.9 wt% isobutene. Its `lca/lca.yaml` names IBP as reference product.
  Check the delivered assay before scaling by active content. The diisobutene
  side reaction there does not establish a segregated merchant supply.
- `lci/open/chemicals-organics-b3.yaml` already uses that supplier for ETBE.
  Searches of `lci/mappings.yaml`, `lci/open/` and process manifests found no
  dedicated diisobutene supply or confirmed consuming process under diisobutene
  or diisobutylene. The linked phenol brief is a prospective consumer.
- **ASSUMED** C12 and C16+ are saleable chemical cuts. Confirm outlets and
  prices or include treatment for rejected material. Under the
  [system model](../system-model.md), subdivide dedicated finishing first.
  For shared production without a stronger physical basis, the calculated
  0.6% heavy share falls below the 1% price comparison threshold. Compare
  C8 and C12 prices per kg. Above a highest-to-lowest ratio of 5 use economic
  allocation, otherwise mass (the calculated cut shares above). Prices are
  **OPEN**. No substitution credit in the cut-off case.

## Source register

**A** — [US7002053B2](https://patents.google.com/patent/US7002053B2/en),
read the process description on recycle and fractionation, experimental
setup, Examples 1–5 and claim 14 on phenol use. The examples establish
reactor results only. [US7196238B2](https://patents.google.com/patent/US7196238B2/en)
returned a search excerpt but the full record was inaccessible (**OPEN**,
unused). Repository checks are identified above. Encyclopedia chapters were
not consulted for design data.
