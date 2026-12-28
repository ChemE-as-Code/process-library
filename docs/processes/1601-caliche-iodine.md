# Iodine from Chilean caliche (#1601)

Defined brief for #306 and #174. Candidate only, no process ID, calculation
maturity unassessed, awaiting review. No plant design or inventory is approved.

## Product and boundary decision

Model **aqueous iodate liquor to solid iodine prills at the packing inlet**
in northern Chile. Normalize to one metric tonne of contained I₂. At an
as-shipped I₂ mass fraction x this requires 1/x tonnes of prills. Leave assay,
moisture, salt limits, particle size, annual capacity and uptime open pending
a customer specification and a matched plant case.

[Coverage](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) lists iodine from brine. The
[#145 design record](https://github.com/ChemE-as-Code/process-library/blob/main/processes/iodine-1/DESIGN.md) starts with iodide,
oxidizes it with chlorine and uses air stripping and SO₂ absorption.
Here iodine enters as iodate and needs reduction. Reuse the brine design's
melting, cooling and vent accounting concepts. Its flake specification,
brine reinjection and stripping duties do not transfer. #149 consumes iodine
for HI. Coordinate nitrate interfaces with #1538 and #609 before any child
issue. This overlap check uses the repository and supplied issue links only.

- **Selected liquor boundary.** Take a measured draw from the leach or
  circulating nitrate liquor. Calcium iodate Ca(IO₃)₂ in the ore supplies
  dissolved iodate. Confirm the draw point relative to nitrate crystallization.
  Return depleted liquor to the host circuit with water, residual iodine,
  nitrate, sodium, sulfate and acidity accounted for. Track any purge separately.
  No nitrate product leaves this module. Retain the upstream liquor supply
  and return treatment as unresolved burdens for any cradle-to-gate study.
- **Integrated alternative.** Include ore preparation, heap irrigation,
  drainage and washing, spent ore, evaporation, nitrate salt recovery,
  mother-liquor recycle and purge. A refrigerated vat-leach/crystallization
  circuit would require its own heat and salt balances. Close sulfate buildup,
  double-salt precipitation and water losses across the loop. Report iodine
  and nitrate outputs jointly until site data support subdivision or allocation.
  Pampa Blanca even treats iodine as the primary output (§14), so a universal
  by-product credit would be unjustified.

## Proposed chemistry and operations

Split homogeneous liquor. Reduce one branch with aqueous NaHSO₃, then mix
with the bypass under acidic conditions (H₂SO₄ trim). Independent ionic
balances, with sulfate written fully dissociated for bookkeeping, give

    IO₃⁻ + 3 HSO₃⁻ → I⁻ + 3 SO₄²⁻ + 3 H⁺
    IO₃⁻ + 5 I⁻ + 6 H⁺ → 3 I₂ + 3 H₂O

Five reductions per recombination require **5/6 of incoming iodate** in the
reducer at complete conversion with no initial iodide or side reactions.
The remaining 1/6 supplies oxidant. Six iodates consume fifteen bisulfites
and yield three I₂, fifteen sulfates, nine net protons and three waters.
Thus gross acid demand in the second reaction cannot set fresh acid use.
Measure alkalinity, pH and sulfate/bisulfate speciation. Include Na₂SO₄
equivalents and residual sulfuric acid in the return without counting their
ions twice. Check calcium sulfate scaling, sulfite oxidation by air and
over-reduction of I₂ to iodide. No catalyst is specified.

Test stirred aqueous reduction and precipitation, filtration and cake washing,
steam melting, aqueous phase removal, then cooling and prilling. Route
filtrate and washes to measured recovery or return streams. Quantify dissolved
I₂ and I₃⁻, entrainment, melt residues and vapour losses before fixing recycle.
Direct filtration depends on exceeding iodine solubility and forming filterable
solids. Compare solvent extraction with stripping or air blowing with capture
for dilute liquor before choosing equipment. SQM reports solvent extraction
at Nueva Victoria and Pedro de Valdivia and blowing at Iris [2].

## Open benchmarks and limits

[1] [SQM, Pampa Blanca Technical Report Summary 2024, SEC exhibit 96.3](https://www.sec.gov/Archives/edgar/data/909037/000090903725000015/exhibit963-technicalreport.htm).
Read selected sections in public HTML. These are planning cases.

- §13.5, p. 112, Table 13-6, 2025–2040 mine plan. Ore averages 392 mg I/kg caliche
  and 5.4 mass % nitrates. Fresh liquor averages 0.60 g I/L (elemental
  equivalent). The plan recovers 74% of ore iodine to liquor and 69% to
  finished product overall. Their ratio suggests about 93% downstream
  recovery for that plan alone. For concentration C in kg I/m³ and measured
  liquor-to-product recovery R, feed volume is 1000/(C R) m³ per tonne
  contained I₂. Do not apply heap losses again.
- §14, Table 14-4 discussion. Planned leaching water use reaches
  0.47 m³/t caliche upstream. Table 14-12 gives 4070 t/year sulfuric
  acid for the iodide plant in the 2000-ton prill case. Its kerosene
  solvent and alternative sulfur or liquid SO₂ supplies make this an
  unsuitable direct bisulfite dosing basis.

[2] [SQM 2025 Form 20-F](https://www.sec.gov/Archives/edgar/data/909037/000090903726000023/sqm-20251231.htm),
Item 4, production discussion under *Iodine and Iodine Derivatives*.
Public HTML production passage reviewed for route comparison only.
Use attributed facts only from both filings. No redistribution rights assumed.

Ullmann pointers from #1601 and its nitrate comment, read status reported
by contributors only, no independent full-text access here. Citation and
scope only, no design values or reproduced material.

- [Iodine and Iodine Compounds, pub2](https://doi.org/10.1002/14356007.a14_381.pub2),
  §§4–6, pp. 3–5 (occurrence, chemistry, finishing and grades), §8, p. 8 (producers).
- [Nitrates and Nitrites, original edition](https://doi.org/10.1002/14356007.a17_265),
  §1.3.1, pp. 150–153 (liquor circulation and nitrate separation).

## Next deliverable

Prepare a block flow diagram with a stream register and a precipitation
feasibility decision. Obtain a common sampling basis for flow, density,
temperature, pressure, pH, suspended solids, water, IO₃⁻, I⁻, Na⁺, Ca²⁺,
Mg²⁺, K⁺, NO₃⁻, Cl⁻ and sulfate. Screen an electrolyte activity model
(Pitzer) against measured salt and iodine solubilities. Seek iodine partition
and vapour data, reaction rates, residence times, conversion, selectivity
and filter tests. No validated parameters or operating windows are available
for this case.

Meter steam, cooling, wash water, electricity for pumps and solids handling,
and any fuel per tonne contained I₂. Review acid corrosion, iodine and SO₂
containment, scrubbing and waste treatment before selecting materials.
Hold balanced PFD, inventory and 3D work pending evidence and human review.
