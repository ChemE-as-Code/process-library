# Barium titanate dielectric powder and multilayer ceramic capacitors

For [#1556](https://github.com/ChemE-as-Code/process-library/issues/1556), **stop at packed, formulated BaTiO₃ powder for sale to an MLCC maker**. The carbonate route gives a checkable carbon balance before anyone has to specify a capacitor geometry, electrode loading or electrical reject rate. This is a proposed brief for review. Capacity and site remain OPEN.

## Powder specification and route choice

Use one tonne net dry powder at an ASSUMED EU plant. The proposed purchasing grade is **submicron MLCC dielectric mix**. ASSUMED acceptance criteria are a nominal 1:1 molar Ba/Ti ratio in the base phase and a dispersed volume median diameter D50 ≤ 0.5 µm in the finished mix. Specify the dispersion test, coarse tail, trace metals and residual carbonate limits with the buyer before qualifying a lot. Fired grain size is a separate measurement. The buyer needs a dense dielectric with controlled grain growth because grain size affects permittivity [1].

- **Reference — mixed-oxide calcination.** Buy dry, high-purity barium carbonate and titanium dioxide. Weigh, intimately mix and mill, calcine, cool, deagglomerate and classify. Contact between feed particles matters for reaction [2]. Check phase completion and agglomeration together before increasing heat input. Blend in dry donor-type grain-growth modifiers and liquid-phase sintering aids, test and pack. Post-calcination addition is ASSUMED.
- **Titanium alkoxide sol-gel variant.** Consider for finer mixing if milling contamination prevents qualification. A barium source, alkoxide and hydrolysis water introduce gel drying, organic vapour recovery and subsequent heat treatment.
- **Oxalate precursor variant.** Consider for fine high-purity powder if the buyer requires tighter composition control. Precipitate a mixed precursor from solution, filter, wash, dry and decompose. Account for dissolved salts in mother liquor, wash water and decomposition gases. Neither wet route has a demonstrated yield or energy advantage here [1].

Include dust collection and on-site exhaust treatment. Track barium-bearing fines and off-spec powder separately pending assays for return to the mill or disposal. Exclude mining, feed refining, utility generation, capacitor fabrication and module assembly.

## Carbonate check — calculated

BaCO₃ + TiO₂ → BaTiO₃ + CO₂

ASSUMED pure dry reactants, complete conversion per pass and overall, only the indicated reaction, no solids losses and 1 wt% retained additives. No catalyst is specified. These idealisations isolate reaction demand from plant yield.

Using abridged atomic weights [3], the base powder requires 990 / 233.194 = 4.245 kmol of reaction per tonne of mix (rounded). Multiplying the unrounded extent by each formula mass gives:

- Feed **837.78 kg BaCO₃** and **339.06 kg TiO₂**, then add **10 kg** of modifiers and aids.
- Pack **990 kg BaTiO₃ plus 10 kg additives**. Vent **186.84 kg process CO₂** before any capture. The two sides each total 1,186.84 kg.
- Fuel CO₂ is additional and OPEN pending heat source and duty. Purchased electricity emissions belong upstream.

## Downstream neighbour — MLCC line

An ASSUMED 0603 (imperial), X7R chip for board assemblers illustrates the separate gate. Disperse powder with binder, plasticiser and solvent, tape cast and dry, print internal electrodes, stack, laminate and cut. Debind, co-fire under controlled atmosphere, terminate and electrically sort. Track dryer vapour, burnout exhaust, metal-bearing trim and failed chips separately [1].

**Calculated illustration, independent of Table 5.** Per tonne of unprinted green tape entering lamination preparation, ASSUME 8 wt% binder, 3 wt% plasticiser and 1 wt% residual solvent. That leaves 880 kg dielectric mix. If the remaining solvent evaporates before burnout, 10 kg goes to vapour recovery and 110 kg of organics requires burnout (12 wt% total removal). Solvent already lost during casting is outside this check. For an ASSUMED 100 kg of additional print paste per tonne of tape at 60 wt% nickel, internal electrodes receive 60 kg Ni before losses. Paste vehicle adds a separate 40 kg removal load. Termination metal is excluded.

## Overlap and reuse

- No matching BaTiO₃ or MLCC production entry in `coverage.yaml` or `processes/`. Neither barium titanate nor barium carbonate has a slug in `chemicals/chemicals.yaml`. Keep carbonate supply with #769. Check chloride-route rutile from `titanium-dioxide-1` (#463) for purity and particle size before treating it as qualified feed.
- No direct powder, carbonate or MLCC activity in `lci/open/metals-minerals.yaml` or `lci/open/coverage/candidates.yaml`. The latter lists `titanium-dioxide` (pigment) and `barium-metal` (a different material).
- [Aluminium nitride](1625-aluminium-nitride.md) shares the packed powder gate and points to #782 for forming. [Rare-earth magnets](1636-rare-earth-magnets.md) carry losses through to a finished component. Keep these scopes distinct. Related issue leads from #1556 include #1299 and #983 under the broader #306 and #174 trackers. Issue scope beyond the supplied notes remains unverified.
- Reuse the heat accounting approach of `cement-clinker-1` and `lime-1` for reaction duty, sensible heat and losses. Compare electric furnace boundaries with `silicon-carbide-1`. Their specific consumption cannot benchmark this grade. Candidates for shared operations are solids calcination, tape casting with solvent recovery, debinding with exhaust abatement and atmosphere-controlled sintering.

## Next deliverable and evidence

Next prepare a **powder block flow diagram** with sampling points and a fines return decision. Benchmark carbonate release against the calculation above. Before balancing a plant, obtain feed assays, solid phase and heat capacity data, competing phases, conversion versus temperature and hold time, calciner type and pressure, classifier splits, mill wear and dust recovery. Start with solid enthalpies and an ideal exhaust gas balance. No liquid equilibrium model is needed for the proposed dry route.

**OPEN** for both lines are firing profiles, kiln energy, measured yields and specific electricity, fuel, steam and cooling demand. Also obtain sintering atmosphere and gas use, shrinkage, burnout abatement performance and materials compatibility. The ceramics BREF cited via #782 is a lead only. Review the grade and boundary before proceeding.

1. [Ullmann’s, Ceramics, Electronic](https://doi.org/10.1002/14356007.a06_079.pub2), pub2, 34 pp. The #1556 discovery reader reports reading §4.2, pp. 10–13 (routes, dielectric behaviour and forming), including Table 5 on p. 13, §3.1, pp. 4–5 (substrates), and §7.1, p. 30 (thermistors, excluded). Reviewed via issue notes only here. Table 5 was read in discovery and is not reproduced. No formulation or numerical design inputs taken from the chapter.
2. [Micromeritics 68 (2025), pp. 9–20](https://doi.org/10.24611/micromeritics.2025006), English abstract read on J-STAGE for the carbonate–oxide contact mechanism only.
3. [CIAAW abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm), live table, entries C, O, Ti and Ba read for formula masses. Only facts and original calculations used throughout.
