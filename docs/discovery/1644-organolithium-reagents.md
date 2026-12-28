# Organolithium reagents · defined brief for #1644

**Proposed reference route** — react dispersed lithium with 1-chlorobutane in
n-hexane and sell clarified n-butyllithium (n-BuLi) solution. This P3 candidate
([#1644](https://github.com/ChemE-as-Code/process-library/issues/1644), parents
#306 and #174) is unreviewed. No process ID is committed, calculation maturity
is unassessed and plant design approval remains open.

## Proposed basis

| Item | Basis | Reason or status |
|---|---|---|
| Functional unit | 1 t contained active n-BuLi at the plant gate | Compares initiator supply across dilutions without counting carrier as active material |
| Liquid product | 15–20 wt% active in n-hexane, calculated at 16 wt% | ASSUMED study band and point, equivalent to 6.25 t solution at the point |
| Capacity | 1000 t/a active over 8000 h/a, averaging 125 kg/h active | ASSUMED scaling case, batch schedule unknown |
| Geography | EU, purchased metal and solvent | ASSUMED, site and supply distances open |
| Feeds | Solid Li dispersed in dry n-hexane, liquid n-butyl chloride, dry hexane and gaseous argon | ASSUMED pure organics, dispersion carrier included in total solvent |

## Route comparison and overlap

| Route | Decision |
|---|---|
| Direct chloride reaction in hydrocarbon [1, 3] | Reference without added ether catalyst. Separate LiCl and excess metal before adjusting active strength. |
| Ether-promoted direct reaction [1] | Compare if dissolved chloride limits the grade. Filtration alone cannot remove dissolved salt. Check promoter carryover with polymer users. |
| Mixed sodium and lithium [2] | A reported 95% yield on chloride is a comparator. Equimolar metals change salt composition and the electrolysis interface. |
| Downstream conversion [3] | Deprotonation with n-BuLi consumes saleable active material and introduces a butane outlet. Keep LDA (lithium diisopropylamide), LiHMDS (lithium hexamethyldisilazide) and lithium alkoxides separate. |

Cyclohexane grades, sec-butyl-, tert-butyl- and n-hexyllithium need separate
solubility and selectivity checks. Ether-based methyl- and phenyllithium and
halogen exchange remain variants outside this balance [3].

The local coverage register has no lithium metal or organolithium production
entry. Its low-cis lithium route is a potential consumer. The implemented
`polybutadiene-1` uses neodymium. Other demand links are anionic solution
rubbers and block copolymers (#1155, #1258) and fine-chemical and pharmaceutical
routes. Check #1069, #794 and the lithium metal candidate for overlapping
feed and salt recovery scope before opening children. These issue links come
from #1644 and have not been independently reviewed.

## Boundary and operations

Start at receipt of dispersed metal, solvent, chloride and inert gas. Include
dry feed handling, cooled stirred slurry reaction, enclosed solids separation,
polishing filtration, active assay, hexane adjustment, storage and transfer.
End at solution dispatch, inert vent treatment outlet and contained discharge
of LiCl-rich cake, residual metal and spent filter solids. **LiCl conditioning,
metal recovery and return to lithium electrolysis are outside**. Assign no
recycle credit until a receiver specifies acceptable metal, sodium and organic
contents. Exclude upstream feed production and downstream use.

Evaluate reuse of the hexane drying concept from `polybutadiene-1` on clean
solvent only. Meter cooling, agitation and pumping power, dryer regeneration
heat and vent solvent recovery separately. Specific duties and steam or fuel
requirements remain unknown.

## Screening balance

Use rounded formula masses in kg/kmol (ASSUMED atomic weights C 12.011,
H 1.008, Li 6.94, Cl 35.45). The Wurtz-type synthesis and net competing
coupling are represented by

- `2 Li + C4H9Cl -> C4H9Li + LiCl`
- `2 Li + 2 C4H9Cl -> C8H18 + 2 LiCl`

ASSUMED complete chloride conversion in one pass, 95 mol% active yield on
chloride (sensitivity point informed by [2]), all remaining butyl groups
coupled to octane, no recycle or handling loss. Overall and pass yields then
coincide. Charge 10% excess Li over two equivalents per incoming chloride
(ASSUMED). Take 0.8 wt% Na in the metal (ASSUMED within [1]'s preferred
range). Sodium can affect initiation and selectivity. Carry it unchanged
to solids solely for bookkeeping pending a measured salt split.

Active demand is 1000/64.056 = 15.6113 kmol. Divide by 0.95 for 16.4330 kmol
chloride. Half the difference gives 0.4108 kmol octane, retained in solution.

| Component | In, kg | Solution, kg | Solids, kg |
|---|---:|---:|---:|
| Li metal | 250.899 | — | 28.511 |
| Na equivalent | 2.023 | — | 2.023 |
| 1-Chlorobutane | 1521.136 | — | — |
| n-Hexane (C6H14) | 5203.071 | 5203.071 | — |
| n-BuLi | — | 1000.000 | — |
| n-Octane | — | 46.929 | — |
| LiCl | — | — | 696.594 |

**Lithium closure** in kg Li per tonne active is 250.899 in =
108.343 active + 114.045 in LiCl + 28.511 unreacted. Coupling consumes
less Li per chloride, so residual metal exceeds the nominal 22.809 kg
excess. Total mass closes at 6977.129 kg before rounding. Hexane is net
carrier demand. Reactor holdup, cake entrainment and wash demand remain open.

## Pyrophoric hazard and inert-gas demand

Air exposure can ignite the solution and water contact releases flammable
gas [4]. Include dry argon containment through filtration [1], sampling,
storage, transfer and residual metal handling. Exclude CO2 as an inerting
or firefighting medium in this proposal [3]. Require specialist review of
fire response, loss of containment and cooling failure before equipment selection.

Estimate argon from vessel purge volumes per cycle, liquid displacement,
filter operations and blanket leakage once vessel sizes and cycle counts
exist. Gas enters and vents unchanged in the screening case. Demand, purity
limits and vent hydrocarbon loading are unknown. Treat 20–30 °C as an
ASSUMED reaction study band only. Heat release, delayed initiation and
thermal decay during storage require calorimetry and stability data before
setting operating limits or shelf life.

## Source register

1. [US 5,211,888 A, Catalyzed hydrocarbyllithium process](https://patents.google.com/patent/US5211888A/en),
   description on metal quality, chloride and filtration examples. Open patent
   excerpts reviewed. Catalyst results are comparative.
2. [US 3,293,313 A, Method of making organic lithium compounds](https://patents.google.com/patent/US3293313A/en),
   equimolar codispersion and n-butyl chloride yield example. Open patent
   excerpts reviewed. Both patents are cited for facts only, with no open
   content licence assumed.
3. [Ullmann’s, Lithium and Lithium Compounds](https://doi.org/10.1002/14356007.a15_393.pub2),
   pub2, §6.2 pp. 358–362 and §5.1 for metal. Wiley proprietary.
   Production sections reported read in #1644. Only the issue summary was
   reviewed here. Citation and scope pointer only.
4. [Fisher Scientific, n-butyllithium 2.5 M in hexanes, AC21335](https://www.fishersci.com/store/msds?countryCode=US&language=en&partNumber=AC213358000&vendorId=VN00032119),
   SDS §10, public excerpt reviewed for reactivity. Supplier copyright,
   facts only. Obtain the exact grade SDS before review.

## Open questions and next deliverable

- Can a producer confirm capacity, sodium assay, dispersion loading, moisture,
  active versus total base, chloride, suspended solids and octane limits?
- What measured kinetics, heat load, pressure, residence time, filtration
  splits and compatible materials support the reference case?
- Can a hydrocarbon VLE model reproduce hexane/octane vent losses? Check
  against measured data and obtain separate association and salt solubility
  data for the reactive liquid.

After human review of the basis, prepare a block flow diagram with solvent,
argon and cake interfaces. Defer a balanced PFD, inventory and 3D work.
