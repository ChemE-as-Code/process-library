# Carbon disulfide design decisions · 2026-12-23 · #891

## Evidence and route selection

Open sources read for this concept follow. Figures below describe different plants.

* Indo Baijin identifies natural gas on its [product page](https://www.indobaijinchemicals.com/product/)
  and reports [75,000 t/y capacity](https://www.indobaijinchemicals.com/infrastructure/).
  The commercial specification gives a minimum purity of 99.8% by difference.
  This establishes industrial deployment and a saleable liquid target. It does
  not establish this model's yield, plant configuration or achieved output.
* The [EPA-hosted Stauffer site report](https://semspub.epa.gov/work/03/154518.pdf#page=52)
  records historical maximum production around 40 tons/day, with charcoal or
  oil coke and sulfur in retorts. This is a commercial solid-carbon example,
  with no breakdown between the two feeds.
* [US2536680A](https://patents.google.com/patent/US2536680A/en), description and claims,
  supports methane-rich gas, a catalytic bed, sulfur excess of 10–15%, reaction
  at 550–650 °C, oil absorption, stripping and final fractionation. Patent
  conditions alone do not demonstrate commercial throughput.

Select methane because the producer documents both current industrial service and
product quality. Charcoal retorts and electric furnaces are outside this model.
The issue's encyclopedia summaries were leads only. No licensed chapters,
commercial databases or independent plant balance were used. No primary kinetics
paper was used. Catalyst selection, activity decay and residence time remain open.

## Material basis and closure

ASSUMED 100 kmol/h dry methane at 8,000 h/y gives 60.24 kt/y of product, a round
feed basis below the documented capacity. Natural gas pretreatment is upstream.
Use 600 °C and 10% excess sulfur within the patent window. Pressure (300 kPa
absolute at reactor exit), all stream delivery conditions and pressure drops are
ASSUMED for a low-pressure train. The combined fired coil and bed convert an
ASSUMED 99% of methane with complete selectivity. This high conversion tests
near-stoichiometric demand. COS, coke, heavier feed components and catalyst
replacement need measured data.

For each kmol CH₄ reacted, four kmol S atoms give one kmol CS₂ and two kmol
H₂S. S8 is a **mass accounting equivalent** throughout the flowsheet. The
reactor takes 55 kmol/h S8 equivalent including 49.5 fresh. Condensing all
unreacted sulfur returns 55 − 99/2 = 5.5 kmol/h by pump. This closes the tear
analytically with no purge. The script checks mass and C, H and S on each
block and across the plant using the same rounded atomic masses as the Tier 0
estimate (C 12.011, H 1.008, S 32.065). The registry rounds S differently.

After sulfur removal, cool and condense bulk CS₂, wash remaining gas with
recirculated oil, strip rich oil and fractionate the combined crude liquid
to reject light H₂S. C301 represents all four operations by one ASSUMED
99.9% CS₂ recovery with complete rejection of H₂S and methane. S6 is pure
in this approximation. No impurity assay or sales compliance is predicted.
S7 takes all unrecovered CS₂. Oil make-up and losses are unresolved. No
individual column or reflux ratio exists for the minimum reflux screen.
Solvent loading, vapour equilibrium, stages and reflux require a separate design.

## Heat and utilities

Gas formation enthalpies at 298 K read from NIST Chemistry WebBook for
[methane](https://webbook.nist.gov/cgi/cbook.cgi?ID=C74828&Mask=1),
[disulfur](https://webbook.nist.gov/cgi/cbook.cgi?ID=C23550450&Mask=1),
[CS₂](https://webbook.nist.gov/cgi/cbook.cgi?ID=C75150&Mask=1) and
[H₂S](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7783064&Mask=1)
give 116.9 + 2(−20.6) − (−74.9) − 2(128.6) = −106.6 kJ/mol CH₄
for CH₄ + 2 S₂ → CS₂ + 2 H₂S. ASSUMED all hot sulfur is S₂, with no S₆
or molecular S₈ vapour. From reference solid sulfur the heat is +150.6
kJ/mol CH₄, hence +301,200 kJ per kmol of the doubled reaction in reactions.yaml.

Q1 charges all circulating sulfur for conversion from 140 °C melt to S₂
at reference temperature (128.6 less ASSUMED 8 kJ/mol S₂ melt enthalpy
above solid), adds gas reaction heat, then heats outlet gases to 600 °C.
Q2 reverses the sulfur path for excess only and cools the other gases to
140 °C. ASSUMED mean heat capacities in J/mol/K are 50 for CH₄ and CS₂,
39 for H₂S and 35 for S₂, rounded screening values. Q5 cools gas to a
common 35 °C reference, condenses product at ASSUMED 27 kJ/mol and rejects
steam and shaft work. Neglect the last 5 K of liquid trim cooling and pump
temperature rise. No steam is generated or exported.

Per kg of S6, the model uses 3.152 MJ absorbed fired heat (3.94 MJ fuel
LHV at ASSUMED 80% efficiency), 0.80 MJ LP steam heat (about 0.38 kg at
ASSUMED 2.1 MJ/kg delivered), 0.050 kWh power and 2.700 MJ cooling.
The steam allowance covers about two product vaporisations plus oil heating.
Power is an ASSUMED circulation allowance without pump curves. Utility levels,
plot dimensions, package envelopes and separation distances are ASSUMED
space and service reservations only. Verify siting by fire and dispersion studies.

## Inventory and comparison

Per kg delivered, S1 is 0.21304 kg methane and S2 is 1.68619 kg fresh sulfur
before Claus return. Including internal recycle gives 1.87355 kg furnace sulfur.
S7 contains 0.8961 kg H₂S plus 0.00213 kg methane and 0.00100 kg CS₂.
Under [system model section 3](../../docs/system-model.md), this residue
passes burden-free to external Claus recovery. No return link or displacement
credit is made. Incoming sulfur links independently by S8 content. The Atlas
maps absorbed heat including background combustion. Standalone core results
leave background factors open.

Direct routine air emissions of CS₂, H₂S and SO₂ are each ASSUMED 0 kg/kg
for closed recovery with no on-site incineration. This excludes unknown
fugitives, storage, start-up, combustion and external Claus stack emissions.
These zeros cannot support an emissions permit or exposure assessment.

Compared with [carbon-disulfide-methane-sulfur](../../lci/open/chemicals-feeds-c1.yaml),
the methane and sulfur floors of 0.2107 and 1.68451 kg/kg increase by factors
1/(0.99 × 0.999) and 1/0.999 respectively. The Tier 0 heat allowance of
3 MJ/kg is slightly below Q1 alone because this model heats circulating excess
and hot products. Separation steam is additional. Tier 0 electricity of
0.3 kWh/kg is six times the allowance here. This concept assumes pressurised
feeds and water cooling without refrigeration or gas compression. Neither
power figure is measured. Aspen and DWSIM were not run.
