# PET bottle reclamation for fibre

## D-01 Scope and evidence

[Franklin Associates, revised 2011](https://petresin.org/wp-content/uploads/2023/03/Franklin-LCI-Recycled-HDPE-and-PET-Resin-2010-rev-2011.pdf#page=33),
chapter 2, pp. 2-14 to 2-16, reports a four-reclaimer US survey. Reference
year 2011 denotes publication, not a common metering year. This screening model
uses selected survey facts and our own conversions. The surveyed feed includes
flake, so treating it all as bales is ASSUMED. Capacity of 1 t/h, 8000 h/y and
20 years are ASSUMED normalisation choices.

Under [system model §3](../../docs/system-model.md#3-wastes-recyclables-and-energy-recovery)
sorted waste arrives burden-free. Collection, primary sorting, baling, inbound
freight and downstream fibre spinning are outside. No avoided virgin PET is
credited. The registry separates reclaimed resin from virgin PET to prevent
automatic substitution. No solid-state post-condensation, food-contact approval
or bottle-grade specification is assumed. Intrinsic viscosity, colour, PVC and
moisture limits remain OPEN. The spinner handles final drying.

## D-02 Material balance per tonne of pellets

Table 2-9 gives a physical input ratio of 1.25, consistent with the reported
80% recovery. Keep it unallocated. ASSUMED stage splits in kg follow.

* U101 opens, sorts and shreds 1250 kg, removing 210 kg of rejects.
* U201 hot-washes 1040 kg with caustic, floats off 20.408 kg of recoverables
  (mixed closures stand in for all saleable non-PET material), rinses and dries
  the sinks. This coproduct estimate follows 1000/0.98 − 1000, or 1.63% of
  intake. The survey's approximate “just over 1 percent” is too coarse to
  constrain the split independently.
* Treat the reported landfill and suspended solids as PET-allocated. Landfill
  totals 220/0.98 = 224.490 kg including 14.490 kg dry sludge after sorting
  rejects. Another 2.98/0.98 = 3.041 kg leaves suspended in purge. The remaining
  1250 − 1000 − 20.408 − 224.490 − 3.041 = 2.061 kg is an explicit unclassified
  loss S10. Its location at washing is ASSUMED. Total unsaleable material is
  18.37% of intake, close to the separate 18.3% survey average.
* U301 extrudes, melt-filters and pelletises 1000 kg dry flake with ASSUMED
  unity net yield. Start-up and filter losses need measurements. At finishing
  yield y, upstream inputs scale by 1/y and added scrap is 1000(1/y − 1) kg.

The ledger tracks conserved bulk fractions, without a molecular assay.
ASSUMED all fresh water and wash agents leave with the suspended solids,
giving 436.987 kg purge. Net consumption proxies makeup. Circulation, dryer
evaporation, cake moisture and chemical transformations remain OPEN. The
survey implies 7.26/0.98 kg BOD and 20.2/0.98 kg COD per tonne, oxygen demands
rather than additional solids. Sanitary landfill, alkaline purge neutralisation
and biological treatment remain treatment gaps pending waste assays and site
acceptance. Dust, volatiles and combustion emissions remain unresolved.

## D-03 Plant inputs and allocation

Use table 2-9 and the separate finishing estimate on p. 2-16. Divide common
operating inputs by 0.98 to undo survey allocation. For utilities per thousand
pounds also divide by 0.45359237 to convert to tonnes. With both divisors,
208 kWh becomes 467.920 kWh (Q1 includes sorting), 1207 cubic feet times
0.028316846592 becomes 76.888 m³ gas and 47.3 US gallons times 3.785411784
becomes 402.794 L water (ASSUMED 1 kg/L). Apply the same gallon conversion to
0.036 gal LPG, about 0.307 L/t. Gas reference conditions and fuel combustion
links are OPEN. ASSUMED all fuel serves reclamation.

Active NaOH is 23.8/0.98 = 24.286 kg. Citrus extract, surfactant, defoamer
and wetting agent together contribute (2.87 + 0.76 + 2.23 + 0.87)/0.98 =
6.867 kg. Formulations remain OPEN. Finishing power applies directly to
clean flake, ASSUMED outside the survey allocation, so Q2 is 218/0.45359237 =
480.608 kWh. The inventory stores whole-plant flows. Apply mass allocation
once to the joint line (98% pellets, 2% floats) in the absence of matched
prices. This approximation assigns 2% of finishing power to floats too.
Separate finishing when subsystem meters become available.

## D-04 Electricity comparison

Before allocation the line draws 948.53 kWh/t. [Virgin PET](../pet-1/process.yaml)
uses about 194 kWh/t, a factor of 4.9 lower. That design starts with refined
monomers and supplies esterification and polymerisation heat separately.
Here washing and grinding alone share a flake line drawing 468 kWh/t and a
second melt pass adds 481 kWh/t. These gate electricity figures exclude the
energy embodied in virgin monomers and cannot establish a climate ranking.

The [open conversion model](../../lci/open/plastics-conversion.yaml)
plastic-recycled-pellet-pet draws 592.328 kWh/t starting at washed flake.
Its sheet extrusion proxy includes drying and assumes 1.03 kg flake/kg pellets.
The full bale route draws 1.60 times that power, while finishing alone draws
0.81 times as much. Neither comparator independently validates bale recovery.

## D-05 Plot assumptions

Reserve three package envelopes in material flow order with bale access to
the south and utilities to the north. All dimensions and clearances are
ASSUMED space allowances only. Equipment sizing, bale storage, fire protection
and caustic containment need site and vendor review.
