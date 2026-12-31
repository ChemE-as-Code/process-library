# Aerosols – filling a household air freshener

Aerosols here are **filled pressurised dispensers**. Airborne particles are outside scope.
[Issue #1272](https://github.com/ChemE-as-Code/process-library/issues/1272) · P3 · **Unreviewed discovery brief. Maturity is not assessed.** Discovery priority remains pending and deployment of this specific route is unverified.

## Product and gate

Sell **1,000 tested, capped and case-packed cans at the filling plant gate**, each with
200 g net in a 300 mL internal-capacity lined tinplate can. The **ASSUMED** design case
uses 180 g of water-based fragrance concentrate and 20 g of liquefied isobutane per can.
The consumer shakes the two liquid phases before spraying. These round quantities define
a comparison basis only. CARB documents a related hydrocarbon blend [1] and McBride
markets commercial aerosol manufacturing [2]. Neither establishes this recipe or line.

A room spray exercises both liquid dosing and flammable gas handling without the
suspension and valve-blockage questions of a powder dry shampoo or the bag sealing
and product isolation steps of a bag-on-valve gel. Choose a single hydrocarbon to
isolate the pressure effect of propellant choice.

Buy formulated concentrate and mix to restore uniformity in a closed tank. Dose into
purchased decorated cans, fit dip-tube valves and crimp the cups. Meter liquid
propellant through the valve in a separate gassing room. This keeps the cup sealed
during charging but limits flow through the valve. Under-the-cup equipment admits
propellant through a wider gap beneath the lifted cup and must seal it immediately
after charging [3]. Compare measured head losses and cycle times before choosing equipment.

Check weight and pass each filled unit through a guarded hot-water bath, with exposure
validated to reach the pressure corresponding to 50 °C [4]. Segregate leaking or
permanently distorted cans, dry accepted cans, fit purchased actuators and caps,
code and pack in purchased cases. Send rejects for controlled off-site treatment
and contaminated wash water to wastewater treatment. No saleable co-product or
scrap credit. Concentrate manufacture, can making, propellant production, distribution,
spraying and disposal are outside the gate.

## Calculated material balance

**ASSUMED** stress case with ten full rejects per 1,000 accepted (10/1,010 or
0.9901% of starts), all before finishing. Count their full charge as waste.
Assume 1% of purchased gas escapes to air at charging, no recovery, no other
product loss and no finishing scrap. Actual leakage from rejects and wash residues
are **OPEN**. Packaging weights below are **ASSUMED** accounting inputs pending
weighing. Case mass is allocated across accepted units.

| Purchased component | g per applicable can | kg in | kg sold | kg rejected | kg to air | kg in per 1,000 kg net sold |
|---|---:|---:|---:|---:|---:|---:|
| Concentrate | 180 | 181.8 | 180 | 1.8 | 0 | 909 |
| Isobutane retained per fill | 20 | 20.4040 | 20 | 0.2 | 0.2040 | 102.0202 |
| Can | 60 | 60.6 | 60 | 0.6 | 0 | 303 |
| Valve assembly | 5 | 5.05 | 5 | 0.05 | 0 | 25.25 |
| Actuator | 3 | 3 | 3 | 0 | 0 | 15 |
| Cap | 7 | 7 | 7 | 0 | 0 | 35 |
| Corrugated case share | 15 | 15 | 15 | 0 | 0 | 75 |
| Total | | 292.8540 | 290 | 2.65 | 0.2040 | 1464.2702 |

Multiply grams by 1,010 through testing or 1,000 thereafter and divide by 1,000.
Gas purchase is 20.2/(1 − loss fraction) kg. Closure error is
292.8540 − 290 − 2.65 − 0.2040 = **0 kg** at shown precision.
Utility water is separately **OPEN** on both sides, including bath makeup, evaporation
and purge. For 1,000 kg net multiply all flows by 1,000/200 = 5 before rounding.
That gives 5,000 good cans, 1,450 kg packed output, 13.25 kg rejects and 1.0202 kg air loss.
At **ASSUMED** 2% loss, purchase rises to 20.2/0.98 = 20.6122 kg and
air loss to 0.4122 kg per 1,000 good cans (103.0612 and 2.0612 kg per tonne net).

Bath heat is **OPEN**. Measure startup and steady heat separately, including makeup
and losses, and divide total campaign heat by accepted thousands. Line electricity
is **OPEN**. Meter mixer, filler, compressor, ventilation, bath drives and finishing
over the same campaign, separating any electric bath heating to prevent double counting.

## Pressure and market screens

At 50 °C (323.15 K), assume a separate pure liquid propellant phase, available
headspace, negligible residual air and concentrate vapour, and 1 bar ambient.
Using the NIST Antoine correlations [5, 6], calculated gauge pressure in bar is
the saturation pressure in bar absolute minus ambient.

- Isobutane gives 10^(4.3281 − 1132.108/(323.15 + 0.918)) − 1 = **5.83 bar gauge**.
- Substituting n-butane at equal mass gives 10^(4.35576 − 1175.581/(323.15 − 2.071)) − 1
  = **3.95 bar gauge**. Lower driving pressure could change atomisation.

Both estimates fall below the EU metal dispenser ceiling of **12 bar gauge at
50 °C** for flammable liquefied gas [4]. Trapped air and solvent vapour can raise
pressure. Overfill can eliminate expansion space and burst the can. Verify hot liquid
volume, measured mixture pressure, corrosion resistance, crimp integrity and container
proof and burst ratings before accepting any fill. This screen cannot certify safety.

DME also provides a liquid reservoir but can partition into the aqueous phase,
requiring new equilibrium and seal tests. Compressed nitrogen removes the flammable
propellant inventory but pressure declines as headspace expands. Check end-of-use spray
and residual product before comparing equal service. For isobutane releases, provide
mechanical extraction, ignition control and fixed gas detection positioned for actual
airflow and low points, with alarms and charge isolation on ventilation failure [7, 8].
Site hazard analysis and trip settings remain **OPEN**.

For US federal screening [9], the double-phase air freshener VOC limit is 30% by
weight. Counting all isobutane gives 20/200 = 10%, leaving at most
0.30 × 200 − 20 = 40 g per can for other counted VOCs. Confirm concentrate
composition, exclusions and state limits separately from plant emission permits.
The hydrocarbon case contains no fluorinated propellant. EU F-gas restrictions [10]
require a category check before any HFC substitution. The technical aerosol entry
covers technical uses, so its deadlines cannot simply be assigned to room fragrance.

## Supply and decision

Checked against local `main`. `processes/butane-isomerisation-1` offers an isobutane
candidate pending aerosol-grade purity and odour checks. `processes/dimethyl-ether-1`
is the DME alternative. `processes/ethanol-1` could supply solvent upstream if the
concentrate contains ethanol. The open activity `tinplate` in `lci/open/steel-routes.yaml`
ends at sheet. Forming, lining, decoration, valve assemblies, actuators, caps and
converted cases remain supply gaps for this model.

**Recommend a separate filling entry once qualified.** Can count drives packaging
and testing while gas losses follow charge mass. Both would disappear in a bulk
concentrate entry. Before Tier 1 obtain a named line and throughput, signed formulation
and package specifications, hot tests and discharge curves, campaign purchase and
reject records, measured emissions and recovery, water and energy logs, waste destinations
and jurisdiction-specific approvals. These remain **OPEN**. No process ID reserved.

## Source register

Only facts and independently calculated results are used. The [Kirk-Othmer series](https://doi.org/10.1002/0471238961)
is a Wiley proprietary title lead only. Edition, chapter DOI and relevant sections
for *Aerosols* remain **OPEN**.

1. [CARB 1999 rulemaking analysis](https://ww2.arb.ca.gov/sites/default/files/barcu/regact/midterm2/isor.pdf#page=117), double-phase air freshener formulation discussion. California agency publication, rights retained.
2. [McBride Aerosols](https://www.mcbride.co.uk/our-business/mcbride-aerosols/), division overview and air freshener packaging example. Company copyright.
3. [CA3010511C](https://patents.google.com/patent/CA3010511C/en), background paragraphs 0004–0007. Published patent, no rights or implementation licence assumed.
4. [Directive 75/324/EEC](https://eur-lex.europa.eu/eli/dir/1975/324/oj/eng), Annex 1, 3 and 6.1.4, with [2016/2037](https://eur-lex.europa.eu/eli/dir/2016/2037/oj/eng), replacement point 3.1.2. EU legal texts, EUR-Lex reuse terms.
5. [NIST isobutane](https://webbook.nist.gov/cgi/cbook.cgi?ID=C75285&Mask=4&Type=ANTOINE), Antoine parameters, Das et al. (1973), Kelvin and bar. NIST SRD 69 copyright, factual inputs only.
6. [NIST butane](https://webbook.nist.gov/cgi/cbook.cgi?ID=C106978&Mask=4&Type=ANTOINE), same section, authors, units and terms.
7. [Zigler equipment catalogue](https://jmreurope.eu/wp-content/uploads/2019/02/Zigler-katalog-EN-2019.pdf#page=20), aerosol safety and ventilation, PDF p. 20. Vendor copyright.
8. [HSE flammable gas detection](https://www.hse.gov.uk/pubns/gasdetector.pdf), paragraphs 53–63 on positioning and alarms. Crown copyright.
9. [40 CFR Part 59](https://www.govinfo.gov/content/pkg/CFR-2025-title40-vol6/xhtml/CFR-2025-title40-vol6-chapI-subchapC.html), 2025 edition, Subpart C §§59.202–203 and Table 1, air fresheners. US federal public domain.
10. [Regulation (EU) 2024/573](https://eur-lex.europa.eu/eli/reg/2024/573/oj/eng), Articles 3 and 11 and Annex IV item 19. EU legal text, EUR-Lex reuse terms.
