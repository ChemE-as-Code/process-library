# Brass mill discovery brief · [#1474](https://github.com/ChemE-as-Code/process-library/issues/1474)

**Recommend free-machining C36000 round rod.** Use one tonne of accepted, dry,
cold-drawn straight rod at ambient conditions at a US mill gate (ASSUMED
study basis). This gives a testable link between scrap sorting, lead control
and saleable yield. Producer evidence covers the rod route and recycling,
and an independent audit distinguishes rods received from rods accepted.
Annual capacity, operating hours, diameter, length, temper, mechanical tests,
surface and dimensional tolerances await a customer specification.

Discovery only, awaiting review under #306 and #174. No process ID, assessed
calculation maturity, inventory or plant approval.

## Coverage and alternatives

The checkout's [coverage register](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no brass mill.
[Copper SX–EW](https://github.com/ChemE-as-Code/process-library/blob/main/processes/copper-sx-ew-1/process.yaml) ends at cathode.
[Copper(I) chloride](https://github.com/ChemE-as-Code/process-library/blob/main/processes/copper-i-chloride-1/process.yaml) consumes
copper in a different chemical route. Following the issue's description of
[#777](https://github.com/ChemE-as-Code/process-library/issues/777), take primary
copper and zinc (#1169) at purchase. Exclude mining, refining, external scrap
processing, foundry production of shaped parts (#1010), machining and use.
Casting wrought stock stays inside. Issue comparison relies on #1474's supplied
notes. Recheck live scopes including #1316, #1114 and #796 before splitting work.

- **Rod** uses cast logs, billet cutting and hot extrusion. Lead-bearing
  returns can supply part of the specified Pb. Segregate them from strip scrap.
- **Cartridge brass C26000 strip** would require slab casting, hot rolling,
  surface milling, cold reduction with anneal and oxide removal between passes,
  final temper rolling, slitting and coiling. The tighter Pb limit changes the
  feasible scrap pool. Specify gauge and grain size before comparing yields.
- Wire would continue from redraw stock through repeated drawing, lubrication,
  intermediate softening as needed and spooling. Tube would require hollow
  stock or piercing, mandrel working, drawing and leak testing. Neither shares
  the straight-rod finishing yield by default.

## Proposed flowsheet boundary

The following equipment choices are ASSUMED for scoping. The open references
below support individual operations, without establishing a single plant recipe.

1. Weigh dry purchased Cu cathode, Zn ingot and sorted brass solids by lot.
   Require assays including Cu, Zn, Pb, Fe and residuals, plus moisture and oil
   checks. Keep clean internal returns separate. Solve the blend against product
   limits after losses. Reject incompatible lots or qualify a Pb-bearing master
   alloy for a deficit. Do not assume melting removes excess Pb or Fe.
2. Compare electric induction melting with fuel-fired melting on metered energy,
   holding time and Zn retention. Carry induction forward for a separate melt
   power measurement. Sample, adjust, skim dross, cast logs horizontally
   on a continuous line and saw billets. Mueller reports this caster for
   C36000. Its vertical semi-continuous alternative suits short specialty runs.
   Route captured furnace gas through particulate filtration to a stack.
   Account separately for Zn-rich dust, fugitives and stack discharge.
3. Use gas billet heating and indirect hot extrusion, then crop, cool and
   coil redraw stock. Scope the small-diameter branch of Mueller’s route
   (below 1.5 inches final diameter). Larger sizes may bypass coiling.
   Allow an intermediate anneal where required by reduction and final temper. Trial a
   degrease, sulfuric acid pickle, rinse and dry sequence for oxide removal
   before lubricated cold drawing. Confirm need, acid choice and metal attack.
   Collect acid mist in a wet scrubber. Export spent pickle liquor, rinse
   purge and scrubber bleed separately at the treatment interface.
4. Straighten, cut, clean, inspect and weigh accepted rod. Return segregated
   saw chips, butts, crops and compatible rejects to charge preparation after
   cleaning and drying. Weigh sold scrap separately. Record waste lubricant,
   scale and off-grade exports. Exclude downstream waste recovery and packing.

Reuse weighing, blending, heating, cooling loops, filtration, scrubbing and
aqueous treatment interfaces across variants. Meter electricity for furnace,
press drives, drawing, fans and pumps, fuel for reheat and anneal, cooling
make-up and blowdown, rinse water, acid and lubricants per accepted tonne.
Check steam demand for bath heating. Review wet charge contact with melt,
Pb exposure, Zn oxide fume, acid mist and press hazards. Qualify refractory,
bath lining and duct materials against actual service.

## Evidence and bounds

Public web sections checked for this brief. Live pages are undated unless
specified. Use attributed facts only. No rights to republish source material
are assumed.

- Copper Development Association, Chemical Composition sections for
  [C36000](https://alloys.copper.org/alloy/C36000) and
  [C26000](https://alloys.copper.org/alloy/C26000), read. By mass, rod allows
  60–63% Cu, 2.5–3.0% Pb and at most 0.35% Fe. Strip allows 68.5–71.5% Cu,
  at most 0.07% Pb and 0.05% Fe. Zn is the remainder in each. Check the
  applicable purchase standard and residual limits before releasing a heat.
  On the study basis these limits imply 600–630 kg Cu and 25–30 kg Pb in
  accepted rod. One tonne of strip could contain at most 0.7 kg Pb.
  Even with all other feeds Pb-free, 28 kg of minimum-Pb C36000 scrap
  would exhaust that strip allowance if all its Pb reached the product.
  This screening calculation illustrates why returns need grade tracking.
- Mueller Brass, [Casting](https://muellerbrass.com/capabilities/casting/),
  [Extrusion](https://muellerbrass.com/capabilities/extrusion/) and
  [Heat Treat, Recycling](https://muellerbrass.com/capabilities/heat-treat/),
  relevant passages read. The producer reports average rod recycled content
  of 95% (82 percentage points pre-consumer and 13 post-consumer). This
  product claim gives neither a C36000 furnace recipe nor the treatment of
  home scrap in the calculation. Purchased scrap share remains unknown.
- Comptroller and Auditor General of India, [Defence Services report 44
  of 2015, chapter VII, PDF p. 97](https://cag.gov.in/webroot/uploads/download_audit_report/2015/Union_Compliance_Defence_Army_Ordnance_Report_44_2015_chap_7.pdf#page=97),
  MSF billet conversion passage and footnote 161 read via indexed text.
  Accepted rod divided by issued billet
  mass gives 1,556.557 / 2,081.116 ≈ 74.8% over the reported orders.
  The 74.8% low-side benchmark corresponds to 1.337 t issued per accepted tonne, including about
  18 kg/t rejected after receipt (28.10 t divided by accepted tonnage).
  The audit criticised the roughly 75% yield as low, although the orders
  set a minimum of 70%. For comparison, one converter had previously
  achieved 86.4% (reported as 86.43%, with 13,720 kg of rod from
  15,875 kg of billet).
  The shortfall includes rejects. Its recoverable fraction is unknown.
- Bureau of Energy Efficiency, [Jamnagar 500 kg/batch furnace project
  report, §1.2, table 1.1](https://sidhiee.beeindia.gov.in/images/DigitalLibrary/637873442708923560.pdf#page=15),
  energy discussion read. Brass extrusion units report 1,037–1,186 kcal/kg
  rod, about 4.34–4.96 GJ/t rod combined energy (4.184 kJ/kcal).
  Do not scale this by the separate billet yield or add it to unit duties.
  Confirm included operations
  before comparison. Neither Indian benchmark establishes US C36000 performance.
- [Ullmann’s, Copper Alloys](https://doi.org/10.1002/14356007.a07_525),
  original edition, §§3–4 pp. 239–242, §10 pp. 269–270 and §11 pp. 270–271.
  Read status reported by the issue author only. Discovery pointer for route
  and controls, no chapter data used.

## Balance and next decision

For a steady campaign let F be external dry metal input, S its purchased
scrap portion and R remelted home metal, all on the same mass basis.
Report S/F separately from (S + R)/(F + R). Net metal yield is accepted
metal/F. Internal returns cancel across the gate but increase furnace duty.
Correct for changes in heel, work in progress and scrap stocks on short runs.

For each element, external input equals accepted rod content plus exports in
scrap, dross, dust, scale, liquids and air at steady state. Thus purchased Zn
make-up equals product Zn plus all exported Zn less Zn in other purchased feeds.
Possible oxidation follows 2 Zn + O₂ → 2 ZnO. Use measured elemental assays
because oxygen and entrained solids add dust mass. Better capture moves Zn
from air to dust without restoring it to the melt. Decide on dust recovery,
scrap allocation and liquor metal credits only after confirming destinations
and recovery yields.

**Next deliverable after review** is a block flow diagram with a stream
register and one campaign reconciliation. Request charge tickets, assays,
stage weights, rejects, emissions and utility meters. Resolve melt and anneal
temperatures, holding times, atmosphere, cooling duty, Zn partition and
capture, pickle depletion and purge rates. Obtain Cu–Zn–Pb phase and enthalpy
data for a CALPHAD alloy model. Start with measured Zn loss per heat
instead of assuming gas–metal equilibrium. For a sulfuric bath, check
electrolyte activities and dissolved Cu, Zn and Pb against liquor assays
and measure dissolution rates on representative scale. Record furnace
pressure and gas flow with each heat. Alloying is physical mixing, so
track metal recovery by stage in place of reaction selectivity.
No catalytic reactor is
proposed. Defer a balanced PFD, inventory and 3D work pending evidence.
