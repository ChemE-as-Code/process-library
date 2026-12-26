# Expandable beads | proposed basis for #1480

## Evidence and route selection

Reviewed excerpts of the European Commission's August 2007
[Production of Polymers BREF](https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/pol_bref_0807.pdf)
on 2026-12-26. Section 4.2.1 (pp. 72–74) gives the heat of styrene addition.
Section 4.2.4 (pp. 81–82, Tables 4.8–9) supports batch aqueous suspension,
a pressure range of 1–2 MPa, temperatures within 65–140 °C and conversion
above 99%. Tables 4.14–15 (pp. 88–89) provide consumption comparisons and
identify release points. Only individual facts are used. No redistribution
of reference material is implied.

Ullmann's Foamed Plastics, DOI 10.1002/14356007.a11_435.pub2, §§2.2
(pp. 4–6) and 4.1.2.1 (pp. 19–21), was reported read in the issue.
Neither that edition nor Polystyrene and Styrene Copolymers, DOI
10.1002/14356007.a21_615.pub2 (pages unresolved), was accessed here.
No licensed inputs. Obtain open experimental evidence before selecting a formulation.

Coverage rank 54 and #467 address bulk GPPS. Adding pentane in the suspension
vessel gives a separate mixture and avoids a second impregnation vessel for
purchased PS. Melt impregnation would require pressurised extrusion and
underwater cutting. Neither route is represented. The broader #1006 foam
scope, steam pre-expansion, ageing, moulding, packaging, transport and
customer emissions are outside the gate. No graphite or flame retardant.
The generic site can share styrene supply, steam, electricity, cooling,
VOC oxidation and water treatment with other trains.

## Batch balance

Under ADR 0035 we assume one dedicated train because the single EPS grade
occupies all 8,000 operating hours at the planned cycle time. Product
changeovers and shared production equipment are out of scope.

All following design choices and splits are ASSUMED. One 8 h cycle repeated
1,000 times in 8,000 operating hours gives 8 t saleable per batch, 1 t/h
average. Multiply every hourly rate by eight for one batch. Finishing is
buffered and assumed to clear each charge before the next discharge.
Storage residence and buffer sizes remain open.

Pure equivalents at 298.15 K and 101.325 kPa represent supplied liquids
(styrene from styrene-1 ignoring inhibition and impurities, water, isopentane,
peroxide) and solid polyvinyl alcohol (PVA). These are accounting reference
states throughout, including for vents. Actual hydrocarbon storage pressure
and vapour handling require design. Component masses use rounded atomic
weights C 12.011, H 1.008 and O 15.999 with polymer repeat formulas.

Per tonne shipped, disperse 944 kg styrene in 1,000 kg water (1.059 kg/kg)
with 2 kg PVA and 1 kg di-tert-butyl peroxide equivalent. The peroxide is a
mass proxy for initiator fragments retained in the resin. Di-tert-butyl
peroxide alone decomposes too slowly at 95 °C to carry the first stage.
The initiator system and decomposition products remain unresolved.
All reactive feed is initially charged. Allow one hour to charge, three at
95 °C, three for physical impregnation with 66 kg isopentane and completion
at 125 °C, then one to cool and discharge. Nominal reacting pressure 1.5 MPa
absolute. No catalyst, recycle or side reactions modelled. Addition of n C8H8
to (C8H8)n gives 943.5 kg repeat units at 99.947% single-pass and overall
conversion, unit selectivity. No molecular weight prediction.

* R-101 loses 1 kg pentane to vent collection. X-101 combines centrifugation
  and drying with condensate returned to effluent. It removes 3 kg pentane
  and sends 1,001 kg raw wastewater (about 1 m³ including 1 kg PVA) to treatment.
  COD, fines and dissolved organics need measurement. BREF treated loads
  cannot establish raw water quality.
* X-102 rejects 7 kg polymer with 1 kg pentane to incineration. Pool saleable
  cuts and add 1 kg dry PVA as a coating proxy. Verify size distribution,
  coating chemistry and expansion performance. T-101 loses another 1 kg
  pentane. All three vents are gross loads to oxidation. Capture efficiency,
  fugitive losses and stack emissions remain unknown.
* Shipped solid beads contain 936.5 kg polymer, 60 kg pentane, 0.5 kg styrene,
  1 kg initiator residue and 2 kg PVA. The 0.944 t/t styrene and 0.066 t/t
  pentane lie between European average and maximum in Table 4.14. These
  figures informed the scenario and cannot independently validate it.

## Water balance limitation

The flowsheet and LCI include only suspension water (1.0 t per tonne of
EPS) and about 1.0 t of raw wastewater. Both omit the bead wash after
centrifugation described in POL BREF §4.2.4.1. Table 4.14 reports European
averages of 2.1 t process water and 6 t wastewater per tonne of EPS, with
5 t wastewater for the best 50 %. The model therefore understates water
use and effluent relative to those benchmarks. The table does not isolate
the wash contribution.

## Thermal and inventory limitations

At 710 kJ/kg converted, 7,548 kg polymer releases 5.36 GJ/batch or 248 kW
averaged over six reacting hours. ASSUMED jacket and coils with 40 m²,
300 W/(m² K) and 30 K effective driving force remove 360 kW. A peak twice
the mean would exceed that by 136 kW. No evidence of adequate peak cooling.
The pinned cheme process reactor-hazards command returned unknown adiabatic
rise, accumulation and MTSR for R101 because screening requires a single
inlet. Calorimetry, agitation and cooling failure, relief, inerting, flammable
vapour and dust controls, peroxide compatibility and materials review are
prerequisites to further design. Stainless wetted parts are only a candidate.

Electricity is an ASSUMED 80 kWh/t across agitation and finishing, booked
at R101. Heat-up steam, drying duty, cooling circulation, nitrogen, cleaning,
fuel and treatment energy are gaps. Conversion heat alone corresponds to
186 kWh/t cooling if entirely rejected. No energy closure or footprint claim.
Initiator, PVA, blowing agent and treatment backgrounds need verification.
Test NRTL for water and organic liquids against measured LLE/VLE and add
polymer sorption data for pentane retention. Radical kinetics, heat transfer,
gel effects and storage diffusion are absent.
