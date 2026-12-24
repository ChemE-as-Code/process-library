# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Values
are in `process/flowsheet.yaml` (design case) and `scripts/balance.py`; this file keeps the
reasons. Every value marked ASSUMED is an engineering choice of this concept study.

Library issue ChemE-as-Code/process-library#1567.

## Sources and read status

| Id | Source | Read | Used for |
|---|---|---|---|
| SRC-1 | JRC (2015), BAT Reference Document for the Production of Pulp, Paper and Board, section 3.1.12.1, p. 207 to 209, Tables 3.1 and 3.2, and p. 214, Table 3.3 (doi:10.2791/370629; read as the archived PDF of the EIPPCB site, 2026-12-23) | those pages | chlorate, methanol, acid, steam and power per t of ClO2; salt made; which processes make no chlorine |
| SRC-2 | US 4,081,520 A (single-vessel methanol process) | full text | generator conditions of run 3: 74 °C, 135 mmHg, 9.3 N, 1.1 M chlorate |
| SRC-3 | US 4,473,540 A (14 t/d generator) | full text | feed strengths, gas cooling to 30 °C, absorption water 10 °C, efficiency 98 to above 99 % |
| SRC-4 | US 4,465,658 A (15 t/d generator) | full text | efficiency about 96 %, chlorine in the solution, 90 mmHg partial pressure limit |
| SRC-5 | US 4,770,868 A | full text | reaction equations, methanol lost, CO2 to formic acid ratio, salt and chlorine made |
| SRC-6 | US 6,436,345 B1 | the passage on hazards | 76 mmHg decomposition limit |
| SRC-7 | Nouryon, "Chlorine dioxide technologies" brochure and SVP fact sheet (vendor, public web pages, read 2026-12-23) | full | cross-check of the consumptions; titanium generator |
| SRC-8 | Sander (2023), Compilation of Henry's law constants, doi:10.5194/acp-23-10901-2023, ClO2 entry of henrys-law.org (Burkholder et al. 2019) | the entry | solubility of ClO2 |
| SRC-9 | `chemicals` 1.5.2 and `thermo` 0.6.1 packages | - | formation enthalpies, water vapour pressure and latent heat |
| - | Ullmann's Encyclopedia, Chlorine Oxides and Chlorine Oxygen Acids, doi:10.1002/14356007.a06_483.pub3 | named by the issue as a pointer | no number of it is used here |

## D-001 Route and boundary: methanol, vacuum, sesquisulfate (2026-12-23)

**Decision.** The large pulp-mill generator that reduces sodium chlorate with methanol in
sulfuric acid under vacuum and crystallises sodium sesquisulfate, Na3H(SO4)2, in the same vessel.
The boundary runs from the delivered chlorate, methanol and acid to the ClO2 water at the pump
and the salt cake at the filter.

**Reason.** It closes the chlorine dioxide feed of `kraft-pulp-1`, whose dataset names this route.
SRC-1 lists it among the processes for new plants that make almost no chlorine by-product, and the
open patents give generator conditions and measured by-products.

**Not covered.** The metathesis (salt cake wash) that returns acid and leaves neutral sodium
sulfate; hydrogen peroxide as reductant (vacuum or atmospheric); sulfur dioxide as reductant;
chloride or hydrochloric acid routes, with the integrated chlor-alkali and chlorate complex;
small chlorite-based units for water treatment; sodium chlorite as a product. Each would be an
entry of its own.

## D-002 Capacity and product (2026-12-23)

**Decision.** 10 t/d ClO2 (416.7 kg/h, 3.5 kt/a in 8400 h), delivered as 41.7 t/h of water with
10 g ClO2 per kg.

**Reason.** This is the ClO2 water `kraft-pulp-1` takes: 1000 ADt/d of bleached pulp at
10 kg ClO2/ADt (its D-008, stream S14). The scale is near the 14 and 15 t/d generators of SRC-3
and SRC-4, whose solution also held about 10 g/L.

## D-003 Feeds (2026-12-23)

- **Chlorate**: crystal with 99.6 wt% NaClO3 and 0.28 wt% NaCl, the product of
  `sodium-chlorate-1` rounded. Dissolved to 42 wt% (about 5.2 M; SRC-3 gives 5 to 7 M).
- **Methanol**: the product of `methanol-1`, counted as pure and diluted in line to 50 wt% (SRC-3).
- **Acid**: 98.5 wt%, the product of `sulfuric-acid-1`. The patents feed 93 wt%; the stronger acid
  brings less water and changes nothing else in this balance. ASSUMED acceptable at the injection
  point.

## D-004 Chlorate efficiency, acid and salt (2026-12-23)

**Decision.** 1.65 kg NaClO3 per kg ClO2 (SRC-1), 4.6 % above the stoichiometric 1.578: a chlorate
efficiency of 95.6 %. SRC-4 observed about 96 %, SRC-3 98 to above 99 %; the lower value is taken.

**The loss ends as chlorine.** The chlorate that is not turned into ClO2, apart from 0.07 wt% left
in the cake, is reduced to Cl2 (reaction CHLORINE), and the chloride impurity is oxidised to Cl2
(CHLORIDE). That makes 0.026 kg Cl2 per kg ClO2; SRC-5 measured 0.025 in its Example 1. This is an
independent check of the efficiency. SRC-1 rounds the by-product chlorine of this process to 0.

**Salt.** All sodium leaves as sesquisulfate: 1.36 kg per kg ClO2 against 1.35 in SRC-1 and SRC-5.
SRC-2, SRC-3 and SRC-5 identify the crystals as Na3H(SO4)2 near 9 N.

**Acid.** The stoichiometry and the free acid of the cake need 1.02 kg H2SO4 (100 %) per kg ClO2;
SRC-1 and SRC-7 give 1.

**Mother-liquor recycle.** The slurry to F-201 holds 20 wt% crystals; the filtrate and the wash go
back to R-201 (6.0 kg per kg ClO2). `scripts/balance.py` treats this stream as a tear. The
liquor's composition is specified, so the substitution closes in two passes (residual 0). The real
content of the check is that chlorate, acid and salt then close over R-201 with the feeds of this
design; the script tests this and the Na, Cl, S, C, H and O balances on each run.

ASSUMED: liquor density 1550 kg/m3, 10 wt% dissolved salt, slurry solids, 0.10 kg liquid per kg
dry cake, 0.5 kg wash water per kg dry cake, 90 % displacement.

## D-005 Methanol and its oxidation products (2026-12-23)

**Decision.** 0.17 kg methanol per kg ClO2 (SRC-1; SRC-7 gives 0.18). It is oxidised to formic acid
and CO2 only, with 0.32 mol CO2 per mol of formic acid. The rest leaves unreacted with the gas.

**Result.** 0.129 kg is oxidised and 0.041 kg (24 %) passes through. SRC-5 measured 0.047 kg of
unreacted methanol. The two agree although the model's value follows from the electron balance of
the chlorate and the CO2 ratio alone. Per kg ClO2 the product then carries 0.14 kg of formic acid
and 0.04 kg of methanol to the bleach plant.

**Assumptions and doubts.**
- SRC-5 does not state the basis of its CO2 ratio; molar is ASSUMED. Read by mass, it would be
  0.33 molar, so the choice hardly matters.
- SRC-5 calls its methanol loss 37 % of a feed of 0.17 g/g. 0.047 of 0.17 is 28 %. Its volumetric
  feed rate would give 0.13 g/g and 37 %, but the methanol left would then be too little to reduce
  the chlorate. 0.17 is therefore used.
- Formaldehyde is left out. SRC-5 writes a reaction to it but gives no amount.
- All methanol and formic acid of the gas end in the product (ASSUMED); none in the vent.

## D-006 Gas line: partial pressure, absorption and vent (2026-12-23)

**Limit.** ClO2 gas decomposes explosively above a partial pressure of 76 mmHg (10.1 kPa) by
SRC-6; SRC-4 keeps it below 90 mmHg (12 kPa). The lower value is the design limit.

| Place | ClO2 partial pressure, kPa |
|---|---|
| Generator R-201 (18 kPa(a), 74 °C) | 1.30 |
| Behind the gas cooler E-301 (16.5 kPa(a), 30 °C) | 8.50 |
| Vacuum pump discharge (105 kPa(a)) | 1.17 |
| Equilibrium over the product (10 g/kg, 7.6 °C) | 7.17 |
| Limit | 10.13 |

**Decision.** An air bleed of 0.15 kg per kg ClO2 into R-201 sets 8.5 kPa behind E-301, the highest
point of the line. The window is narrow from both sides: below 7.2 kPa the gas could not make
10 g/kg water, above 10.1 kPa it is unstable. This is why the absorption water is chilled to 5 °C
(SRC-3: preferably 3 to 10 °C). The margin to the limit is 16 %, so the ratio of air to ClO2 and
the outlet temperature of E-301 need trips (`safety/hazards.md`). The value ignores the ClO2
dissolved in E-301's condensate and counts all methanol and formic acid as condensed; both make it
high.

**Absorber.** 99.5 % of the ClO2 and 90 % of the chlorine are taken up (ASSUMED); the ClO2 needs
about five equilibrium stages with the solubility of SRC-8. The vacuum comes from a liquid-ring
pump (ASSUMED; steam ejectors are the common alternative). The tail gas is washed at about
atmospheric pressure with a tenth of the chilled water, which then goes to C-301.

**Vent.** 0.10 g ClO2 and 0.29 g Cl2 per kg ClO2, from ASSUMED scrubber recoveries (98 and 90 %).
A caustic polishing scrubber is not modelled (I-03).

## D-007 Energy (2026-12-23)

**Decision.** Temperatures and duties come from `scripts/balance.py`: formation enthalpies of SRC-9
over the envelope of R-201 and F-201, with 3 % heat loss ASSUMED. The reaction supplies part of the
heat: the evaporation takes 871 kW, the reboiler gives 750 kW.

**Not from a source read:** the heat of solution of sodium chlorate (21.7 kJ/mol) and the liquor's
heat capacity; the sesquisulfate's enthalpy is taken as that of its two simple salts. All ASSUMED.

| Per kg ClO2 | Model | SRC-1 | Reason for the difference |
|---|---|---|---|
| Sodium chlorate, kg | 1.65 | 1.65 | taken from it |
| Methanol, kg | 0.17 | 0.17 | taken from it |
| Sulfuric acid (100 %), kg | 1.02 | 1 | stoichiometry, free acid in the cake |
| Sesquisulfate, kg | 1.36 | 1.35 | rounding |
| Steam, kg | 3.34 | 4.2 | the model counts only the reboiler and the dissolving tank; ejector steam, more wash water and dilution are likely, but SRC-1 does not say what its figure holds |
| Power, kWh | 0.090 | 0.130 | no chiller in the model's figure; the drives are a lump of 20 kW |

Cold for the absorption water is 1.11 kWh per kg ClO2, cooling water takes 2.24 kWh.

No simulator was run: neither DWSIM nor Aspen Plus. The liquor is an electrolyte outside their
routes in core, and the flowsheet has no other separation worth a simulation.

## D-008 LCA: functional unit, salt cake, links (2026-12-23)

**Decision.** The functional unit is 1 kg of ClO2 water (10 g/kg). All burdens go to it.

**Salt cake: a cut-off, not a co-product.** The cake (0.0149 kg per kg of water) goes to the mill's
chemical recovery as sodium and sulfur make-up. It leaves the system at the point of material
recovery without burden and without credit (`docs/system-model.md` section 3, ADR 0054). It is not
made a co-product because the mill cannot always use it: SRC-1 notes that sodium or sulfur above
the make-up need has to be purged. An allocation would then give burden to a residue. The choice
puts the higher burden on the ClO2.

**Links.** Chlorate to `sodium-chlorate-1`, methanol to `methanol-1`, acid to `sulfuric-acid-1`,
each kg for kg because the feed streams have the producer's strength (D-003). Steam as heat, ice
water to the 1 °C level of the shared chilled-water entry, the process water to the shared
`water` entry: deionised, so conservative, as `kraft-pulp-1` does.

**Against the shared proxy.** `chlorine-dioxide-solution-1` of `lci/mappings.yaml` counts 1.58 kg
chlorate and 0.3 kg methanol per kg ClO2, both ASSUMED there.
- Chlorate is 4.9 % higher here (1.657 kg of crystal): the proxy takes complete conversion.
- Methanol is 43 % lower here: the proxy doubled a stoichiometric 0.15 with no source.
- The proxy counts no acid, steam, cold, power or water.

`kraft-pulp-1` now links this entry instead. The proxy stays in the shared file and has no
consumer left; removing it is a follow-up in its own change (I-05).

## D-009 Materials and storage (2026-12-23)

Titanium for the generator, its loop and the wet ClO2 gas line (SRC-7 names an all-titanium
generator). The storage tanks for ClO2 water, chlorate and methanol belong to the mill and are
outside the boundary; so are their vents.

## D-010 Plot plan (2026-12-23)

A notional 60 m x 44 m plot inside the mill (`layout/site-plan.yaml`): chlorate dissolving and
methanol dilution in separate areas on either side of the pipe rack, because chlorate with organic
matter can burn or explode; the generator and filter in one area, the gas line and
the vacuum pump in another, with roads on all four sides. The plot, positions, separations and
the outline dimensions in the equipment list are all ASSUMED: they show an arrangement and size
nothing. No 3D model is built.

## Limits

- **L-1.** No electrolyte model. The generator's pressure and temperature are a measured pair of
  SRC-2, not a calculated boiling point; the salt's solubility is not checked.
- **L-2.** No kinetics: the generator is not sized.
- **L-3.** Recoveries of the absorber and scrubber are ASSUMED, so the vent's ClO2 and Cl2 are
  indicative.
- **L-4.** The product also carries 0.26 g/kg of chlorine, 1.4 g/kg of formic acid and 0.4 g/kg
  of methanol. `kraft-pulp-1` counts its ClO2 water as pure solution and does not see them.

## Open items

- **I-01.** Review of the brief and the entry by a person.
- **I-02.** An open source for the steam breakdown and for the liquor's density and composition.
- **I-03.** Caustic polishing of the vent and a sourced emission value.
- **I-04.** Variants: metathesis with acid return, hydrogen peroxide as reductant.
- **I-05.** Remove or re-base the shared proxy `chlorine-dioxide-solution-1`.
- **I-06.** ClO2 water storage, its vent and the decomposition loss in storage.
