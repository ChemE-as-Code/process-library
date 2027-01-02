# On-purpose 1,3-butadiene | #1565

## Decision for review

Select direct gas-phase oxidative dehydrogenation (ODH) of mixed n-butenes
with air and steam. A gives an isolated reactor test on a specified cut,
and B addresses the oxygen-bearing effluent. This lets us study the cost in
heat removal and gas recovery of avoiding a hydrogen equilibrium limitation.
A's upstream isomerization improves yield in the paired test but adds another
catalyst and reaction zone. Keep it as a sensitivity. No economic ranking.

Propose a future `n-butene-odh` variant under `butadiene` in
[coverage.yaml](../../coverage.yaml), broadening its extraction-only title.
Keep [butadiene-1](../butadiene-1/DESIGN.md) (#615) as the cracker recovery
route and current consumer supply. #879 concerns upstream butenes, #1479
the ethane analogue. No new coverage, market share or child issue claimed.

### Alternatives screened from #1565 and C

- Direct n-butane in cyclic chromia/alumina fixed beds makes butenes alongside
  diene. Alternate endothermic production with purge and air regeneration.
  Burning deposits restores heat, with supplemental fuel and bed heat storage
  to be checked. Cycle timing, switching isolation and butene recycle are unresolved.
- Staging n-butane to butenes then diene permits independent severity and
  interstage hydrogen removal but needs a second hot section and a C4 split.
  [propylene-pdh-1](../propylene-pdh-1/) offers heater, regeneration accounting
  and hydrogen recovery patterns. Its moving bed cannot set fixed-bed cycle times.
- Steam-diluted nonoxidative n-butene conversion lowers hydrocarbon partial
  pressure. Supply endothermic duty through superheat and reheating, then
  condense water and evaluate hydrogen recovery versus mixed fuel gas.
  No hydrogen credit assumed for any route.
- Lebedev conversion of ethanol from [ethanol-1](../ethanol-1/) is a separate
  feed variant requiring a new water and oxygenate balance. Outside this cut.

## Material basis and evidence

ASSUMED generic site, 12.5 t/h of contained diene over 8,000 h/y (100 kt/y).
This is the scale of [butadiene-1 D-002](../butadiene-1/DESIGN.md), so that both
routes load the same extraction and finishing train. It implies neither demand
nor a chosen plant size. ASSUMED product is inhibited liquid of at least
99.6 wt%, the specification limit butadiene-1 works to. Normalise to one tonne
of contained diene at the gate. Commercial capacity, geography, delivery
pressure, inhibitor dose and limits on water, oxygen, acetylenes and peroxides
remain open.
ASSUMED imported refinery C4 cut, vaporized for reaction. Supplier and
delivery state open. Match A's test gas by volume (ASSUMED ideal gas):
69.4% n-butane, 9.0% cis-2-butene, 20.0% trans-2-butene and 1.6% 1-butene.

The candidate library feed is `c4-raffinate-2`, produced by
[mtbe-1](../mtbe-1/DESIGN.md) and used as the n-butene feed in
[butanone-1](../butanone-1/process.yaml). The registry records no composition.
Butanone-1 assumes 87 wt% n-butenes, much richer than A's 30.6 vol%
(about 29.9 wt% using the molar masses below). The washed cut in mtbe-1
retains 0.28 wt% isobutene, 400 ppm by mass of water and about 9 ppm by
mass of methanol. A lists none of these in the C4 test gas. Verify the
assay and conditioning needs before substituting raffinate-2.
Only cis-2-butene and trans-2-butene are registry gaps in A's cut.
[1-butene-1](../1-butene-1/) could supply only a constituent. Treat butane
as a carrier pending reactivity data.

Balanced formula accounting (loss equations are limiting cases, no assigned splits):

- Selected: C4H8 + ½ O2 → C4H6 + H2O.
- Thermal sequence: C4H10 → C4H8 + H2, then C4H8 → C4H6 + H2.
  Net C4H10 → C4H6 + 2 H2.
- Cracking: C4H10 → C2H6 + C2H4. Idealized coke: C4H8 → 4 C + 4 H2.
  Regeneration: C + O2 → CO2. Include this carbon separately from fuel
  and reactor emissions, checking incomplete burn to CO.
- Overoxidation: C4H8 + 6 O2 → 4 CO2 + 4 H2O.
  Partial oxidation example: C4H8 + 4 O2 → 4 CO + 4 H2O.

From the [registry](../../chemicals/chemicals.yaml) in g/mol, using
1-butene for all structural isomers, theoretical pure feed per tonne
of diene at complete conversion, selectivity and recovery is
56.108 / 54.092 = **1.0373 t n-butenes** or
58.124 / 54.092 = **1.0745 t n-butane** for the thermal routes starting
from butane. Excludes carrier, recycle and dilution.

A, control 1b, tubular mixed Bi-Mo oxide bed with Co, Ni and Fe,
380 °C, 0.8 g n-butenes per g catalyst per hour, molar oxygen from air /
n-butenes / steam of 1 / 1 / 4. Reported single-pass conversion 94.8%,
selectivity 81.3%, yield 77.1%. ASSUMED molar interpretation of the GC
results (percentage denominators not explicit). X is net total n-butenes
consumed / charged, S is diene formed / n-butenes consumed, Y = XS
per mole charged, consistent within rounding. Isomerization alone does
not count. Mass X is unchanged, mass S and Y multiply their molar values
by 54.092 / 56.108, giving about 0.784 kg/kg consumed and 0.743 kg/kg
charged before recovery. Neither is a yield on total C4.

Use 1b to minimize unconverted n-butenes exported per mole charged on
the once-through basis. Among A's controls without isomerization (1b–4b,
360–390 °C), 1b has the highest conversion but the lowest selectivity and
yield. Control 3b at 360 °C sets the opposite ends of all three ranges
with 91.6% conversion, 86.8% selectivity and 79.5% yield.

After Fig. 6, A states that the ODH catalyst lasts about three years and
needs no periodic regeneration. Run 1b does not demonstrate that lifetime.
Assume no scheduled regeneration and verify fouling and any intermittent
burn separately. Pressure, residence time, heat of reaction for the selected
ODH route, loss distribution and overall fresh-feed yield remain open.

## Proposed battery limits and review holds

Include feed conditioning, air compression, steam and cooled tubular
reaction. Adapt the heat recovery concept of [ethylene-odh-1](../ethylene-odh-1/).
Check hot spots and loss of cooling under competing combustion before
crediting steam export. Following B, quench out heavies, compress and
intercool, separate contaminated condensate, absorb C4 from permanent
gases, strip residual oxygen and desorb hydrocarbons. Account for solvent
loss, aqueous acids to treatment, spent catalyst and nitrogen/COx vent
with VOC control. Test purge gas for oxygen and heating value before
considering fuel use. No saleable hydrogen expected from the main reaction.

Reference the aqueous NMP washer, rectification, after-wash, degassing
and finishing of butadiene-1 once inside the product boundary. Require a
conditioned C4 assay at its vaporizer. Expect much more normal butane
and little isobutene, with potential dissolved oxygen, water and oxygenates.
Remeasure acetylene and light-end loads. Recheck solvent circulation,
dilution safety, finishing reflux and recovery given that design's D-014
limitations. Its raffinate customers and utility factors do not transfer.
ASSUMED once-through test basis with residual C4 exported without credit.
Evaluate butene enrichment and return only with a butane/inert purge
and verified impurity and solvent limits.

B flags explosive mixtures and peroxide initiation. Require a flammability
review through steam condensation, oxygen monitoring and trips, purge
verification at transitions and peroxide control before concentration.
D shows why idle pump branches matter. Review stagnant volumes, popcorn
polymer inspection, inhibition and remote isolation even during outages.
Materials for acidic condensate and oxygen service, relief and safeguards
need specialist review. The test composition is no operating instruction.

Next after human acceptance: a reactor-to-extraction interface balance
per basis tonne with explicit carbon and oxygen residuals and a purge
sensitivity. Obtain isomer kinetics, CO/CO2 and oxygenate splits, heat
release and recovery data first. Screen Peng–Robinson for light gas/C4
and validate activity coefficients against measured aqueous NMP/C4 VLE
and absorber LLE. No validated parameters, commercial benchmark or specific
steam, power, fuel or cooling figures available here. Upstream production,
offsite treatment and downstream use excluded. Unreviewed brief only.

## Evidence and reuse

| Source and year | Locator and access | Reuse here |
|---|---|---|
| A [Preparation of butadiene by oxidative dehydrogenation of n-butene after preceding isomerization](https://patents.google.com/patent/US20160318829A1/en), 2016 | Open patent read in part, discussion following Fig. 6, Examples feed, comparative procedure and results 1a and 1b–4b | Experimental facts and own calculations only |
| B [Process for the oxidative dehydrogenation of n-butenes to butadiene](https://patents.google.com/patent/US20140163291A1/en), 2014 | Open patent read in part, description of residual oxygen, quench, compression and desorption | Process principles only |
| C [Dehydrogenation process and catalyst](https://patents.google.com/patent/US3835199A/en), 1974 | Open patent read in part, background and Examples 1–3 | Cycle principles only |
| D [CSB Releases Final TPC Report](https://www.csb.gov/csb-releases-final-tpc-report-/?pg=13), 2022 | Open release, findings on temporary dead leg and isolation read, full report not reviewed | Incident lessons only |
| [Butadiene, Ullmann’s Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a04_431.pub2), pub2, year unverified | §4 p. 385 and §4.1 pp. 385–388 including Fig. 2 p. 386 per #1565, licensed pointer only, not consulted here | No content or values reused |

Patent disclosure does not establish freedom to operate.
