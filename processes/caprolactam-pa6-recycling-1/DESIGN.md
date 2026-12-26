# Basis for issue 1468

## D-001 — Feed and boundary

The generic site receives segregated, undyed PA6 production rejects already
shredded. This avoids assigning an unsupported nylon fraction or disposal
split to carpet backing. Collection, sorting, shredding and primary production
are upstream. Unlike mechanical recycling (#1145), the process recovers
monomer. PET glycolysis (#516) uses different chemistry. Chip extraction and
extract evaporation remain inside polyamide-6-1 (#671). That plant retains
its caprolactam-1 (#464) supply. No recycled-content market share is assumed.

An atmospheric acid kettle would reduce pressure requirements but introduce
acid handling, corrosion and catalyst-bearing bottoms. Pressurised steam
allows catalyst-free operation on segregated material, at the cost of
pressure containment and feeding solids against pressure. The patent below
provides a chip experiment and a pressure window for this choice.

## D-002 — ASSUMED design case

All flowsheet set points, split fractions, physical approximations and scale
are ASSUMED. Use 8000 h/a at 1000 kg/h ambient solid scrap containing 1 wt%
water, zero filler and zero other polymers. Reject off-spec loads upstream.
Ignore end groups. PA6 repeat units and lactam both have formula C6H11NO.
Water participates in chain cleavage and returns on ring closure. Net
conversion is one monomer per converted unit, 95% conversion in one pass,
100% selectivity, no recycle. No acid, catalyst replacement or neutralisation.
Allow two hours melt residence for screening only. No kinetic fit supports it.

R101 includes melt feeding and stripping at 583 K and 950 kPa absolute.
Supply 4 kg steam/kg dry PA6. S5 includes the cooled unconverted polymer.
C101 captures all lactam with half the water after pressure reduction.
Condense the remaining steam separately. E201 evaporates all retained water
and D201 recovers 98% of lactam overhead under vacuum. The cooled 2% purge
represents lost lactam equivalents. Actual oligomer formation, entrainment,
volatile amines and oxidation losses are unknown. All pressures are absolute.
The final heater, condenser, pressure changes and discharge cooling are
grouped with their respective units.

The ideal dry product at 353 K gives 100% in the component model against
the supplier's 99.9% polymer-grade target. A single-component distillate
cannot establish that purity, residual water, colour, volatile bases or
permanganate stability. Test samples before specifying oxidative polishing,
its reagent use and wastewater load. Fit water–lactam NRTL parameters to
measured vacuum VLE before predicting splits. No LLE step is assumed.

## D-003 — Energy and simulation limits

The script computes electric heating at unity efficiency without heat recovery.
Q1 heats water to 453 K, boils it and superheats to 603 K. Q2 covers polymer
heating, fusion, unzipping, feed moisture and stripping latent heat. It ignores
steam desuperheating credit. Q3 charges 2300 kJ/kg on 1985 kg/h evaporated
from 2925.5 kg/h solution. Q4 heats concentrate by 70 K, vaporises 1.2 feed
equivalents including reflux and allows 25 kW for vacuum and drives.
These rounded heat capacities, latent heats and loads are ASSUMED screening
coefficients. No separate fuel. Cooling water circuits, losses, pressure feed
work and condensate heat reuse need a utility balance.

DWSIM 9.0.5.0, Steam Tables (IAPWS-IF97), design case, run with
`cheme process simulate --check` on 2026-12-26. E101 required 3311.14 kW
versus 3295.60 kW in the inventory (0.47% low). The simulation closes only
the heater. R101 lacks a polymer property model. C101 combines two condensers
and E201 imposes complete water removal without validated binary data.
D201 has only one modelled component, so a rigorous column cannot resolve
the impurity cut. These steps retain the script estimates.

## D-004 — Inventory and review

Cut-off at receipt, one kg molten product, no substitution. Both condensates
go to treatment. Heel and still purge treatment are gaps. No combustion occurs
on site. If incinerated, assign fossil carbon oxidation once to waste treatment
and check its carbon balance before linking. No plant performance benchmark
independent of the design basis was identified. Next obtain paired steam,
residue and purified-yield measurements and trace assays before refining the PFD.
Review pressure isolation, melt plugging, relief, hot lactam exposure and
vacuum air ingress. Screen stainless steel against actual contaminants before
selecting metallurgy. No safety sign-off or 3D progression.

## Source register

- [US5869654A](https://patents.google.com/patent/US5869654A/en), description
  of preferred conditions and Example 1, open HTML read in part. The reported
  chip experiment at 330 °C and 650 kPa supports steam contact. The chosen
  continuous case lies within the description's preferred range. No scale-up
  or yield guarantee is inferred.
- [Chelora Chemicals](https://chelorachemicals.id/caprolactam/), polymer-grade
  listing, public search excerpt only, and [quality discussion](https://chelorachemicals.com/caprolactam/),
  excerpt only. Indicative supplier target, no batch certificate reviewed.
- Ullmann's Caprolactam, [pub3](https://doi.org/10.1002/14356007.a05_031.pub3),
  §4.3 p. 17 and §5 p. 26, issue pointer only. No chapter data used.
  POL BREF and plant LCA inventories remain follow-up reading.

Only factual references and original assumptions are used. No permission to
redistribute third-party illustrations, text or data compilations is implied.
