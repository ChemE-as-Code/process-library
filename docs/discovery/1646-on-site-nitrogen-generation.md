# On-site nitrogen generation · defined brief for #1646

**Start with a twin-bed carbon molecular sieve (CMS) pressure swing adsorption unit
supplying a continuous inert-gas header.** The measured air demand at two oxygen
limits gives a first test of the cost of tightening the specification. Keep membrane
separation and hydrogen polishing as separate cases because they change the streams
crossing the boundary.

[Issue #1646](https://github.com/ChemE-as-Code/process-library/issues/1646) · parents
#306 and #174 · P3 backlog · proposed, unreviewed, maturity unassessed. No process
ID reserved. ASSUMED identifies choices for screening. Bracketed numbers refer to
the source register. Other results follow from the calculations below.

## Proposed basis

- ASSUMED European Union site, steady demand of 100 Nm³/h of dry product gas.
  Compare per Nm³ delivered at the header, with volume referred to 0 °C and
  1.01325 bar absolute [1]. Peak demand and backup supply remain open.
- Import oil-free dry air at 8 bar absolute and 30 °C with pressure dew point
  −40 °C [1]. ASSUMED binary balance of 79 mol% N2 and 21 mol% O2. Resolve
  argon, CO2 and moisture before specifying a molecular nitrogen assay.
- ASSUMED delivery at 7 bar absolute and 30 °C with at most 1000 ppmv O2 dry.
  Verify pressure losses and the consumer's dew point and impurity limits.
  Throughout, nitrogen grade means 100% minus dry oxygen percentage, so argon
  counts with nitrogen. Hydrogen slip requires a separate limit after polishing.

## Route comparison

The electricity column counts **upstream dry-air supply only**, in kWh per Nm³
of nitrogen product at the indicated grade. These are screening calculations,
excluding skid auxiliaries, boosting, heat and hydrogen production.

| Route and scale to investigate | Oxygen-based grade | N2 recovery from dry air | Electricity |
|---|---|---|---|
| CMS PSA, small to medium continuous loads | 99.9% and 99.999% tested [2] | 39.8% and 16.3% respectively | 0.483 and 1.183 respectively |
| Polymer hollow fibres, small modular loads | 95% case, up to 99.5% advertised [3] | 57.3% at 95% | 0.319 at 95% |
| PSA plus catalytic hydrogen removal of O2, small high-grade loads with H2 available | ppm O2 [4], ASSUMED 1–10 ppm target | 39.8% at 10 ppm, ideal polishing | 0.484 at 10 ppm plus H2 and drying |

For air factor A (dry air volume per dry product volume) and product grade y as
a fraction, binary N2 recovery is y/(0.79 A). Multiply A by 0.152 kWh/Nm³ air
[1] for electricity. At 8 bar absolute the experimental PSA factors were 3.18
and 7.78 [2]. The reference therefore imports 318 Nm³/h and vents a cycle
average of 218 Nm³/h before any off-spec diversion. The membrane factor of
2.1 [3] applies at 7 bar gauge and 25 °C. Its transfer to the proposed header
is ASSUMED pending temperature and pressure corrections.

For deoxo, start with the 1000 ppm PSA case. With complete water removal, zero
H2 slip and no N2 loss (ASSUMED), each Nm³ at 10 ppm needs 0.99999/0.999
Nm³ of crude gas. By `2 H2 + O2 -> 2 H2O` this consumes about 0.00198 Nm³
H2 per Nm³ delivered. Dryer purge and excess hydrogen can change both figures.
The apparent electricity saving over deep PSA cannot establish a cost advantage.

**When to compare cryogenic supply.** No reviewed source establishes a universal
economic cutoff. ASSUMED bid screens for this duty are above 99.5% for a single
membrane stage, above 99.9% for direct PSA as air demand rises, and above
99.999% for deoxo or earlier if hydrogen slip is unacceptable. These trigger
a delivered-cost comparison, not claims of break-even. At large steady demand
compare pipeline nitrogen even at lower grades. The oxygen-led `asu-1` supplies
10,000 Nm³/h gaseous nitrogen at 9 bar absolute with a 10 ppm O2 limit [5].
Compare after pressure regulation and agree how to share costs with oxygen.
Include delivered liquid and vaporisation for intermittent demand.

## Boundary and library hand-over

`utility-instrument-air` owns compression, aftercooling, condensate disposal,
drying and dryer purge [1]. Import its net outlet once. Inside the skid include
guard filtration, separation, receiver, analysis, off-spec diversion and pressure
control. End at the gas header. Storage for outages, distribution, consumer
purging and refrigeration are outside.

- CMS takes up oxygen faster. Collect nitrogen during adsorption, equalise beds,
  depressurise and purge the regenerating bed from the product buffer. Account
  for internal purge before reporting net recovery [2].
- In the membrane case take pressurised retentate as product. Test staged
  separation with recycle compression separately. Discharge oxygen-rich
  permeate or PSA exhaust through a dedicated vent with no oxygen credit [4].
- For polishing include metered H2, catalytic gas-phase reaction, cooling,
  condensate collection and final drying. Review reactor overheating, hydrogen
  release, oxygen enrichment and oxygen deficiency around vents [4]. Track
  spent catalyst, sieve, filters and membrane replacements.
- Direct combustion of air with fuel or oxygen removal using hydrogen or ammonia
  needs its own feed and emissions balance [6]. Include cooling, water knockout,
  CO2/H2O adsorption as needed and regeneration exhaust. Keep combustion gas
  separate until CO2, residual fuel and other impurities meet the header limits.

In `coverage.yaml` the air-separation family already names membrane nitrogen.
Its `psa-vsa` variant covers oxygen (#1640, equilibrium zeolite), so propose a
distinct CMS nitrogen variant on implementation. Share cycle work with core#45.
#1349 makes fibres and #1081 recovers vapours. Neither supplies this header.
#173 and `asu-1` remain the cold-box alternative.

A future entry would update `coverage.yaml`, reuse the nitrogen record in
`chemicals/chemicals.yaml`, check links in `processes/asu-1/process.yaml` and
`processes/utility-instrument-air/process.yaml`, and add its ID to the Process
dropdowns in `.github/ISSUE_TEMPLATE/` forms 1–4. Keep both existing designs
as independent benchmarks.

## Source register

1. Library `processes/utility-instrument-air/DESIGN.md`, basis and electricity
   balance, reviewed. The utility estimate includes dryer losses.
2. Marcinek, [twin-bed PSA dissertation](https://duepublico2.uni-due.de/servlets/MCRFileNodeServlet/duepublico_derivate_00074673/Diss_Marcinek.pdf),
   §5.1.2, pp. 49–50, experimental pressure series 5.1.2-1 and 5.1.2-2
   reviewed. Laboratory benchmark, scale-up unverified.
3. Evonik, [SEPURAN N2 product overview](https://www.evonik.com/en/company/businesslines/AC1/solutions/membrane-separation/nitrogen-production/product-overview.html),
   online, unpaginated, four-inch fast module rating reviewed. Manufacturer
   evidence only. Independent confirmation at matched grade remains open.
4. Asia Industrial Gases Association, [AIGA 060/17](https://asiaiga.org/uploaded_docs/AIGA_060_17_PSA_Membrane_O2_N2_generators_for_publishing_Ver_2_Nov_2017.pdf),
   PSA, membrane and deoxo generator sections reviewed, especially PDF p. 31
   on polishing. Qualitative guidance only.
5. Library `processes/asu-1/DESIGN.md`, GAN product stream 9 and K-4102,
   reviewed. Model specification, no commercial quotation.
6. Ullmann’s [Nitrogen](https://doi.org/10.1002/14356007.a17_457.pub2),
   pub2, §4 Fig. 3 and §§4.2–4.4 pp. 360–365, and
   [Protective Gases](https://doi.org/10.1002/14356007.a22_275.pub2),
   pub2, §§2.5–2.8 pp. 6–8 for demand. Read by issue contributors.
   Only issue notes consulted here. Wiley access restricted, pointers only.

Library design data [1, 5] are CC BY 4.0. Public access to [2–4] does not
establish redistribution rights. No open licence assumed, factual citations only.

## Open questions and next deliverable

After review, prepare a block flow diagram with a cycle-average component
balance. Test ideal-gas splits against [2] before fitting CMS uptake kinetics.
Obtain pressure histories, purge fractions, membrane selectivity and ageing,
catalyst operating window and life, dryer duty, cooling and auxiliary power.
Request matched flow, grade and cost curves including hydrogen and backup
before fixing competitive limits. Confirm the consumer specification and site
with the reviewer. Approval, Project updates and any detailed design remain open.
