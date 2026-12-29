# Cyanuric chloride from hydrogen cyanide and chlorine

**Unreviewed discovery brief for [#937](https://github.com/ChemE-as-Code/process-library/issues/937) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**. No flowsheet, inventory or dataset follows from this brief.

## Answer

- **Reference product:** cyanuric chloride (2,4,6-trichloro-1,3,5-triazine, C3Cl3N3, CAS 108-77-0), shipped either as a melt or as a free-flowing powder. (2) recovers both from one condensation train. The traded grade is 99 to 99.5 wt% (14); the patents of the reference route demonstrate no assay against it.
- **Reference route:** hydrogen cyanide is chlorinated to cyanogen chloride, which is trimerised in the vapour phase over activated carbon and condensed. Both steps are exothermic; anhydrous hydrogen chloride is the stoichiometric co-product.
- **Main result per tonne of product (ideal, no losses):** **439.7 kg HCN + 1,153.4 kg Cl2 → 1,000 kg cyanuric chloride + 593.1 kg HCl**. With the purge gas of the plant-scale example in (2) not recycled, the feeds rise to 444.1 kg HCN and 1,203.5 kg Cl2 (*calculated*, table below). The chlorination step alone releases about **391 kWh/t** (*calculated* from formation enthalpies).
- **Demonstrated scale:** the recovery example of (2) runs at **981 kg/h of cyanuric chloride vapour**, about 7.85 kt/a at an **ASSUMED** 8,000 h/a (2, col. 5, lines 25-40). In the United States, EPA's 2024 Chemical Data Reporting cycle puts the national production volume of CAS 108-77-0 — which in CDR means domestic manufacture **plus** imports — in the band **100,000,000 to <500,000,000 lb** for each of 2020-2023, that is 45.4 to 227 kt/a at 1 lb = 0.45359237 kg, and names one domestic manufacturing site, Syngenta Crop Protection, St. Gabriel, Louisiana; every other US reporter of this substance reports import only, and the site volumes are confidential (7). How much of the band is made in the United States is therefore **OPEN**.
- **The second product of the issue, cyanuric acid, is screened but not selected** (next section). It belongs with [#1320](https://github.com/ChemE-as-Code/process-library/issues/1320).
- **Recommendation:** worth a process entry later, but only together with a decision on the hydrogen chloride co-product and on how the toxic recycle loop is to be modelled. No library process makes either triazine, and both feeds already exist in the library.

## Which of the two products

The issue names cyanuric acid and cyanuric chloride. They share the triazine ring and nothing else: different feed, different reaction, different separation, different plant.

| | Cyanuric acid (CAS 108-80-5) | Cyanuric chloride (CAS 108-77-0) |
| --- | --- | --- |
| Feed | Urea (`urea-1`) | Hydrogen cyanide (`hydrogen-cyanide-1`) and chlorine (`chlor-alkali-1`) |
| Reaction | Endothermic solids pyrolysis with ammonia release | Two exothermic steps, both continuous and in the gas phase |
| Crude quality | Bench pyrolyses of 13 g charges: 68.3 wt% cyanuric acid with 30.6 wt% ammelide plus ammeline without the recycle and additive of (5), 90.6/7.1 and 95.8/3.4 with them (5, col. 4, lines 2-33) | Condensed directly from the reactor gas; (2) calls the column sump product practically pure (2, col. 5, lines 36-38) |
| Purification | Acid digestion of the crude in dilute mineral acid, needed where ammelide or ammeline exceeds 1 % (6, col. 2, lines 10-13) | None in (2); residual gases are stripped out of the melt |
| US volume, manufacture plus imports (7) | 100,000,000 to <250,000,000 lb/a (45.4-113 kt/a), one manufacturing site named (Occidental Chemical, Luling LA), many importers | 100,000,000 to <500,000,000 lb/a (45.4-227 kt/a), one manufacturing site named (Syngenta, St. Gabriel LA) |
| Open data found here | Bench charges (5) and one continuous solvent loop fed at 25 gallons per hour of 20 wt% urea in sulfolane at 205 °C and 175 mmHg, 86 % yield on urea conversion, 0.55 % aminotriazine in the product (6, col. 5, lines 10-45) | A recovery example at plant scale whose flows close (2) |

**Selected: cyanuric chloride.** Reasons: an open source gives flows at plant scale with a closed balance (2); both feeds are already library processes, so the brief tests an integration that the library can actually use; and [#1320](https://github.com/ChemE-as-Code/process-library/issues/1320) (Kirk-Othmer record, cyanuric and isocyanuric acids, open, P3) is the issue that carries the acid. The acid screen above is what this brief leaves there, together with the per-tonne stoichiometry at the end of this section.

**Left for #1320.** Cyanuric acid from urea: 3 CO(NH2)2 → C3H3N3O3 + 3 NH3, so 1,395.8 kg urea and 395.8 kg of ammonia per tonne of acid with no losses (*calculated* from the registry molar masses urea 60.056 and ammonia 17.031 g/mol and the acid's 129.075 g/mol, the latter derived from the formula and the IUPAC 2021 abridged atomic weights used by `chemicals/chemicals.yaml`). The off-gas ammonia credit, the solids-reactor type, the ammelide/ammeline split and the acid digestion are the questions there; (5) and (6) are a starting point, the latter with a yield of 86 % on urea conversion in a continuous solvent loop (6, col. 5, lines 30-40). [`alkali-cyanates-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/alkali-cyanates-1/DESIGN.md) already records cyanuric acid as a by-product of urea in excess, and [#1576](https://github.com/ChemE-as-Code/process-library/issues/1576) buys cyanuric acid and assigns its upstream to #937 and #1320.

## Boundary, product and basis

| Decision | Reference case |
| --- | --- |
| Product | Cyanuric chloride as melt and as sprayed/desublimated powder. (2) reports particle size distributions for both forms, e.g. 93.7 wt% below 50 µm for the sprayed melt and 30 wt% below 50 µm for the desublimated solid of its Example 1 (2, col. 5, lines 41-44 and 60-67). Saleable grade: **99 to 99.5 wt%** cyanuric chloride, the composition the OECD SIDS dossier gives for the traded substance (14); see the paragraph below the table for what that is and is not |
| Feeds | Gaseous hydrogen cyanide and chlorine. (4) runs its chlorination on hydrogen cyanide with 0.5 wt% water and 0.15 wt% benzene and states a tolerance of 0.005 to 2 wt% water and up to 5,000 ppm benzene (4, col. 4, lines 52-55; col. 4, lines 30-33) |
| Co-product | Hydrogen chloride, one mole per mole of ring carbon. (4) recovers it as a dry gas at the head of the absorption column (4, col. 5, lines 1-16). (3) also runs on cyanogen chloride made by chlorinating an *aqueous* hydrogen cyanide solution (3, col. 5, lines 32-35); that the hydrogen chloride then leaves as an aqueous acid is our inference, not a statement of (3), and the acid strength is **OPEN** |
| Other inputs | Activated carbon catalyst, a solvent inventory in the recovery variants of (3) and (4), alkali for solvent and vent scrubbing, cooling, heating and electricity |
| Inside | Chlorination, gas drying and purification, trimerisation, condensation and spraying, melt stripping, desublimation, recycle of unconverted gas, vent scrubbing |
| Outside | HCN and chlorine manufacture, hydrogen chloride use or neutralisation, all downstream substitution of the ring, solvent manufacture, catalyst manufacture and disposal |
| Basis | 1 t of cyanuric chloride leaving the recovery section, steady state |
| Scale | 981 kg/h, 7.85 kt/a at an **ASSUMED** 8,000 h/a, from the example of (2). Not a market size |
| Site | Generic, next to an HCN plant and a chlor-alkali plant. **ASSUMED** |

**The grade, and what the patents do and do not show about it.** The OECD SIDS initial assessment report for CAS 108-77-0 — sponsored by Switzerland with Syngenta Crop Protection as the industry lead, discussed at SIAM 13 in November 2001 — gives the purity of the substance of commerce as **99 to 99.5 wt%** and a melting point of 145-146 °C, and states that the compound is used exclusively as an intermediate, in closed systems, for herbicides, optical brighteners, dyes and plastics additives (14, sections 1.2, 1.5, 1.6 and Table 1). That is a composition statement in a hazard dossier, not a purchase specification: it carries **no limit** on water, free acid, hydrolysed material (cyanuric acid, the impurity named for an off-specification lot in one of the dossier's own test-substance records, 14, section 5.7) or particle size. Those limits remain **OPEN**. Reagent catalogues sell smaller, lower grades — 98 wt% nominal, assayed by chloride titration, sold in 50 g to 1 kg packs for research use (15) — which are not the bulk intermediate this brief is about.

The patents say something weaker and different. (2) describes the melt leaving its stripping column only as practically pure and quantifies just the carry-over the other way, under 0.1 wt% of product in the residual gas leaving the silo (2, col. 5, lines 36-38 and 53-56); (3) claims a yield near 100 % on the feeds to the cyanogen chloride step, which is a yield, not an assay (3, col. 5, lines 46-49). None of (1) to (4) reports an assay, an impurity analysis, a water content or a hydrolysed fraction for the recovered melt or powder. So the reference case has a target grade from (14) and **no evidence from the route's own sources that it is met** — distinguishing the two is the point of Tier 1 question 7.

```text
                     recycle gas (ClCN, Cl2)  <------------------+
                              |                                  |
 HCN gas ---+                 v                                  |
            +--> [chlorination reactor] --> [HCl/ClCN            |
 Cl2 gas ---+      gas phase, graphite,       separation] --> HCl gas or
                   450-500 C (4)                  |             dilute HCl
                                                  v              |
                                            [trimerisation       |
                                             fixed bed, carbon,  |
                                             300-450 C (1)]      |
                                                  |              |
                                                  v              |
                                        [stripping column +      |
                                         condenser, 150-180 C (2)]
                                            |            |       |
                                            v            v       |
                                     CYANURIC       residual gas -+--> purge to
                                     CHLORIDE        (ClCN, Cl2,       scrubbing
                                     melt + powder    CO2, N2)
```

## Routes and demonstrated scale

| Route | Evidence of scale | Use here |
| --- | --- | --- |
| **Gas-phase chlorination of HCN over graphite, then trimerisation over activated carbon, solvent-free condensation** | Chlorination: continuous at 1.1 kg/h HCN and 3.0 kg/h Cl2 (4, col. 4, lines 52-55). Trimerisation and recovery: 981 kg/h of cyanuric chloride vapour (2, col. 5, lines 25-40). Catalyst: tests at 4.4 kg/h ClCN in a tube connected in parallel with an operating reactor (1, col. 4, lines 27-31; col. 5, lines 22-25) | **Reference** |
| Same chemistry, condensation of the product in a solvent column system | Up to 5 kg/h of pure liquid cyanuric chloride separated in a 60 mm column (3, col. 5, lines 4-8); unchanged after 4 months of operation in its Example 4 | Variant. Adds a halogenated solvent inventory |
| Chlorination of **aqueous** HCN, then trimerisation | Named as one of the two feed variants actually used in (3) (3, col. 5, lines 32-35). No rate given for the chlorination itself | Variant. The hydrogen chloride then leaves in water rather than as a dry gas (our inference) |
| Electrochemical generation of cyanogen chloride from HCN or a cyanide salt and chloride ion below pH 4, then trimerisation | Patent without a rate or a worked example (8, col. 1, lines 10-25) | Rejected for a reference case: no demonstrated scale |
| One-step and alternative-catalyst variants | Named in the issue's Ullmann pointer; no open source with a rate was found here | **OPEN** |
| *Cyanuric acid:* thermal condensation of urea in a heated solids reactor | No open example with a throughput was found here. (5) pyrolyses 13 g charges (5, col. 4, lines 2-33) | Screened out of this brief; belongs to #1320 |
| *Cyanuric acid:* urea pyrolysed in a high-boiling solvent, continuous | 25 gallons per hour of 20 wt% urea in sulfolane, 86 % yield on urea conversion (6, col. 5, lines 10-45). Plant scale **OPEN** | Screened out of this brief; belongs to #1320 |

**Why the first row.** It is the only combination for which an open source gives a plant-scale flow with a balance that closes (2), the catalyst duty has a published figure (1), and the chlorination has a continuous example with both feed rates (4). (1), (2), (3) and (4) all come from the same company, which is a limit of this evidence: no second operator's data were found.

## Reported operation

1. **Chlorination.** (4) feeds 1.1 kg/h of hydrogen cyanide gas and 3.0 kg/h of chlorine over graphite particles at 450-500 °C (4, col. 4, lines 52-58). That is 0.0407 kmol/h HCN and 0.0423 kmol/h Cl2, a ratio of **1.04 mol Cl2 per mol HCN** (*calculated*), i.e. a small chlorine excess, which is consistent with free chlorine appearing in the downstream gas.
2. **Separating the hydrogen chloride.** In (4) the reactor gas is washed hot with the solvent, quenched to 20 °C and sent to an absorption column where cyanogen chloride and excess chlorine dissolve and hydrogen chloride leaves at the head; the column sump is held near 65 °C to drive the last hydrogen chloride out, and the loaded solvent holds about 5 wt% cyanogen chloride (4, col. 4, lines 56-62 and col. 5, lines 1-16).
3. **Trimerisation.** Vapour phase above 200 °C, in particular about 300-450 °C, on activated carbon (1, col. 1, lines 16-19). In the test reactor of (1) the heat-transfer medium is held at 280 °C, the reactor length-to-cross-section ratio is 39, and a hot spot forms and travels along the bed as the catalyst deactivates (1, col. 4, lines 27-35 and 44-55). Fig. 2 of (1) records hot-spot temperatures between about 280 and 480 °C.
4. **Catalyst duty.** Table 2 of (1), all tests at 4.4 kg/h ClCN and 280 °C coolant: deactivation 21-40 cm per t ClCN and **specific catalyst consumption 0.65-1.46 kg of activated carbon per t of cyanogen chloride** in the reaction zone, the best figure for a washed peat carbon (1, Table 2, col. 5). The catalyst has to be exchanged or reactivated periodically, and the plant standstill is part of the cost (1, col. 1, lines 36-44).
5. **Recovery.** The reactor gas enters a stripping column with a condenser on top. In Example 1 of (2): 981 kg/h of cyanuric chloride vapour with 70 kg/h of residual gas at 794 Torr and 225 °C, cooled to the saturation temperature of 191 °C and then to 150 °C in the condenser, with 193-196 kg/h of cyanuric chloride vapour sent up the column to strip dissolved gases out of the melt; 891 kg/h of melt leave the sump and 90 kg/h are recovered as powder by desublimation from the head gas (2, col. 5, lines 25-40 and 52-56). The melt is sprayed in a spray tower. (1) likewise condenses the product and converts it to a solid by spraying into cooled chambers (1, col. 4, lines 30-32).
6. **The condenser temperature sets the split between melt and powder**, at a fixed feed: 150 °C gives 891 kg/h melt and 90 kg/h powder (Example 1), 163 °C gives 821 and 160 (Example 2), and 180 °C gives 534 and 483 from a slightly larger 1,018 kg/h feed (Example 3) (2, col. 5, lines 25-67 and col. 6, lines 40-60).
7. **Purge.** The residual gas leaving the silo holds less than 0.1 wt% cyanuric chloride and goes to waste-gas purification (2, col. 5, lines 53-56). In (3) the corresponding gas is washed with water and the resulting solution is pumped back into the cyanogen chloride reactor, or, where it is free of carbon dioxide and nitrogen, blown back directly (3, col. 5, lines 36-46).

## Balance per tonne of product

Molar masses, all from `chemicals/chemicals.yaml` except the product: HCN 27.026, Cl2 70.90, ClCN 61.468, HCl 36.458, CO2 44.009 g/mol; cyanuric chloride 184.404 g/mol, three times the registry's cyanogen chloride, which follows from the formula and the same IUPAC 2021 abridged atomic weights.

```text
Chlorination    HCN + Cl2 -> ClCN + HCl
Trimerisation   3 ClCN    -> C3Cl3N3
Overall         3 HCN + 3 Cl2 -> C3Cl3N3 + 3 HCl
```

1 t of product is 1,000 / 184.404 = 5.4229 kmol, hence 16.2686 kmol of ring carbon.

**Ideal, no losses** (*calculated*): HCN 16.2686 × 27.026 = 439.7 kg; Cl2 16.2686 × 70.90 = 1,153.4 kg; HCl 16.2686 × 36.458 = 593.1 kg. In 1,593.1 kg, out 1,593.1 kg.

**With the purge of Example 1 of (2) lost rather than recycled.** ASSUMED: the residual-gas composition of that example (14 wt% ClCN, 54 wt% Cl2, 27 wt% CO2, 5 wt% N2, col. 5, lines 59-62) applies to the whole 70 kg/h at 981 kg/h of product, and nothing else leaves the plant. Per tonne of product that purge is 71.4 kg: ClCN 10.0, Cl2 38.5, CO2 19.3, N2 3.6 kg (*calculated*). The cyanogen chloride in it has to be made, so the ring-carbon duty rises to 16.4311 kmol/t.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Hydrogen cyanide | 444.1 | Cyanuric chloride | 1,000.0 |
| Chlorine | 1,203.5 | Hydrogen chloride | 599.0 |
| Source of the purge CO2 and N2, **OPEN** | 22.9 | Purge: ClCN | 10.0 |
| | | Purge: Cl2 | 38.5 |
| | | Purge: CO2 | 19.3 |
| | | Purge: N2 | 3.6 |
| **Total** | **1,670.5** | **Total** | **1,670.5** |

The two sides agree **by construction**: the feeds were derived from the product and the purge. The balance is not a check of the plant. Three things it does show:

- **The hydrogen chloride is not small.** 599 kg leave per tonne of product, 0.60 kg per kg. At the reference scale that is 4.70 kt/a, against the 26.4 kt/a of 100 % HCl that [`hydrogen-chloride-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrogen-chloride-1/DESIGN.md) makes on purpose. Whether it is sold dry, absorbed to acid or oxidised back to chlorine decides the economics and the allocation.
- **Half of the chlorine could come back.** The by-product HCl carries 16.43 kmol of chlorine per tonne of product; oxidised completely it would give 582.5 kg of Cl2, **48.4 %** of the 1,203.5 kg fed (*calculated*; complete conversion is an upper bound, not a plant figure). [`chlorine-from-hcl-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/chlorine-from-hcl-1/DESIGN.md) is the library process for that step.
- **The purge carbon dioxide is not explained by the sources.** 19.3 kg CO2/t is 0.438 kmol, which needs 0.876 kmol of oxygen atoms. Hydrogen cyanide at the upper end of the water tolerance stated in (4), 2 wt%, carries 8.9 kg of water per tonne of product, i.e. 0.493 kmol of oxygen — 56 % of what the carbon dioxide needs (*calculated*). Combining a feed specification from (4) with a purge analysis from (2) is itself an **ASSUMED** step: they are different documents and need not describe the same plant. Where the oxygen comes from (feed moisture, chlorine moisture, air in-leakage, the solvent) is **OPEN**.

### The recovery section of (2) closes on its own

In: 981 kg/h vapour + 70 kg/h residual gas = 1,051 kg/h. Out: 891 kg/h melt + 90 kg/h powder + 70 kg/h residual gas = 1,051 kg/h; 891 + 90 = 981 (2, col. 5, lines 25-56). The 196 kg/h of stripping vapour is internal. This is the one closed stream set found in open sources for this product.

### Heat of the chlorination step

Formation enthalpies at 298.15 K from the `chemicals` package 1.5.2 (MIT), function `chemicals.reaction.Hfg`, default method `ATCT_G`, i.e. the Active Thermochemical Tables (Ruscic and co-workers) as redistributed by that package; `.method` printed before use, nothing read from a handbook: HCN(g) 129.291, ClCN(g) 135.740, HCl(g) −92.173 kJ/mol, Cl2(g) 0 by definition.

ΔH = 135.740 − 92.173 − 129.291 = **−85.7 kJ per mol of ClCN**. At 16.431 kmol/t that is **−1,409 MJ/t = −391 kWh/t** of product (*calculated*, reaction only: no sensible heat, no losses, ideal gases at 298 K).

### Heat of the trimerisation: sign known, magnitude OPEN

The trimerisation **releases** heat. 3 ClCN(g) → C3Cl3N3(g) replaces three C≡N triple bonds with ring bonds, and the travelling temperature maximum of 280 to 480 °C in a bed cooled at 280 °C (1, Fig. 2) is a measured consequence of that: a bed whose only heat source is the reaction cannot run hotter than its coolant unless the reaction gives heat out. Anyone modelling this reactor must plan to remove heat, not supply it.

**The magnitude is OPEN.** No measured value from an openly licensed source was found. `chemicals` 1.5.2 offers a gas-phase formation enthalpy for cyanuric chloride only as a Joback group-contribution estimate (159.49 kJ/mol), and a solid-phase value only from the NIST WebBook, which is not used here. With the Active-Tables ClCN value that estimate gives 159.49 − 3 × 135.740 = **−247.7 kJ per mol of product**, i.e. −82.6 kJ per mol of ClCN, close to the −85.7 kJ/mol of the chlorination step; at 16.2686 kmol/t of **reacted** cyanogen chloride that would be −1,343 MJ/t = **−373 kWh/t** of product (*calculated*). The basis here is the ring carbon of the product, 3 × 5.4229 kmol/t, not the 16.431 kmol/t of the chlorination step: the 10.0 kg of cyanogen chloride that leaves in the purge is made but never trimerised, so it carries no trimerisation heat. Those two figures are quoted for order of magnitude only — a group-contribution estimate of a formation enthalpy is not a design value, and a reaction enthalpy formed as the difference of three large formation enthalpies, one of them estimated, is less reliable than any of them. A measured or Active-Tables formation enthalpy is needed before any cooling duty is sized; the latent heat of condensing the product (the melt leaves at 150-180 °C in (2)) is a further, separate duty with no open value either.

### What the data do not give

- **Per-pass conversion of the trimerisation and the size of the recycle.** (3) returns half of the gas from its dephlegmator to the reactor and leads the other half away (3, col. 5, lines 25-29), which is an operating choice, not a conversion. **OPEN**.
- **Yield.** (3) states that the yield of separated liquid cyanuric chloride was nearly 100 % on the chlorine and hydrogen cyanide fed for the cyanogen chloride (3, col. 5, lines 46-49). That is a claim at 5 kg/h with full recycle and is not used as a design value here.
- **Utilities.** No electricity, cooling, steam or refrigeration figure for any of these plants was found. **OPEN**.
- **Vent treatment.** (2) only says the gas goes to waste-gas purification and notes that the toxic components can be removed by conventional washing and, where appropriate, returned to the cyanogen chloride production (2, col. 4, lines 10-16). No scrubber duty, alkali consumption or vented concentration is given. In (4) the alkali used to clean the circulating solvent is 20-85 g/h of caustic soda, soda or potassium bicarbonate at 1.1 kg/h HCN (4, col. 6, lines 25-46, Examples 2-4), which is a solvent-loop figure and not a vent scrubber figure.
- **Solvent losses** in the variants of (3) and (4). **OPEN**.
- **Assay of this route's product.** The traded grade is 99-99.5 wt% (14), but none of (1) to (4) reports an assay, a water content or an impurity analysis for the melt or the powder it makes, and no buyer's limits on water, free acid, hydrolysed material or particle size were found in an open source. **OPEN**.

## Library overlap

Checked against `processes/`, `coverage.yaml`, `chemicals/chemicals.yaml`, `lci/mappings.yaml` and `docs/discovery/` on 29 December 2026. **`coverage.yaml` has no entry for cyanuric chloride or cyanuric acid, `chemicals/chemicals.yaml` has neither substance, and no library process makes either.** `cyanogen-chloride` is already in the registry (CAS 506-77-4, 61.468 g/mol).

| Library item | Role | What it means here |
| --- | --- | --- |
| [`hydrogen-cyanide-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrogen-cyanide-1/DESIGN.md) | Feed | 27.6 kt/a of HCN. The reference case needs 3.49 kt/a, **12.6 %** of it (*calculated* from 444.1 kg/t at 7.85 kt/a) |
| [`chlor-alkali-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/chlor-alkali-1/DESIGN.md) | Feed | 100 kt/a Cl2 as dry gas at 400 kPa(a), 99.19 wt%. The reference case needs 9.45 kt/a, **9.4 %** (*calculated* from 1,203.5 kg/t). Its caustic co-product is the obvious scrubbing alkali |
| [`chlorine-from-hcl-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/chlorine-from-hcl-1/DESIGN.md) | Co-product outlet | Could take the 4.70 kt/a of by-product HCl and return up to 48.4 % of the chlorine demand (upper bound, above) |
| [`hydrogen-chloride-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrogen-chloride-1/DESIGN.md) | Competing producer | Makes 33 wt% acid on purpose; a cyanuric chloride plant would push by-product HCl into the same site |
| [`sodium-cyanide-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/sodium-cyanide-1/DESIGN.md) | Competing HCN user | Consumes its own Andrussow HCN; no spare cyanogen chloride |
| [`malononitrile-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/malononitrile-1/DESIGN.md) | Possible consumer of the intermediate | Its design brief names #937 as the upstream cyanogen chloride source and uses 4.4 mol acetonitrile per mol ClCN as a circulation benchmark. Any export of cyanogen chloride is a separate decision from this brief, which keeps it inside the battery limits |
| [`cyanide-detoxification-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/cyanide-detoxification-1/DESIGN.md) | Effluent treatment | Its DESIGN.md already treats cyanogen chloride as an intermediate to be controlled in alkaline chlorination, which is the chemistry a vent scrubber here would rely on |
| [`alkali-cyanates-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/alkali-cyanates-1/DESIGN.md), [`urea-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/urea-1/DESIGN.md) | Acid side | Urea pyrolysis chemistry and the feed for the cyanuric acid route left to #1320 |
| [Chlorinated isocyanurates (#1576)](1576-chlorinated-isocyanurates.md) | Consumer of the **acid** | Buys cyanuric acid, 604 kg/t TCCA, and assigns its upstream to #937 and #1320. It is not a consumer of the chloride |
| [`utility-wwtp`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/utility-wwtp), [`utility-flare`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/utility-flare) | Outlets | A cyanide-bearing scrubber liquor cannot go to a biological plant untreated; the route from the vent to a destruction step is **OPEN** |

`lci/mappings.yaml` has no proxy for either triazine; the nearest entry is `melamine`, a different urea-based triazine ([#1080](https://github.com/ChemE-as-Code/process-library/issues/1080)). Issues #1320, #1445, #1576, #1080 and #936 were read as their public GitHub pages on 29 December 2026; all are open.

## Uses and why a plant would exist

EPA's 2024 CDR cycle (7) reports, for CAS 108-77-0, industrial functions **intermediate** in pesticide and agricultural chemical manufacturing, in synthetic dye and pigment manufacturing and in other basic organic chemical manufacturing, and functions **brightener** (paper, dyes and pigments), **UV stabilizer** (plastics and resins) and **flame retardant** (plastics products). For CAS 108-80-5 it reports intermediate, **stabilizing agent** (utilities, wholesale and retail trade), UV stabilizer and oxidising agent. Those are the reported uses of US reporters, not a market share.

## Hazards

**Not assessed.** No consequence analysis, no inventory sizing, no materials-of-construction study and no release modelling were done for this brief. What the sources do state:

| Substance | Transport classification, 49 CFR 172.101 (9) | Other |
| --- | --- | --- |
| Hydrogen cyanide, stabilized, <3 % water | Division 6.1, UN1051, packing group I, subsidiary 3; forbidden on passenger and cargo aircraft | OSHA Table Z-1 (10): 10 ppm, skin notation |
| Chlorine | Division 2.3, UN1017, subsidiary 5.1 and 8; forbidden on passenger and cargo aircraft | OSHA Table Z-1 (10): ceiling 1 ppm (3 mg/m³). 40 CFR 68.130 Table 1 (11): threshold quantity 2,500 lb |
| Cyanogen chloride, stabilized | Division 2.3, UN1589, subsidiary 8; forbidden on passenger and cargo aircraft | 40 CFR 68.130 Table 1 (11): threshold quantity 10,000 lb |
| Hydrogen chloride, anhydrous | Division 2.3, UN1050, subsidiary 8; forbidden on passenger and cargo aircraft | OSHA Table Z-1 (10): ceiling 5 ppm. 40 CFR 68.130 Table 1 (11): 5,000 lb anhydrous, 15,000 lb as acid ≥37 % |
| Cyanuric chloride | Class 8, UN2670, packing group II; 15 kg per package on passenger aircraft, 50 kg on cargo aircraft | Neither 29 CFR 1910.1000 nor 40 CFR 68.130 lists it under that name (10, 11) |

Process observations from the sources, restated:

- **Fouling and unwanted products in the recycle loop.** (4) lists phosgene, carbamyl chloride, cyanuric acid, cyanuric chloride, ammonium chloride and N-chloro-chloroformimide chloride among the by-products that accumulate in a circulating solvent, and reports that insoluble solids clog absorption and distillation columns, pipes and exchangers (4, col. 1, lines 44-50 and lines 34-43). Its comparison examples take the plant out of operation after 3 weeks, 15 days and about 10 days when a purification step is dropped, the last case also giving cyanogen chloride contaminated with **phosgene** (4, col. 7, lines 46-52).
- **A travelling hot spot.** The trimerisation bed runs with a temperature maximum that rises with flow and moves along the bed as the catalyst ages (1, col. 1, lines 20-33; Fig. 2).
- **Toxic components in the vent.** (2) states that its residual gas still carries chlorine and cyanogen chloride, which can be washed out and in a given case returned to the cyanogen chloride production (2, col. 4, lines 10-16).

**Open and not assessed:** release consequences and distances, inventory of cyanogen chloride anywhere in the loop, water contact with the product and with the melt, materials of construction, relief and scrubber design, catalyst change-out, worker exposure, and the local permitting limits for a cyanide-bearing vent and effluent.

## Open questions

**Tier 1 (before a process entry):**

1. A second operator's description of either step, to lift the evidence off one company's patent family.
2. Per-pass conversion of the trimerisation, the recycle ratio and the real purge rate.
3. The fate of the 599 kg/t hydrogen chloride: dry gas, acid, or oxidation back to chlorine, and the allocation that follows.
4. A measured heat of trimerisation (the sign is settled, the magnitude is not) and a reactor cooling scheme.
5. Utilities per tonne: electricity, cooling, heat to the vaporiser and the stripping column.
6. The source of the carbon dioxide and nitrogen in the purge.
7. An assay of the recovered melt and powder against the 99-99.5 wt% traded grade (14), the water, free-acid and particle-size limits that go with it, and the melt/powder split a buyer accepts.

**Tier 2 (before any design):**

8. Vent scrubbing: reagent, duty, destruction efficiency and the effluent's route to `cyanide-detoxification-1` or an incinerator.
9. Materials of construction for the chlorination, the bed and the melt system.
10. Catalyst life at plant flow, change-out procedure and the fate of the spent carbon.
11. Solvent inventory and losses if a solvent variant is chosen.
12. Registry entries for cyanuric chloride and cyanuric acid, and a `coverage.yaml` entry, if a process is created.

## Source register

Read on 29 December 2026. US patents were read as page scans from `patentimages.storage.googleapis.com`; column numbers are the numerals printed at the top of each column and line numbers were interpolated between the printed margin markers, so a cited line may be out by one. Facts are restated in our own words; no table, figure or passage is reproduced. Patent expiry is not a copyright licence and says nothing about freedom to operate.

1. [US 6,838,070 B1](https://patentimages.storage.googleapis.com/pdfs/US6838070.pdf), Degussa AG, granted 4 January 2005, "Method of producing cyanuric chloride". Col. 1 (background), col. 3-4 (catalyst and test procedure), col. 5 with Tables 1 and 2, Fig. 1 and Fig. 2. USPTO terms: US patent text and drawings are typically free of copyright.
2. [US 4,245,090](https://patentimages.storage.googleapis.com/pdfs/US4245090.pdf), Degussa, granted 1981, "Process for the recovery of cyanuric chloride". Col. 3-4 (description), col. 5-7 (Examples 1-4) and claims.
3. [US 3,925,377](https://patentimages.storage.googleapis.com/pdfs/US3925377.pdf), Degussa, granted 1975, recovery of liquid cyanuric chloride through a solvent column system. Col. 5-6 (Examples 1-4) and claims 1-3.
4. [US 3,961,023](https://patentimages.storage.googleapis.com/pdfs/US3961023.pdf), Degussa, granted 1 June 1976, "Process for the production of cyanogen chloride and hydrogen chloride". Col. 1 (background and by-product list), col. 4-7 (Examples 1-8).
5. [US 4,093,808](https://patentimages.storage.googleapis.com/pdfs/US4093808.pdf), granted 1978, crude cyanuric acid from urea with recycled acid and a nitrate additive. Col. 1-2 (background, acid digestion) and col. 4, lines 2-33 (Examples 1-3, bench charges of 13 g of urea). Cyanuric acid screen only.
6. [US 4,294,962](https://patentimages.storage.googleapis.com/pdfs/US4294962.pdf), granted 1981, continuous manufacture of cyanuric acid in an inert solvent (sulfolane). Col. 2, lines 10-13 (acid digestion needed above 1 % ammelide or ammeline) and col. 5, lines 30-60 (Example 1, continuous loop at 20 wt% urea, 86 % yield on urea conversion and 0.55 % aminotriazine in the product; Example 13, called a laboratory-scale version, 89 % at 30 wt%). Cyanuric acid screen only.
7. [EPA 2024 Chemical Data Reporting public database](https://www.epa.gov/chemical-data-reporting/access-cdr-data), CSV release of April 2026 (`2024-cdr-public-csv-data.zip`): "Nationally Aggregated Production Volumes" for CAS 108-77-0 and 108-80-5, "Manufacture-Import Information" (site names and the Manufacture/Import activity flag) and "Industrial Processing and Use Information" (function categories). A US federal work, no copyright asserted. The dictionary file in that release states that production volume includes both domestically manufactured and imported volumes and that all quantities are in pounds. Site-level volumes for both substances are claimed confidential, so only bands, the manufacture/import flag and site names are used.
8. [US 3,947,419](https://patentimages.storage.googleapis.com/pdfs/US3947419.pdf), Stamicarbon, granted 30 March 1976, cyanuric chloride from electrochemically generated cyanogen chloride. Abstract and col. 1 only.
9. [49 CFR 172.101](https://www.ecfr.gov/api/versioner/v1/full/2025-01-01/title-49.xml?part=172&section=172.101), Hazardous Materials Table, eCFR XML of 1 January 2025, rows "Hydrogen cyanide, stabilized...", "Chlorine", "Cyanogen chloride, stabilized" and "Cyanuric chloride".
10. [29 CFR 1910.1000](https://www.ecfr.gov/api/versioner/v1/full/2025-01-01/title-29.xml?part=1910&section=1910.1000), Table Z-1, eCFR XML of 1 January 2025, rows "Hydrogen cyanide", "Chlorine", "Hydrogen chloride" and "Cyanides (as CN)".
11. [40 CFR 68.130](https://www.ecfr.gov/api/versioner/v1/full/2025-01-01/title-40.xml?part=68&section=68.130), Table 1, eCFR XML of 1 January 2025, rows "Chlorine", "Cyanogen chloride", "Hydrogen chloride (anhydrous)" and "Hydrochloric acid (conc 37% or greater)".
12. `chemicals` 1.5.2 (Caleb Bell and contributors, MIT licence), `chemicals.reaction.Hfg` with method `ATCT_G` (Active Thermochemical Tables) for HCN, ClCN and HCl; `Hfg_methods` printed before use. Used for the chlorination enthalpy. Its Joback group-contribution estimate for cyanuric chloride (159.49 kJ/mol) is used only for the order of magnitude and the sign of the trimerisation, never as a design value; its NIST WebBook solid value is **not** used.
13. Library files read for the overlap section: `coverage.yaml`, `chemicals/chemicals.yaml`, `lci/mappings.yaml`, `processes/hydrogen-cyanide-1/process.yaml`, `processes/chlor-alkali-1/process.yaml`, `processes/chlorine-from-hcl-1/process.yaml`, `processes/hydrogen-chloride-1/process.yaml`, `processes/sodium-cyanide-1/process.yaml`, `processes/malononitrile-1/DESIGN.md`, `processes/cyanide-detoxification-1/DESIGN.md`, `processes/alkali-cyanates-1/DESIGN.md`, `processes/urea-1/process.yaml`, `docs/discovery/1576-chlorinated-isocyanurates.md`.
14. [OECD SIDS Initial Assessment Report, Cyanuric chloride, CAS 108-77-0](https://hpvchemicals.oecd.org/ui/handler.axd?id=010c74d4-72bf-46fd-88e7-1f2a494091a9), SIAM 13, Bern, 6-9 November 2001, sponsor country Switzerland, industry consortium led by Syngenta Crop Protection, submitted 25 September 2001, UNEP Publications. Section 1.2 (purity 99-99.5 wt% w/w), Table 1 (melting point 145-146 °C), sections 1.5 and 2 (more than 100,000 t/a produced worldwide at that date) and 1.6 (use exclusively as an intermediate), and section 5.7 (a 1966 test substance of 96.9 % purity whose impurity is named as cyanuric acid). Used for the product grade, the use pattern and the world production order of magnitude; no toxicity value from it is restated as a hazard assessment here (hazards are **not assessed** in this brief). The PDF text was extracted locally; figures are restated in our own words.
15. [Thermo Scientific Chemicals catalogue page for cyanuric chloride, 98 %](https://www.thermofisher.com/order/catalog/product/L03442.0B), catalogue number L03442, read 29 December 2026: nominal 98 %, assay by chloride titration, white powder, 50 g to 1 kg packs, labelled research use only. Cited only to show that catalogue grades are below the traded bulk grade; a vendor listing is not a specification.

Pointer only, **not read and no value taken**: [Ullmann's Encyclopedia, Cyanuric Acid and Cyanuric Chloride](https://doi.org/10.1002/14356007.a08_191.pub2) and [Kirk-Othmer, Cyanuric and Isocyanuric Acids](https://doi.org/10.1002/0471238961), both licensed. The scope notes in #937 and #1320 were used only to identify the products and the issue boundary.
