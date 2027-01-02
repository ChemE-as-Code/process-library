---
stage: design-brief/v1
issue: 1160
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: food processing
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
# White crystalline sugar from beet

[Issue #1160](https://github.com/ChemE-as-Code/process-library/issues/1160) · P3 · Tracker #174 · **Unreviewed discovery brief**

Maturity and review are not assessed. No process ID is reserved.
Deployment of this specific combination of yields and utilities is unverified.

## Product and factory boundary

Select a beet factory because it delivers white crystals directly and leaves
a distinct molasses stream for sale. Reject the cane mill for this reference
case. It produces raw sugar, burns bagasse for energy and would need a separate
refinery to reach the selected grade. Direct white cane sugar and further
recovery of sugar from beet molasses are also outside scope.

The functional unit is **ASSUMED** to be 1,000 kg of bulk crystals at the
dryer outlet, at the EU standard-quality limits of 99.7 °Z polarisation
and 0.06 wt% moisture (EU, Annex III, Part B, II.1). For screening only,
**ASSUMED** sucrose is 99.7 wt% as shipped. Polarisation is an analytical
reading and cannot establish true sucrose content or certify the grade.

Receive and wash beet, slice it and diffuse the slices in hot water. Press
the exhausted pulp for sale as a wet feed co-product and return press water
to the diffuser. Purify juice with lime and carbon dioxide, filter out lime
cake as waste, then concentrate the juice in multiple effects. Crystallise
in vacuum pans, centrifuge and dry the crystals. Reboil mother liquor until
the final purge leaves as molasses co-product (EPA, pp. 15, 20, 29–30, 98).
The balance omits thin-juice SO₂ dosing before evaporation (EPA, p. 20).
Condensate supplies process water. Excess water and wash purge go to treatment.
Farming, lime production, steam and power generation, effluent treatment,
pulp drying, packaging and fermentation are outside the boundary.

The library's `bioethanol-sugarcane-1` mills cane and ferments the juice,
using bagasse as boiler fuel. `bioethanol-1` dry-grinds corn and converts
starch to fermentable sugars. Neither accepts beet molasses. A future link
would need a molasses assay and a separate feed specification.

## Balance per functional unit

Use a clean sliced-beet basis, excluding soil and wash water. The following
**ASSUMED** inputs combine historical EPA examples from different calculations.

- Select 16 wt% sucrose at the upper end of the beet range (p. 15)
  and 98% diffusion recovery (p. 98).
- Take 130 kg of crystals and 50 kg of molasses per tonne sliced (p. 14),
  with 50 wt% sucrose in molasses before any further recovery (p. 30).
  Use 200 kg of wet pressed pulp per tonne (p. 98).
- Select 28 kg CaO per tonne within the lime range on p. 29, treating
  lime as pure CaO. With complete carbonation, the rounded molar mass
  ratio 44/56 for CO₂/CaO gives 22 kg CO₂ uptake and 50 kg carbonate
  per tonne (*calculated*). At **ASSUMED** 50 wt% solids (p. 29), this
  gives a minimum wet cake estimate of 100 kg/t (*calculated*), ignoring
  captured juice impurities.

**Molasses yield is OPEN.** EPA p. 14 pairs 50 kg/t beet with the selected
crystal yield. EPA p. 15 instead reports total molasses of about 11.5% of
sliced beet (115 kg/t). At fixed crystal yield, this would raise the
co-product from 384.62 to 884.62 kg per 1,000 kg sugar (*calculated*).
We use 50 kg/t because only that estimate fits the selected sucrose balance.
At 50 wt% sucrose, 115 kg of molasses would require 57.5 kg sucrose
in addition to 129.6 kg in crystals, exceeding the 156.8 kg available
in juice by 30.3 kg/t beet.

All flows below are *calculated* in kg by multiplying the tonne basis by
1,000/130. Water is reported net of makeup. Steam and return condensate
are on the utility side.

| Factory stream | In | Out |
| --- | ---: | ---: |
| Clean beet | 7,692.31 | |
| CaO | 215.38 | |
| CO₂ retained | 169.23 | |
| White crystals | | 1,000.00 |
| Pressed pulp | | 1,538.46 |
| Molasses | | 384.62 |
| Wet lime cake estimate | | 769.23 |
| Net water, vapour and unresolved material by difference | | 4,384.62 |

The *calculated* residual before rounding is zero by construction.
The balancing stream represents 570 kg/t beet (*calculated*).
Its split between water, extra cake and losses is **OPEN**. It cannot
serve as a wastewater flow estimate.

Of 1,230.77 kg incoming sucrose, 24.62 kg remains with pulp and
1,206.15 kg enters juice. Crystals contain 997 kg sucrose and 0.60 kg
water. Molasses carries 192.31 kg sucrose, leaving 16.85 kg sucrose
equivalent unaccounted for after diffusion (all *calculated* before
rounding). This loss is included in the unresolved material above.
Overall crystal recovery is 81.0% (*calculated*), distinct from diffuser
recovery.

The 81.0% recovery and 16.85 kg loss depend on choosing 16 wt% beet
sucrose to make these yields feasible. EPA p. 98 uses 15 wt% as normal.
At that concentration, 98% diffusion recovery delivers only 147 kg sucrose
per tonne of beet to the juice. Crystals and molasses require 129.6 + 25 =
154.6 kg/t, making the balance infeasible by 7.6 kg/t (*calculated*).

The historical straight-house approximation of 75% (EPA, p. 15)
would give a lower yield. A matched campaign balance is **OPEN**.

## Energy demand

Use multiple-effect evaporation to **ASSUMED** 65 wt% thick-juice solids
(EPA, p. 20), reusing vapour from one effect to heat the next. As a European
factory benchmark, take **ASSUMED** steam consumption of 25% on beet and
electricity consumption of 33 kWh/t beet (Temerk et al., p. 128).
That is 250 kg steam/t beet, or 1,923 kg steam and 254 kWh per functional
unit (*calculated*). The benchmark includes pulp finishing. The electricity
and steam attributable to wet-pulp operation, effect count, vapour bleeds
and steam pressure remain **OPEN**. Do not add a separate evaporator duty
to the factory total.

## Sources and reuse

- [US EPA, Beet Sugar Processing development document (1974)](https://www.epa.gov/system/files/documents/2025-01/sugar-processing_sub-a_beet-sugar_dd_1974.pdf),
  printed pp. 14–15, 20, 29–30 and 98. US federal government work,
  public domain in the US. Only process facts and individual estimates used.
- [European Parliament and Council, Regulation 1308/2013](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A02013R1308-20241108#page=157),
  Annex III, Part B, II.1(b–c), p. 157. EU legal text, reuse with
  acknowledgement. Grade limits used as design choices.
- [Y. M. Temerk et al., Egyptian Sugar Journal 16 (2021)](https://journals.ekb.eg/article_208026_b4d8e0ab7fed7cd5f965081444bc58c0.pdf#page=14),
  p. 128, European energy comparison citing their reference 15.
  [OpenAlex](https://openalex.org/W4240143165) lists CC BY. The PDF
  does not specify a licence. Only the two benchmark values are used.

No licensed inventory or encyclopaedia values enter the calculation.
