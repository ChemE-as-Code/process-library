---
stage: design-brief/v1
issue: 1232
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: inorganic-chemicals
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Rubidium carbonate from saline mother liquor

[Candidate #1232](https://github.com/ChemE-as-Code/process-library/issues/1232) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

Unreviewed · Library priority P3 · No process ID reserved · Calculation maturity not assessed.
Discovery priority pending qualification.

## Product and route choice

Use **1 kg of dry mixed salt** at the dryer outlet (ASSUMED functional unit).
The target is rubidium carbonate, Rb₂CO₃, CAS 584-09-8 [S]. At the assay reported
in [P], Example 1, the salt contains 84.9 wt% Rb₂CO₃ with potassium carbonate
as the balance. That gives **0.62842 kg contained Rb** (calculated below).
Acceptance of this grade by a buyer is OPEN.

Choose the concentrated brine in [P] because the same laboratory batch gives both
a liquor assay and a dry product assay. The feed contains 6.54 g Rb/L against
82.18 g K/L and 7.71 g Cs/L [P]. Potassium rejection matters even after
the caesium cut. An alternative is lepidolite with up to 3.5 wt% Rb₂O [U].
That upper limit gives neither a representative ore grade nor the Rb partition
into liquor during lithium recovery. Starting there would require a separate
mine and leach balance.

Only laboratory evidence supports this selection. Pilot and commercial operation
are unverified. USGS found no official world production series for 2025 [U].
World tonnage and the share using this route remain OPEN.

## Proposed side recovery boundary

Operations follow [P]. The purchase point, return agreement and waste destinations
are ASSUMED. The origin of the patent liquor and its lithium content are OPEN.

| Stage | Inside the boundary | Streams crossing the boundary |
| --- | --- | --- |
| Purchase | Receive saline mother liquor at the host tank outlet | Host brine concentration and any upstream Li or K production stay outside |
| Capture | Precipitate Rb and Cs with manganese chloride and potassium ferrocyanide, filter, wash and dry | Return K-rich filtrate with residual Rb and any soluble Li to host for possible recovery. Send wash purge to treatment |
| Conversion | Heat precipitate under nitrogen, then leach with anhydrous ethanol | Furnace gas to treatment. Evaporate ethanol extract to isolate a Cs₂CO₃ co-product |
| Rb finishing | Water-leach the remaining solid, filter, crystallise by evaporation and dry to constant mass | Mixed Rb/K carbonate leaves dry. Condensate disposition OPEN |
| Residues | Magnetically separate iron-bearing solids and dissolve manganese oxide in hydrochloric acid for internal chloride recycle | Iron-rich residue and unrecycled solids to waste treatment |

[Caesium formate from pollucite](774-cesium.md) leaves Rb recovery to this issue.
Its brine is not established as this feed. The Cs cut here stops at carbonate.
[Lithium hydroxide from carbonate and lime](1069-lithium-compounds.md) covers
downstream Li conversion. Neither brief supplies this mother liquor. A matching
liquor supplier and a supplier of potassium ferrocyanide trihydrate are missing
from the process library.

Under the [system model](../system-model.md), first test whether separate
operations can be metered. Does the host sell the liquor alongside K or Li
products, or take it back as an internal stream? Is the Cs fraction saleable?
Obtain net outputs and comparable prices before assessing shared host and
Rb/Cs separation burdens. Allocation remains OPEN.

## Screening balance per functional unit

All batch quantities here come from [P], Example 1. All scaled results are
calculated. Use 85.47 g/mol for Rb (ASSUMED rounded) and 230.94 g/mol for
Rb₂CO₃ [S]. Treat the reported assays as dry mass fractions.

- Feed volume = (0.050 + 0.050) L / 0.00053 kg salt = 188.68 L/kg salt.
- Feed Rb F = 0.100 × 6.54 / 0.53 = 1.23396 kg.
- Product Rb P = 0.849 × 2 × 85.47 / 230.94 = 0.62842 kg.
  Apparent overall recovery P/F = 50.93%.
- Dry product residual = 1 − 0.849 − 0.151 = 0 kg.
  Gross Cs salt = 0.63 / 0.53 = 1.189 kg at 98 wt% Cs₂CO₃ [P].

For an illustrative split, ASSUME capture of 70% of feed Rb and negligible
Rb in the Cs product. Finishing recovery is then P/(0.70 F) = 72.75%
(calculated). The patent does not locate the losses.

| Rb account | Calculated kg Rb |
| --- | ---: |
| Incoming F | 1.23396 |
| Dry product P | 0.62842 |
| Returned filtrate R = 0.30 F | 0.37019 |
| Waste W = 0.70 F − P | 0.23535 |
| Residual F − P − R − W | 0.00000 |

**The component balance closes by construction.** The reported ethanol-leach
residue weighs 0.48 g yet the subsequent water extract yields 0.53 g dry salt
[P]. The apparent excess is at least 0.05 g per batch (calculated). Clarify
the weighing basis and carbonate formation before treating the yield as
reproducible. A total wet balance remains OPEN.

Gross charges calculated from [P] are 1.337 / 0.53 = 2.52 kg MnCl₂·4H₂O
and 2.841 / 0.53 = 5.36 kg K₄Fe(CN)₆·3H₂O. Net manganese makeup, hydrochloric
acid, ethanol losses, nitrogen, water, external base and CO₂ requirements
are OPEN. Verify the carbon source and off-gas composition. Energy is OPEN
because leach volumes, evaporation loads and furnace duties are unknown.

## Source register

Accessed 2026-12-30. Only factual observations and original calculations used.

- **[P]** [CN115522068B](https://patents.google.com/patent/CN115522068B/zh),
  Example 1, feed analysis and batch procedure. Public patent disclosure,
  reuse licence unverified. The English application page was inaccessible
  (OPEN). The Chinese grant supplies the example.
- **[S]** [Sigma-Aldrich, Rubidium carbonate](https://www.sigmaaldrich.com/US/en/substance/rubidiumcarbonate23094584098),
  CAS Number and Molecular Weight fields. Proprietary catalogue, identity facts only.
- **[U]** [USGS, Mineral Commodity Summaries 2026, Rubidium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rubidium.pdf),
  second page, World Mine Production and Reserves. US federal government work, public domain.

Title pointers only from the issue, not consulted (licensed works):
Ullmann, *Rubidium and Rubidium Compounds* and Kirk-Othmer,
*Rubidium and Rubidium Compounds*.

## Before starting a process folder

- Identify a host and assay the feed, return and purges for Li, K, Cs and Rb.
- Reconcile the solids discrepancy with replicated stage balances and measured
  Rb carryover into Cs salt. Confirm moisture and impurity limits with buyers.
- Obtain continuous throughput, solvent and manganese recycle data, emissions,
  residue treatment, utility measurements and evidence of deployment.
- Document return terms, co-product markets and host cost or burden splits.
