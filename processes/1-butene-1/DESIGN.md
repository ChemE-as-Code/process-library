# 1-Butene by selective ethylene dimerisation

## Route and evidence, 2026-12-25

Part of #879. Select the dedicated ethylene route for polyethylene-1.
[Chauvin's Nobel lecture](https://www.nobelprize.org/uploads/2018/06/chauvin-slides.pdf)
(slide 9 read) documents homogeneous titanium catalysis and polyethylene
service at industrial scale, with 20 units operating and 0.4 Mt/a reported
at the time. This establishes deployment of the route, not this design.

Full-range Ni oligomerisation also reached industrial scale (300 kt/a
first SHOP plant according to the [sibling basis](../linear-alpha-olefins-1/process/design-basis.yaml),
read, underlying review not independently checked). That model's C4 cut
contains about 10.5 mol% ethylene and needs further purification. Dedicated
production avoids tying comonomer supply to sales of the full oligomer range.
Recovery from refinery or cracker C4, butane dehydrogenation and production
of the other isomers are outside this comparison. Their scales were not
qualified here. No commercial inventory, report preview or encyclopedia
data enter the model.

[US4101600A](https://patents.google.com/patent/US4101600A/en) (experimental
sections read) demonstrates titanium alkoxide with triethylaluminium at
bench scale and reports hexenes and polymer alongside butene. The patent's
solvent and pretreatment are not an industrial recipe for this study.
[Taguchi study](https://doi.org/10.1155/2022/1699196) (indexed process
description read only) supports liquid reaction with fresh and recycled
ethylene and identifies fouling. [US20210206890A1](https://patents.google.com/patent/US20210206890A1/en)
(commercial plant discussion) describes external circulation cooling and a
50–55 °C operating region. It reports up to 93% 1-butene selectivity
under commercial plant conditions and about 80–85% ethylene conversion
without specifying whether conversion is per pass. We assume the low
end per pass because it gives the largest recycle load within that range.
We use the commercial selectivity ceiling as an optimistic case for
fresh feed demand. Example 1 of US4101600A gives only about 78 wt%
1-butene by difference after hexenes and polymer in a bench experiment.
Lower selectivity would increase feed and heavy residue per kg of S7.
All operating choices below are ASSUMED.

## Basis and hydrocarbon balance

At 8000 h/a, 5000 kg/h fresh gives about 37.2 kt/a of product, comparable
in order to the individual projects on slide 9. Generic EU cracker site.
Count polymer-grade ethylene from ethylene-1 as pure. No inerts enter,
so purge is zero. Actual feed conditioning, inert buildup and purge losses
must be checked. All pressures are absolute. Equipment envelopes, plot and
access distances reserve space only and require site review.

* M-101 combines fresh gas at 2.5 MPa and recycle. S2 represents the
  warmed feed at reactor temperature. Sensible heating is omitted.
* R-101 operates at 52 °C and 2.4 MPa with ASSUMED 80% conversion per
  pass and 93% mass selectivity to 1-butene. The remaining 7% forms
  C6+ represented by 1-hexene. These are screening choices to expose
  recycle and by-product loads. No kinetics or catalyst performance fit.
  Two or three ethylene molecules form one C4 or C6 molecule respectively.
  The script checks ethylene equivalents, conserving both carbon and hydrogen.
* V-101 represents chemical deactivation and separation of nonvolatile
  catalyst residue from recovered hydrocarbons. No entrainment or loss.
  Catalyst solution enters and spent residue leaves at equal mass outside
  the hydrocarbon streams, ASSUMED 0.1 kg/t fresh (0.5 kg/h) for inventory
  sensitivity only. Formulation, deactivator demand, carrier recovery,
  heat of quench and polymer fouling require supplier data.
* V-102 combines staged degassing, stripping and recompression in one
  specified split. Leave 0.1 kg/h of ethylene in S6. Reacted mass must
  be 4999.9 kg/h, so reactor feed is 6249.875 and return is 1249.875 kg/h.
  C4 and C6 pass entirely to finishing. A single equilibrium flash would
  not justify these recoveries. Reflux, stages and losses for stripping
  are unresolved and its thermal duty is omitted.
* C-101 sends 4649.907 kg/h butene and all residual ethylene overhead
  and 349.993 kg/h C6+ to technical olefin service. Sharp separation is
  an ideal limit. S7 at 700 kPa and 313.15 K contains 99.9978 wt% butene
  with 21.5 ppm by mass ethylene. The [Ruspetrochem sheet](https://ruspetrochem.ru/pdfs/Butene-1-Datasheet.pdf)
  (indexed page 1, direct link returned HTTP 404 on recheck) gives a commercial HDPE comparison of at least 99.5 wt%
  and at most 500 ppm by mass ethylene. Both pass on paper, including
  our tighter 99.9 wt% target. Actual C6 carryover, other C4 isomers,
  moisture, poisons and catalyst traces need analysis before release.
  The user plant counts the stream as pure and assumes delivery at
  4.4 MPa. Transfer pumping and storage are outside the producer gate.

## Energy and allocation

Run `cheme run scripts/balance.py`. Formation enthalpies use the same
three components as linear-alpha-olefins-1, with methods in materials.yaml.
Subtract reactant from product gas enthalpies at 298.15 K to obtain
−105150 and −201180 kJ/kmol of C4 and C6 respectively. Multiplying by
production in kmol/h and dividing by 3600 gives 2653 kW removed by
recirculation cooling Q1. This estimate omits solution and phase effects.

ASSUMED 0.04 kWh/kg recycle covers compression (order of isothermal
work RT ln(2.5/0.7) per mole at 320 K and 85% efficiency). Q2 rejects
the drive work. C-101 uses ASSUMED reflux 2 and vaporisation heat
330 kJ/kg, so Q3 and Q4 each equal three times distillate mass rate
times latent heat. The minimum-reflux screen infers overhead by boiling
order and estimates 0.18 at 700 kPa, below 2. Its estimated bottom
415 K leaves about 10 K to 500 kPa steam. The margin is marginal at the assumed minimum approach. The unrun
shortcut specification uses ASSUMED key leakages of 0.00001 to approximate
the sharp split. Only its reflux enters the calculation. Check rigorous VLE, column
sizing and subcooling before using this utility estimate.

Per kg of S7 before allocation, fresh ethylene is 1.07527 kg and heavy
cut 0.07527 kg. Steam delivers 0.275 kWh, drive power is 0.01075 kWh
and cooling removes 0.85629 kWh. Steam and cooling are lower bounds because
the V-102 stripping duty is omitted. No pump loads or heat integration.
Under [system model §2](../../docs/system-model.md), allocate by mass
(93.00014% to S7 and 6.99986% to S8) provisionally. Shared reaction and recovery prevent clean
subdivision, both saleable olefin streams have similar energy per mass
and no comparable prices were established to test the fivefold rule.
Revisit with measured cut quality and prices. Catalyst supply and waste
treatment have no defensible dataset match. No simulator or independent
review has qualified the concept.
