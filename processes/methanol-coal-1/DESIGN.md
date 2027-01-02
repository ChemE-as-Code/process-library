# Methanol from coal

## D-001 · Boundary and evidence

ASSUMED 1.8 Mt/a in 8000 h/a, the candidate scale with maintenance downtime,
or 225 t/h across parallel trains. No site or train size selected.
[Air Products, Kingsport Site, PDF p. 6](https://www.netl.doe.gov/sites/default/files/netl-file/lpmeoh-oct1998.pdf#page=6)
supports Eastern coal, external oxygen, Texaco gasification, quench, partial
shift and Rectisol. Follow [#1305](../../docs/discovery/1305-coal-gasification.md)
with wet milling and slurry injection. High-temperature entrained flow
permits slag removal and limits tar ([NETL Gas Turbine Handbook, Entrained
Flow, PDF pp. 3–4](https://netl.doe.gov/sites/default/files/gas-turbine-handbook/1-2-1.pdf#page=3)).
Omit Kingsport's cryogenic split as the whole gas goes to synthesis.

[DOE/NETL-341/101514, 2014](https://www.netl.doe.gov/projects/files/BaselineAnalysisofCrudeMethanolProductionfromCoalandNaturalGas_101514.pdf),
pp. 1, 8 and 21–22, Case 1 uses dried subbituminous coal in a Shell
gasifier and ends at crude methanol. Transfer its CO-rich synthesis
design only. Use the cold wash concept of acid-gas-removal-1 with ideal
regeneration and complete separation as a limiting case.

## D-002 · ASSUMED gasification model

Keep the #1305 screening assay and raw gas to isolate the effect of
adding synthesis. Per kmol C100H80O10N2S pseudo-feed add 2.5 kmol SiO2
to represent about 150 kg inert ash and 8 kmol moisture to approach the
8.5 wt% delivered basis of hard-coal-preparation-1. ASSUMED all S to
H2S, N to nitrogen and carbon to gas to bound recovery. With 90 CO,
10 CO2 and 60 H2 the gasifier consumes 21 water and 39.5 oxygen by
atom balance. Add 45 water for a pumpable roughly 63 wt% solids slurry
and 67 more for quench and shift, retaining the brief's total 120.
Quench evaporation supplies shift steam internally to avoid a separate
steam import in this heat recovery scenario. Shift 40 CO for H2/CO = 2.
Model a small 0.1 kmol water carryover to give a refining load. Treat
sour condensate as water for mass accounting. Neglect COS, ammonia,
methane, solvent losses and guard bed consumption pending gas analysis.

## D-003 · Loop

NETL §3.3.5 pp. 25–26 gives 60% CO conversion per pass and 96% recycle
after condensation at a reactor operating point near 519 K and 51 bar.
Use its split also for nitrogen. Fresh CO divided by 1 − 0.96 × 0.40
gives reactor CO. The inert circulation equals fresh nitrogen divided
by 0.04. Reuse the converter, condensation and finishing sequence of
methanol-1, lumping topping and refining into one ideal distillation
because the model excludes light ends and higher alcohols. Its CO2-rich
makeup and equilibrium results do not transfer. ASSUMED complete liquid
recovery and pure methanol as an upper bound for AA. For consistency
with [methanol-1 D-002](../methanol-1/DESIGN.md), the ASSUMED purchasing
target is at least 99.85 wt% methanol and at most 0.10 wt% water.
Independent grade verification and trace limits remain OPEN. Burn purge fully
with stoichiometric dry air (ASSUMED 21 mol% oxygen for minimum flow),
without export credit. Count both combustion and separated CO2.

## D-004 · States and power

All stream states are ASSUMED for routing. Use 298 K and 101 kPa for
ambient services and storage, approximately 31 bar absolute at injection
to match asu-1's nominal supply, then small losses to the brief's 30 bar
handoff. Neglect ASU traces. Allow slight warming during milling and
cool slag and sour water near ambient for disposal. Represent hot wet gas
after direct quench at 500 K and after exothermic shift at 550 K to keep
steam in the gas. S12 is reheated clean gas. The subzero wash section
is internal. Round NETL §3.3.5's feed preheat, converter temperature and
pressures to 478 and 519 K, 52 and 50.7 bar. Allow a further 0.7 bar
loss to the 310 K separator, warm enough for water cooling. Let down
liquids for atmospheric refining, with boiling water bottoms. Allow
slight positive pressure for acid gas transfer and combustion air,
and a hot 450 K stack after heat recovery. No hydraulic or VLE design.

E1 is a partial site allowance at the compression block. NETL pp. 15,
17 (Exhibits 3-1 and 3-4), Case 1, gives about 427 t/h crude. Its
Rectisol, synthesis feed compression, recycle gas compression and coal
handling/milling together draw 84.49 MW. Round to 0.20 kWh/kg and apply
to 225 t/h for 45 MW (ASSUMED transfer across plant scales and coal
types). ASU power belongs to purchased oxygen. Minor drives, cooling
and additional finishing power remain OPEN. Assume converter and hot
gas recovery cover internal steam including refining. Neither the heat
balance nor the availability of heat at each required temperature has
been demonstrated. No credit for surplus heat.

## D-005 · Inventory and benchmarks

Generic gate-to-gate screening basis, 2026 inventory vintage ASSUMED to
match the library background. The Atlas links oxygen by mass to asu-1
and delivered feed to hard-coal since hard-coal-preparation-1 lacks a
dataset. Use demineralised water and generic wastewater treatment as
mass proxies. Assume vitrified slag is inert pending leach tests.
S10 leaves under cut-off for sulfur-recovery-1 on a pure H2S basis.
External Claus conversion and sulfur credit are outside this dataset.

[NETL Coal to Methanol v1, 2015, pp. 4–5](https://www.osti.gov/servlets/purl/1509352)
gives single points derived from the 2014 study. Both comparisons are
outside, below those points. Wet feed is 1.151 versus 1.72 kg/kg.
The screening coal contains about 67% carbon as delivered versus 50%
for NETL (2014 p. 8). Direct CO2 is 1.447 versus 1.70 kg/kg.
The assumed gas yield and perfect recovery retain 48.7% of input carbon
in methanol. The comparison also changes the power boundary (NETL p. 18
includes gas-fired generation) and product quality. These differences
preclude treating the comparison as validation.

[IEA, The Future of Petrochemicals (2018)](https://www.iea.org/files/bee4ef3a-8876-4566-98cf-7a130c013805/The_Future_of_Petrochemicals.pdf),
pp. 33 and 50, discusses Chinese coal economics and reports nearly
fivefold CO2 intensity relative to gas-based methanol. That comparison
cannot be made directly against methanol-1, which omits reforming.
The share on p. 70 describes MTO demand. The production mixes in
[markets/methanol.yaml](../../markets/methanol.yaml) assign methanol-coal-1
shares of 0.838662 (CN), 0.35 (GLO) and 1.0 (ZA). The global share
includes minor routes that the source does not quantify separately.

**OPEN** on 2027-01-01.
[IPCC 2006 Vol. 3 Ch. 3](https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/3_Volume3/V3_3_Ch3_Chemical_Industry.pdf)
returned HTTP 403. No IPCC route factor used.
