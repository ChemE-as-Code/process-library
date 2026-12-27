# Nitrous oxide design brief

## D-001 — Merchant route

Select thermal decomposition of high-purity molten ammonium nitrate as the
reference case (ASSUMED). P1 documents commercial use, feed restrictions
and cleanup together. This gives a basis for defining the gas plant while
leaving nitrate manufacture upstream. Safety remains a decision gate.

- Retain aqueous decomposition for the safety comparison. Water removal
  changes the heat duty. P1's acid liquor uses chloride catalysis, so its
  performance cannot be assigned to an uncatalysed solution.
- In situ formation from ammonia and nitric acid in a salt-catalysed
  liquor (P2) adds neutralisation heat and catalyst management.
- Catalytic gas-phase ammonia oxidation with oxygen (P3) requires separation
  from other reaction gases. The ammonia plus nitric oxide alternative
  (#1553, scope only) also needs a qualified NO supply. Catalyst life and
  selectivity remain open for both.
- Recovery from adipic acid off-gas (#600) would compete with destruction
  in `adipic-acid-1` and require its own allocation and abatement baseline.
  Exclude it and the captive gas supply described in #1553 for #167, which
  would end before merchant liquefaction.

The local process manifests and [coverage file](../../coverage.yaml) show
no existing process entry for merchant N₂O. The library does have an
[open Tier-0 screening estimate](../../lci/open/inorganics-gases-fertilisers.yaml),
`nitrous-oxide-from-ammonium-nitrate-decomposition`, for medical and food
N₂O from the same route. The [coverage list](../../lci/open/coverage/candidates.yaml)
marks `nitrous-oxide-medical` as covered by this dataset.
Nitric acid (#119) and adipic acid treat N₂O as an
emissions problem. The overlap check covers the related issues identified
in [#1553](https://github.com/ChemE-as-Code/process-library/issues/1553).

## D-002 — Product and scale

ASSUMED EU plant gate, per **1 t of saleable bulk liquid** after compression
and cooling. Annual capacity, operating hours and delivery pressure and
temperature are open pending a plant reference. Use food propellant E 942
because it gives measurable cleanup targets. The dated EU specification
(S1) requires at least 99% N₂O, with limits of 0.05% water, 30 µL/L CO
and 10 µL/L for NO and NO₂ together. Confirm the applicable edition,
sampling and assay basis before release. Medical and technical grades
require separate specifications. No compliance claim is made.

## D-003 — Gate and services

ASSUMED scope based on P1 and the issue's merchant endpoint. Receive
high-purity solid ammonium nitrate with chloride and additive controls.
Qualify the supplier and set impurity limits before use. The fertiliser
prills in [ammonium-nitrate-1](../ammonium-nitrate-1/process.yaml) (#609)
do not establish this grade. `ammonia-1` and `nitric-acid-1` would supply
the upstream producer or the in situ variant. Count neither as direct feeds.

Include melting and decomposition, bulk water condensation, wet removal
of entrained nitrate, ammonia and NOx, drying, compression and refrigerated
liquefaction. Import scrubber water and reagents (chemistry open), heat,
electricity and cooling. Check `utility-cooling-tower` for heat rejection
and `utility-chiller` for temperature compatibility before assigning duties.
Export liquid product, condensate, spent wash liquor and noncondensable
vent gas. Characterise nitrogen and residual oxidants before considering
`utility-wwtp`. Waste treatment, filling, distribution and use are outside.

## D-004 — Reaction and losses

NH₄NO₃ → N₂O + 2 H₂O

On dry salt, the theoretical mass ratio is 44.013 / 80.043 = **0.5499 kg
N₂O per kg NH₄NO₃** from the [registry molar masses](../../chemicals/chemicals.yaml)
(IUPAC 2021). Actual consumption depends on conversion, side reactions
and recovery. No yield, NOx rate or recycle credit is assigned.

Melt decomposition can run away and explode (P1, P2). Require independent
review of contamination, heat removal failure and relief before setting
conditions. Scrubbing must control NOx and drying must limit moisture
before liquefaction. Neither establishes N₂O capture. A later LCA must
quantify vented and fugitive N₂O separately and follow dissolved losses
through wastewater treatment because N₂O is a potent greenhouse gas (G1).

The Tier-0 screening comparator in D-001 labels all four values ASSUMED:

- 100 % yield (1.8186 kg AN per kg N₂O)
- 0.3 kWh electricity and 0.3 kWh steam heat per kg N₂O
- 0.5 % N₂O loss to air

The reviewed sources do not validate these assumptions. They are excluded
from the design basis. **Open item** — The comparator uses fertiliser
prills from `ammonium-nitrate-1`, which conflicts with D-003's high-purity
feed requirement. Identify a suitable high-purity AN supply for the inventory.

## D-005 — Next deliverable

ASSUMED next step after review is a block flow diagram identifying
sampling points, purges and utility interfaces. No plant benchmark is
established. Seek measured raw gas composition and recovery, reactor
temperature, pressure and residence time, corrosion data, scrubber splits,
dryer regeneration demand, liquid–vapour equilibrium data and specific
heat, refrigeration and power duties before attempting a balance.

## Evidence reviewed

Only facts and original summaries are used. Patent disclosures do not
validate a plant design.

| Key | Title and locator | Year | Access and reuse |
| --- | --- | --- | --- |
| P1 | [Process for the continuous manufacture of nitrous oxide, US4102986A](https://patents.google.com/patent/US4102986A/en), abstract and opening description | 1978 | Public patent, sections read, facts only |
| P2 | [Process for the manufacture of nitrous oxide, US3656899A](https://patents.google.com/patent/US3656899A/en), description of melt hazards and in situ formation | 1972 | Public patent, description reviewed in excerpts, facts only |
| P3 | [Production of nitrous oxide, US1946114A](https://patents.google.com/patent/US1946114A/en), ammonia oxidation and separation | 1934 | Public patent, description excerpts read, facts only |
| S1 | [Commission Regulation (EU) No 231/2012](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A02012R0231-20180527#page=241), Annex E 942, p. 241 | 2012, consolidation of 27 May 2018 | Public EU law, entry read, limits only |
| G1 | [US EPA, Nitrous Oxide Emissions](https://www.epa.gov/ghgemissions/nitrous-oxide-emissions), warming impact and industrial sources | 2022 inventory year | Public US government information, relevant passages reviewed, facts only |

Discovery pointer only, via #1553. Ullmann's *Nitric Acid, 2. Uses, Nitrous
Acid, and Nitrogen Oxides*, [original edition](https://doi.org/10.1002/14356007.w17_w01),
§3.3.2, pp. 29–30. Licensed chapter not consulted here or used for design data.
