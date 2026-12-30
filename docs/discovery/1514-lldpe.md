# Linear low-density polyethylene by gas-phase and solution polymerisation

**Draft for [#1514](https://github.com/ChemE-as-Code/process-library/issues/1514)** under #306 and #174. P3, awaiting review.

Keep [lldpe-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lldpe-1)
as the reference for `polyethylene / lldpe-gas-phase` in `coverage.yaml`.
The Tier 2 concept already has a balanced flowsheet and preliminary inventory.
The outstanding decision is whether the evidence supports this grade and boundary.
No new entry or child issue is needed for the gas-phase case.

## Route choice and overlap

The reference makes film resin in one fluidised bed. Returning cooled gas
removes reaction heat and sustains fluidisation. In dry operation the gas
carries sensible heat. Condensing part of the recycle adds evaporation duty
in the bed, so changing the liquid fraction changes the circulation required.
Keep the compressor, cooler, phase split and liquid return explicit. Include
entrained fines and their return when checking the bed inventory.

The HDPE slurry loop in `polyethylene-1` (#614) provides precedents for nitrogen
purging, vent recovery and pelletising. Its solvent separation and reactor
conversion do not transfer. High-pressure `ldpe-1` uses radical chemistry.
HDPE campaigns on the gas bed, multiple reactors, alternative catalysts
(chromium or single-site) and switching to 1-butene or 1-octene all require
separate grade assumptions.

**Solution alternative.** Dissolve the growing polymer in a hot hydrocarbon
solvent, heat and depressurise the effluent, condense and purify the vapour
for recycle, and devolatilise the melt before pelletising. Small liquid and
gas purges remove excess solvent and inerts [1, §3.2.4.1].

| | Gas-phase bed | Solution |
|---|---|---|
| Reactor temperature [1, Table 3.7] | 80–105 °C | above 100 °C |
| Reactor pressure [1, Table 3.7] | 0.7–2 MPa | 2–20 MPa (the text of §3.2.4.1 says 3–20) |
| Residence time [1, Table 3.7] | 1–3 h | 5–30 min |
| Polymer in the reactor [1, Table 3.7] | solid granules | 10–30 wt%, dissolved in C6–C9 solvent |
| Heat removal [1, §3.2.1.2] | cycle gas, optionally partly condensed | adiabatic, or external coolers |
| Comonomer fit [1, §3.2.1.2] | 1-butene preferred, 1-hexene workable | 1-octene preferred, 1-hexene workable |
| Main energy burden | gas circulation, melting granules | evaporating and condensing solvent |

Calculated from the polymer content, each tonne of polymer leaves the solution
reactor with 90/10 = 9.0 t down to 70/30 = 2.3 t of solvent and unconverted
monomer. That ratio decides the solvent recovery duty. In return the polymer
arrives molten, so the extruder has no granules to melt. Solvent choice,
polymer solubility, viscosity, conversion per pass, flash conditions and
residual volatiles have no open source here yet. The BREF calls the detailed
operating conditions proprietary.

**Decision proposed:** keep the solution process as a future variant. A Tier 2
model needs those missing values first. Review its solvent recovery equipment
with EPDM (#1118). Keep plastomers outside the comparison. The gas-phase
coverage claim does not extend to this train.

## Reference case at the plant gate

Basis from [design decisions D-001 to D-010](https://github.com/ChemE-as-Code/process-library/blob/main/processes/lldpe-1/DESIGN.md),
`process/flowsheet.yaml` streams S1, S18 and S40, and `lca/inventory.csv`.
Use one tonne of solid pellets at the silos, before packaging or conversion
to film. The site is generic (GLO), next to a cracker. Upstream production
belongs to the background inventory. European benchmarks do not fix the site.

- **ASSUMED** 300 kt/a over 8000 h/a gives 37.5 t/h. Target 6 wt% incorporated
  hexene units and number-average molar mass near 32 kg/mol. Pellet exit
  conditions are **ASSUMED** 308.15 K and 101.325 kPa absolute. Density,
  melt index and acceptable residual hydrocarbons remain open.
- Calculated fresh feeds are about 949 kg/t of ethylene stream and 61 kg/t
  of 1-hexene. S1 from `ethylene-1` contains 99.95 mol% ethylene and the
  balance ethane at 1900 kPa absolute, **ASSUMED** warmed to 293.15 K as gas.
  S18 from `linear-alpha-olefins-1` product C6 (#1131) is **ASSUMED** pure
  liquid at 298.15 K and 300 kPa absolute. Check the supplier's 99.6 mol%
  purity and impurity buildup before closing the purge specification.
- Hydrogen controls chain length. Nitrogen supplies the loop and purge bin.
  The loop uses isopentane (C5H12). Only the upstream burden uses isobutane
  as a proxy. Supported Ziegler–Natta catalyst, triethylaluminium (#1432)
  and additives enter the inventory separately. The aggregate inorganic
  input used for catalyst is a proxy. Its 2.9 kg/t would imply only about
  345 kg of polymer per kg of catalyst, so do not read it as a productivity.
- Discharge granules to degassing and nitrogen stripping. Compress and
  recover hydrocarbons for return, send tail gas to flare, extrude,
  pelletise under water and air-sweep the silos. Track polymer waste,
  water losses and air emissions separately. No saleable coproduct is expected.

## What the balance establishes

For a hydrogen-terminated chain the net bookkeeping is
`n C2H4 + m C6H12 + H2 → C(2n+6m)H(4n+12m+2)`.
Ethylene hydrogenation consumes `C2H4 + H2 → C2H6`.
D-004 uses **ASSUMED** per-pass conversions of 10% for ethylene addition,
3.9% for hexene addition and 0.005% for ethylene hydrogenation.
Recycle explains why low conversion per pass can coexist with high fresh
feed utilisation. With 6 wt% hexene units, about 940/949 = 99% of the ethylene
feed and 60/61 = 98–99% of the hexene feed end up in pellets. These follow from
the assumed splits and are not plant evidence. At 37.5 t/h, the residence times
in [1, Table 3.7] imply a bed inventory of roughly 38–113 t, which `lldpe-1` does
not yet size. Incorporation kinetics and catalyst lifetime remain open.

At the **ASSUMED** 358 K and 2000 kPa absolute bed point, the DWSIM
Peng–Robinson loop predicts about 17 wt% liquid after cooling to 318 K.
The separate bed balance reports a 0.8% heat residual. Check mixture
dew points and enthalpies against open VLE data and test bubble-to-emulsion
exchange, fines carryover and particle sticking before specifying an operating
window. Materials selection, loss of cooling, loss of fluidisation, flammable
vents and cocatalyst handling need engineering review.

### Finding: vented hydrocarbons exceed the best-plant level

`lca/inventory.csv` releases 494 g hexene, 209 g isopentane, 124 g ethylene and
20 g ethane per tonne, **847 g/t** in total before any fugitive losses. The BAT
level is 200–500 g/t for new plants and 500–700 g/t for existing ones, and the
1999 European average was 730 g/t [1, Tables 13.5 and 3.13]. D-011 leaves VOC
uncompared because fugitives are not modelled, but the vents alone already
exceed the BAT level.

About 675 g/t, or 80%, leaves with the silo air (stream S41). It comes from the
**ASSUMED** purge-bin split in D-006, which leaves 5% of the hexene and 2% of the
isopentane in the powder. The BREF also links hexene and condensing agents to
higher residual hydrocarbons in the polymer [1, p. 214]. Source the desorption
behaviour, or treat the silo air, before using this result.

**Next deliverable: reconcile the existing inventory per tonne.**
Use [the LLDPE benchmark bindings](https://github.com/ChemE-as-Code/process-library/blob/main/benchmarks/polyolefins.yaml)
to report each adjustment separately.

- Compare calculated monomer use of 1010 kg/t with the POL BREF BAT level
  of 1015 kg/t. Quantify fugitives, off-grade resin and grade transitions.
- Revisit the purge-bin split, nitrogen rate and silo air treatment, then bind
  the VOC total to `lldpe-voc-air`. Add an estimate for fugitives.
- Compare drive electricity of 248 kWh/t with the eco-profile's 362 kWh/t.
  Account for site power and refrigeration and report cooling water, steam
  and fuel separately. Missing duties remain unknown. Total direct energy
  is a different metric: BAT is 2.08 GJ/t (578 kWh/t) for new plants
  [1, Table 13.5].

## Simulation basis status

| Item asked for in #1514 | Status | Where, or what is missing |
|---|---|---|
| Feeds, products, basis | Defined, grade ASSUMED | `process/design-basis.yaml`; density and melt index open |
| Reactions, conversion, catalyst | Balanced, conversions ASSUMED | `process/reactions.yaml`; kinetics and productivity open |
| Reactor window | Sourced [1, Table 3.7] | bed size, fluidisation velocity and fines open |
| Separation and recycles | Modelled, splits partly ASSUMED | `process/flowsheet.yaml`; purge-bin desorption open |
| Utilities and energy | Partial | 248 kWh/t electricity; steam, refrigeration and site utilities open |
| Property model | Peng–Robinson, default parameters | polymer sorption and mixture dew points open |
| Wastes and emissions | Partial | VOC finding above; fugitives and flare NOx open |
| Materials, hazards | Not assessed | needs engineering review |
| Solution variant | Window only | conversion, flash train and energy open |

Return the reconciled scope, remaining gaps and grade evidence for human
acceptance and Project updates. Review remains open. No progression to 3D.

## Evidence and reuse

1. European Commission, *Reference Document on Best Available Techniques in the
   Production of Polymers* (POL BREF), [text dated October 2006, INERIS copy](https://aida.ineris.fr/sites/aida/files/documents-bref/pol_bref_1006.pdf),
   §§3.2.1.2 and 3.2.4 (pp. 37–38, 50–51), Table 3.13 (p. 65), p. 214 on residual
   hydrocarbons and Table 13.5 (p. 261). Read for this brief. The
   [edition adopted in August 2007](https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/pol_bref_0807.pdf)
   is the one `lldpe-1` cites. Its server was unavailable on 2026-12-30, so the
   two were not compared. Public document, individual facts only.
2. [Plastics Europe polyolefins eco-profile, January 2026](https://plasticseurope.org/wp-content/uploads/2026/03/PE-and-PP.zip),
   Table 5 (2011 inventory). Taken from the `lldpe-1` source register and the
   benchmark file, not reopened here.
3. Condensed-mode patents US 4,543,399 A and US 5,352,749 A. Taken from the
   `lldpe-1` source register (SRC-3, SRC-4), not reopened here.
4. Licensed Ullmann chapters, read by the issue contributor only for this brief.
   [Polyethylene, pub3](https://doi.org/10.1002/14356007.a21_487.pub3),
   §§3.3 and 4.2–4.3 pp. 17–26, §§5.2.2–5.2.4 pp. 31–35 and §6.4 p. 40
   locate catalyst and route alternatives.
   [Fluidized-Bed Reactors, pub2](https://doi.org/10.1002/14356007.b04_239.pub2),
   §§2–5 pp. 322–343, §8.2 p. 347 and §9.2.1 pp. 355–356
   locate hydrodynamics and two-phase balances. Citation pointers only.

   Use original summaries and attributed facts from public sources. Exclude
   third-party text, tables, graphics and licensed design data.
