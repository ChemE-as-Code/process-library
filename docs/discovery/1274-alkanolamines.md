# Alkanolamines from olefin oxides and ammonia

**P3 · Unreviewed** · [Candidate #1274](https://github.com/ChemE-as-Code/process-library/issues/1274)
· [Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174)
· [Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306).
No process ID reserved. Calculation maturity not assessed.

Select **monoisopropanolamine (MIPA)** as reference product, with separate
diisopropanolamine (DIPA) and triisopropanolamine (TIPA) cuts for sale.
BASF reported starting a 15,000 t/year plant at Ludwigshafen in 2005
using propylene oxide (PO) and ammonia for this family [A]. That establishes
industrial deployment of the chemistry. The specific reactor design below
comes independently from [B]. Current throughput and plant split are OPEN.

`ethanolamines-1` already makes MEA, DEA and TEA from ethylene oxide.
Exclude that train, methyl-substituted amine production (`mdea-1`) and
[MEA dehydration to ethyleneimine](862-ethyleneimine.md).
Neither N-alkyl feedstocks nor cyanohydrin hydrogenation enter this case.

## Reaction and separation

Successive nitrogen attack opens the oxide ring [B]. Each addition retains
the entire PO molecule, so the stoichiometry produces no water.

- PO + NH₃ → MIPA
- PO + MIPA → DIPA
- PO + DIPA → TIPA

Take 1-amino-2-propanol as the main MIPA isomer (ASSUMED from the
product identity in [B]). Attack at the other carbon gives 2-amino-1-propanol.
Keep both in the same cut and lump the corresponding arm orientations in
DIPA and TIPA. Measured regioisomer fractions and customer limits are OPEN.

Use the continuous tubular example in [B]. Feed all ammonia upstream and
divide PO equally between four stages. Reaction runs at 140–170 °C with
15–16 MPa at the final outlet. Claim 1 gives 6–10 mol NH₃/mol PO.
Reading the example's 19.2 kg/h as **per stage** gives
(232 × 0.97 / 17) / (4 × 19.2 / 58) ≈ 10 mol/mol including recycle
[B, C]. Reading it as the total would exceed the claimed range.

Flash off ammonia, strip the balance, compress the low-pressure vapour
and condense for recycle. Dehydrate under vacuum and return the wet
MIPA overhead to the ammonia feed. Fractionate under progressively
deeper vacuum to recover MIPA, then DIPA, then TIPA and withdraw heavy
bottoms [B]. Sell MIPA directly after separation, bypassing the patent's
optional further propoxylation.

## Gate and screening balance

Functional unit [C] is **1 t total dry isopropanolamines** in separate
bulk cuts at the plant gate. Grade assays are OPEN. Exclude dilution,
packaging, transport, upstream manufacture and downstream use.

| Boundary | Treatment |
|---|---|
| Purchased chemicals | PO from either `propylene-oxide-1` or `propylene-oxide-sm-1` and NH₃ from `ammonia-1`. Buy water for startup and makeup. |
| Inside | Reaction, heat removal, ammonia and water recovery, vacuum train and internal returns. |
| Utility imports | Steam, cooling, refrigeration and electricity for compression, pumping and vacuum. |
| Sale | MIPA reference cut plus DIPA and TIPA co-products. |
| Treatment outlets | Heavy residue, possible aqueous purge and captured vent contaminants. Disposal routes OPEN. |

[B] reports stripper bottoms containing 60–62% MIPA, 30–32% DIPA,
about 3% TIPA and 3% water by mass, with amino heavies making up the rest.
Use midpoint parts 61, 31 and 3, leaving 2 heavy parts by difference.
ASSUMED [C] quantitative cut recovery, complete water and ammonia recycle,
no other losses and no net water makeup at steady state. The wet sample
is a proxy for net selectivity since recycled MIPA is unquantified.

For each dry outlet with parts p and PO count k, mass m = 1000 p / 95 kg
and amount n = m / (17 + 58 k) kmol [C]. Represent heavies by one
additional PO on TIPA via an OH group solely for elemental accounting
(ASSUMED, actual composition OPEN).

| Outlet | k | kg | kmol |
|---|---:|---:|---:|
| MIPA | 1 | 642.105 | 8.56140 |
| DIPA | 2 | 326.316 | 2.45350 |
| TIPA | 3 | 31.579 | 0.16533 |
| Heavy loss | 4 | 21.053 | 0.08455 |

Calculated with unrounded amounts [C], fresh NH₃ = 17 Σn = **191.501 kg**
and fresh PO = 58 Σ(kn) = **829.551 kg**. Mass residual using displayed
masses = 829.551 + 191.501 − 1000 − 21.053 = −0.001 kg
(zero before rounding). Nitrogen in = 14 × 191.501 / 17 ≈ 157.707 kg N.
Nitrogen out including loss = 14 Σn ≈ 157.707 kg N.
Residual = 0.000 kg N to displayed precision. Closure follows from the
assumed formulas and cannot validate the loss estimate.

## Allocation and engineering gaps

Meter cut-specific finishing separately where possible. For shared burdens
follow the [system model](../system-model.md) §2. All cuts exceed the 1%
mass threshold. Pending comparable bulk prices, screen by mass using the
saleable fractions above. Switch to economic shares (price times quantity,
normalised) if highest/lowest price per kg exceeds 5, otherwise retain mass.
The decision remains unresolved without prices. Assign no share to waste.

Reuse the flash, stripping, recompression and vacuum separation structure
of `ethanolamines-1` (DESIGN.md, ammonia recovery and refining).
Replace reaction and property data. [B] describes raising steam from
reaction heat. Net energy per tonne, steam export and emissions factors
are OPEN. Check PO and ammonia fugitives, vacuum exhaust and nitrogen in
purges before estimating releases.

PO is flammable and may polymerise upon overheating or amine contamination.
Ammonia inhalation can cause pulmonary oedema [D]. **OPEN** — evaluate
runaway following cooling failure or PO accumulation.
Quantify reaction heat, relief loads and safe DIPA/TIPA reboiler limits
before equipment sizing.

**Next deliverable** — a reconciled stream balance across the recycle
loops. Obtain net cut yields versus ammonia ratio, isomer assays, residue
analysis and ammonia–water–amine vapour–liquid equilibrium data to test
the split and estimate separation duties.

## Source register

- **[A]** [BASF announcement via WebWire](https://www.webwire.com/ViewPressRel.asp?aId=5495),
  opening and process paragraphs, also reported by
  [ChemXplore](https://chemxplore.com/news/basf-s-new-isopropanolamine-plant-started-up)
  under New Isopropanolamine Plant and Improved Production Process.
  Public historical capacity, route and product forms only.
- **[B]** [CN1410416A](https://patents.google.com/patent/CN1410416A/en),
  description opening and reaction equations, claim 1, Fig. 2 discussion
  and worked operation beginning with 232 kg/h ammonia solution through
  the fractionation paragraph. Public patent facts from the English
  translation, with feed interpretation shown above. No commercial yield guarantee.
- **[C]** Original screening calculations from [B]. ASSUMED nominal atomic
  masses C 12, H 1, O 16 and N 14 give C₃H₆O 58 and NH₃ 17 kg/kmol.
  The tonne basis, recovery assumptions and residue surrogate are choices here.
- **[D]** NIOSH Pocket Guide entries for [PO](https://www.cdc.gov/niosh/npg/npgd0538.html)
  (flammability and reactivity) and [ammonia](https://www.cdc.gov/niosh/npg/npgd0028.html)
  (symptoms). Qualitative hazard identification only.
- Bibliographic pointers only — Kirk-Othmer, *Alkanolamines from Olefin
  Oxides and Ammonia* (chapter DOI and edition OPEN), and Ullmann,
  [Ethanolamines and Propanolamines](https://doi.org/10.1002/14356007.a10_001.pub2)
  §4.2 as identified in the issue. No encyclopedia values used.
