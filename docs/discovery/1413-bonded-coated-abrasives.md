# Bonded and coated abrasives: vitrified grinding wheels

For [#1413](https://github.com/ChemE-as-Code/process-library/issues/1413), start with a pressed wheel. Its fired structure gives a direct check on grain and bond demand. A coated line would need a separate basis in area and coating weight.

**Proposed brief, unreviewed.** No process ID reserved. Calculation maturity and acceptance remain unassessed. All case inputs below are **ASSUMED**. Calculated quantities illustrate closure only.

## Where the wheel starts

The coverage register (`coverage.yaml`) has no matching wheel or coated line. [#768](768-manufactured-abrasives.md) supplies dry graded white fused alumina. Leave fusion, crushing, grit classification and off-size grain return there. Neither Bayer powder from `alumina-1` nor crude carbide from `silicon-carbide-1` can enter the mixer directly.

The related issue scopes cover other abrasive materials
([diamond](https://github.com/ChemE-as-Code/process-library/issues/778),
[boron carbide](746-boron-carbide.md) and
[boron nitride](https://github.com/ChemE-as-Code/process-library/issues/747))
and [refractories](https://github.com/ChemE-as-Code/process-library/issues/1154) for possible kiln lining and furniture.
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) and
[#306](https://github.com/ChemE-as-Code/process-library/issues/306) track coverage.

**ASSUMED US gate-to-gate basis** — one batch yielding 1,000 kg of dry, cooled, accepted straight wheel bodies, white Al₂O₃ grit F60, grade K, structure 6, vitrified bond V. Grade and structure are targets. Verify grain retention and the supplier's structure scale against test pieces. Dimensions, bore tolerance, rated speed, wheels per batch and annual capacity are **OPEN**. Count bushing and packing operations within the gate but track purchased inserts and packaging separately from body mass. Their quantities are **OPEN**. Exclude input manufacture, machine assembly, grinding wear and disposal after use.

## Operations and variants

Use the EPA sequence cited below as a starting point for the following proposed line.

1. Meter grain, wet with aqueous starch and blend in dry ceramic bond. Fill a steel die uniformly, press hydraulically and demould. Check green mass and density before drying with hot air.
2. Fire dry blanks on refractory setters in a natural-gas-fired batch kiln in air near atmospheric pressure. **ASSUMED** cycle from 25 °C comprises 24 h heating including binder burnout, 4 h soaking at 1,250 °C to vitrify the bond and 20 h controlled cooling. Confirm the ramp, shrinkage and glass formation for the actual frit.
3. Check for cracks, true the faces and rim, finish the bore and fit the bushing where specified. Include guarded speed testing, sample strength tests, final dimensional and balance inspection, marking and packing. Test limits and sampling rules are **OPEN**. Wheel rupture, press injury, hot loads and respirable dust need separate review.
4. Extract dust at charging and finishing. Separate filter catch, truing debris and broken or off-size wheels from stack releases. Keep green scrap separate pending contamination checks. Credit no recycle or co-product.

**Variants only.** Resin wheels share mixing, pressing and inspection but require polymer cure and organic exhaust control. Metal wheels need metal powder consolidation and a bond-specific sintering atmosphere. For coated goods, unwind paper or cloth, apply maker adhesive, deposit grain, set the coat, add a sizer coat, cure, flex and convert to sheets or belts. For nonwovens, start with a fibre web, distribute resin and grit through it, cure and cut. Track edge trim and oven exhaust separately. Coating weights, cure utilities and emissions are **OPEN**.

## Calculated batch closure

**ASSUMED** fired volume fractions are 50% grain, 13% bond and 37% void. With solid densities of 3,900 and 2,500 kg/m³ respectively, each cubic metre contains 1,950 kg grain and 325 kg glass. This gives a 6:1 mass ratio. Allow **ASSUMED** finishing and rejection losses of 1/21 of gross fired mass combined. Thus 1,000 × 21/20 = 1,050 kg must leave the kiln.

| Charge | kg per batch | Basis |
| --- | ---: | --- |
| Graded grain | 900 | Calculated from fired mass ratio |
| Calcined clay | 30 | ASSUMED 20% of dry bond |
| Glass frit | 90 | ASSUMED 60% |
| Feldspar | 30 | ASSUMED 20% |
| Dry starch | 16.2 | ASSUMED temporary binder |
| Liquid water | 40 | ASSUMED mixing addition |

Assume no mineral ignition loss or handling loss in this check. Drying removes all free water, leaving 1,066.2 kg from 1,106.2 kg green. Complete starch oxidation in firing follows the ideal repeat-unit balance
C₆H₁₀O₅ + 6 O₂ → 6 CO₂ + 5 H₂O.
Using rounded formula masses, 16.2 kg starch consumes 19.2 kg oxygen and releases 26.4 kg CO₂ and 9 kg steam. Green-to-fired body loss is 56.2 kg including drying.

**Calculated closure in kg** excluding unchanged air and the separate fuel circuit:

    1,106.2 + 19.2 = 1,000 accepted + 50 finishing/rejects + 40 dryer vapour
                     + 26.4 carbon dioxide + 9 combustion water = 1,125.4

The 50 kg allowance cannot establish airborne emissions. Measure rejects, captured solids and escaped dust separately. Check mineral ignition loss and incomplete burnout before building an inventory.

## Heat and model gaps

For the retained solids alone, **ASSUMED** mean heat capacity of 1.0 kJ/(kg K) gives **calculated** sensible heat of 1,050 × 1.0 × (1,250 − 25) = 1,286,250 kJ, or **1.29 GJ per tonne accepted**. Kiln gas consumption remains **OPEN**. Meter natural gas per load and account for setters, refractory storage, soak losses, flue gas, burnout heat and cooling recovery. Also collect dryer heat, fan and dust extraction power, press and finishing electricity, cooling water and any steam demand.

Use solid mass and temperature-dependent enthalpy balances with an ideal gas exhaust. Treat frit and minerals as measured mixtures pending oxide assays. No liquid phase equilibrium separation, catalyst or reaction recycle is proposed. Obtain thermogravimetry for burnout and dilatometry for sintering before assigning kinetics or conversion beyond the ideal check.

**Next deliverable** — a block flow diagram with separate dryer, kiln and extraction outlets. Seek a matched batch record with weighings, fuel meter readings and strength results before a balanced flowsheet. Review and Project updates remain pending. No equipment layout or 3D work proposed.

## Evidence and reuse

- US EPA, [AP-42, fifth edition, volume I, January 1995, §11.31.2](https://www.epa.gov/sites/default/files/2020-10/documents/c11s31.pdf), pp. 11.31-2 to 11.31-7. Open PDF reviewed for forming, firing, finishing and coating. The historical firing description reaches about 1,400 °C over periods up to several days (pp. 11.31-2 and 11.31-5). This checks scale only. It does not validate the proposed cycle or supply a matched fuel benchmark.
- [Abrasives, Ullmann’s Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a01_001.pub2), pub2, pp. 17–25. Issue author reports reading the production sections. Licensed chapter not independently consulted here. Scope pointer only.

Use citations, factual context and original calculations only. No source artwork, tables, proprietary recipes or licensed design data are included.
