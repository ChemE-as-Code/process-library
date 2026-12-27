# Chromium metal from purchased oxide (#1472)

**Recommend aluminothermic reduction for the first unalloyed chromium brief.**
The oxide purchase gives a clear starting assay to request, and the main
reaction gives an independent mass check before any plant data are fitted.
Chrome-alum electrowinning would require simultaneous closure of iron removal,
chromium oxidation states, liquor recycles and charge. This choice reflects
what we can check now. It establishes neither lower cost or emissions nor
interchangeability with electrolytic metal in a qualified superalloy.

## Scope and interfaces

No unalloyed chromium production entry was found in `coverage.yaml`.
Issue boundaries below follow the related issue descriptions supplied in #1472.
Keep #306 and #174 as trackers, #840 as the generic aluminothermy topic and
#775 as the alternative route's ferrochromium supplier. No process ID reserved.

**Proposed basis** — one tonne of contained Cr in cooled solid ingot at the
plant gate for alloy manufacture. Site, annual throughput, batch size and
customer limits for Fe, C, Al, O, N and inclusions remain open. Obtain a buyer
specification before equating contained metal with saleable tonnage.

- Receive dry high-purity Cr2O3 and solid aluminium powder. Request assays,
  moisture and size distributions. Can the #1113 chromate chain deliver
  metallurgical oxide at the required purity and residual chromate limit?
  Keep oxide manufacture upstream. Check powder preparation separately before
  linking to the ingot supply from `aluminium-1`.
- Include enclosed handling, batch charging and ignition, reduction in a lined
  vessel, molten metal and slag separation, cooling, ingot cleaning and assay.
  Track alumina-rich slag, entrained metal, rejected ingots, spent lining,
  captured fines, treated exhaust and treatment residues. Assign no slag
  credit or internal returns until composition and recovery are measured.
- Include auxiliary electricity, ventilation, cooling and abatement services.
  Exclude alloy melting and specialty refining. Defer vacuum carbon reduction,
  iodide refining and zone melting to separate product or route decisions.

## Ideal material check

For `Cr2O3 + 2 Al -> 2 Cr + Al2O3`, use the [CIAAW abridged standard
atomic weights](https://ciaaw.org/abridged-atomic-weights.htm) (2024,
entries 8, 13 and 24, read). O = 15.999, Al = 26.982 and Cr = 51.996.
Each kmol of reaction produces 2 × 51.996 = 103.992 kg Cr.
Scaling each term by 1000 / 103.992 gives, in kg per tonne of Cr,

- Cr2O3 in = (103.992 + 3 × 15.999) × 1000 / 103.992 = 1461.55
- Al in = 2 × 26.982 × 1000 / 103.992 = 518.92
- Al2O3 out = (53.964 + 3 × 15.999) × 1000 / 103.992 = 980.47

Both sides total 1980.47 kg including the metal on the output side.
This pure-component limit assumes complete reaction and recovery.
Actual slag mass and purchased quantities require impurity and loss balances.

The [National Research Council report](https://www.nationalacademies.org/read/9248/chapter/7)
(1995, DOI 10.17226/9248, ch. 4, pp. 39–44, aluminothermic discussion,
public chapter skim excerpt read only) describes self-sustaining operation.
Test whether heat released by reaction after ignition covers sensible heating,
fusion and vessel losses for the proposed charge. Assess whether the charge
needs preheating or an oxidising booster. A chromate booster would introduce
Cr(VI) into the feed and expand the Cr(VI) assessment to charge preparation.
No heat margin or auxiliary fuel requirement has been established.

## Electrowinning comparator

[US2663686A](https://patents.google.com/patent/US2663686A/en) (1953,
description, worked example and claims 1 and 3 reviewed)
supports a historical separation and recycle scheme. Start with solid
ferrochromium, aqueous sulfuric acid, ammonium sulfate as the ammonia source,
water and electricity. Leach, filter, crystallise ferrous ammonium sulfate,
recover and redissolve chrome alum, then electrowin in divided cells.
After ferrous ammonium sulfate removal, return both the reduced anolyte
and the catholyte overflow to the liquor aging tank for chrome alum
crystallisation. Recycle the chromium-depleted mother liquor from alum
crystallisation to leaching with make-up sulfuric acid.
Track liquor bleeds, filter cake,
cathode hydrogen and anode gas separately. Strip and wash chromium flake.
Specify degassing or deoxidation against a buyer's oxygen limit.

In the [worked example (patent scan, col. 6)](https://patentimages.storage.googleapis.com/0a/de/eb/1e70430d94c4ef/US2663686.pdf#page=4),
the cell ran at 3,000 A and 4.7 V for 39 h. The catholyte held 17 g/L Cr(III)
and 23 g/L Cr(II). The anolyte overflow contained 22 g/L Cr(VI) and about
300 g/L free H₂SO₄. The patent reports 101 lb of metal at 99.3% Cr and
rounds the deposited chromium to 100 lb in its balance.

Using that balance for this single 1950s test gives 100 × 0.453592 ≈ 45.36 kg Cr.

- DC cell energy, excluding rectifier losses and auxiliary loads, was
  (3,000 A × 4.7 V × 39 h) / (1,000 W/kW × 45.36 kg) ≈ **12.1 kWh/kg Cr**.
- Assuming three electrons per Cr atom, current efficiency was
  [(45,360 g / 52.00 g/mol) × 3 × 96,485 C/mol] /
  (3,000 A × 39 h × 3,600 s/h) ≈ **60%**.

Check acid and ammonia interfaces against `sulfuric-acid-1` and `ammonia-1`.
Review crystallisation and solids separation in `ammonium-sulfate-1` for
reuse with new salt equilibria. Seek modern plant operating data matching
voltage, current efficiency and electrolyte analyses to metered kWh/kg flake.
Purge splits, rectifier losses and auxiliary power remain open evidence needs.

## Controlling constraint and review gate

The example’s 22 g/L Cr(VI) in anolyte overflow makes that stream a
priority for containment and reduction. Treat it and potential Cr(VI) in
airborne dust as controlling exposure and release hazards. Include enclosure, local extraction, particulate
capture, mist control at cells, segregated liquor reduction and wastewater
treatment inside the respective boundaries. Require chromium speciation in
air, solids and effluent and verification of capture and treatment before
crediting removal. Review aluminium dust ignition, molten material containment
and hydrogen segregation separately. [OSHA 1910.1026](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1026)
(scope and engineering control provisions, paragraphs a and f, reviewed as
a US screening reference) does not establish site discharge conditions.

**Next deliverable** — a reviewable batch block flow diagram with a stream
register and explicit loss paths. Before a balanced PFD, obtain a matched
charge, ingot and slag assay set with recovery, side reactions, cycle time,
temperature and pressure history, refractory compatibility and metered
utilities per tonne. Validate a high-temperature metal/oxide phase equilibrium
model and enthalpy data against those batches. No kinetic model selected.

Public references above support facts and original calculations only.
No third-party content or licensed design inputs are incorporated.
Discovery review and Project acceptance remain pending. Calculation maturity
is unassessed. No plant design or 3D work is authorised.
