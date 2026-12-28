# Aqueous polyurethane and polyurethane-urea dispersions

[Issue #1517](https://github.com/ChemE-as-Code/process-library/issues/1517) · trackers #306 and #174 · discovery brief pending review.

Select **anionic prepolymer mixing** for a one-component waterborne binder.
The defining operation is growing polyurethane-urea chains inside dispersed
particles. The lower molecular mass at dispersion should ease mixing, but the
aqueous step introduces competition between water and diamine for residual NCO.
No plant design or grade has been approved.

## Overlap with the library

A check of `coverage.yaml` and `processes/` found no library process making
this waterborne polyurethane binder. Keep the following interfaces separate.

| Existing work | Boundary decision |
| --- | --- |
| `mdi-1`, `tdi-1` | Aromatic monomer alternatives outside the selected aliphatic grade. |
| `hexamethylene-diisocyanate-1`, [#1488](https://github.com/ChemE-as-Code/process-library/issues/1488) | HDI supply is covered. Buy IPDI for the reference case to match the chemistry in [2]. Confirm supplier specification separately. |
| `polyester-polyols-1`, #1147 | Adipate diol is a possible replacement for the reference polycarbonate diol. Recalculate from measured hydroxyl number before substitution. |
| `propylene-glycol-1` | Small glycol supply only. It cannot represent the polymeric soft segment. |
| `acetone-1` | Possible makeup solvent supply. Recovery belongs inside the binder train. |
| `polyurethane-recycling-1` (#1518) | Scrap to recovered polyol. Qualifying recovered feed is a separate task. |
| [#1325](https://github.com/ChemE-as-Code/process-library/issues/1325) dispersions, #1516 prepolymers, #1149 foams | Share dispersion operations or intermediates. Here the prepolymer is consumed on site and foaming is undesirable. |
| [#1135](https://github.com/ChemE-as-Code/process-library/issues/1135) coatings, [#954](https://github.com/ChemE-as-Code/process-library/issues/954) and #1172 adhesives | Formulators receive the packed binder. Pigment grinding, blending, application and curing stay downstream. |

## Route decision

| Case | Sequence and consequence | Evidence |
| --- | --- | --- |
| Selected prepolymer mixing | Incorporate a carboxylic diol during urethane formation. Neutralise the acid before water addition so the pendant salt stabilises the particles. Extend with aqueous diamine after dispersion. | [3], Example 3 for dispersion followed by aqueous diamine extension. Neutralisation before dispersion is a design choice. |
| Classical acetone process | Extend in homogeneous solution before water dispersion. Dilution helps handle long chains but increases solvent inventory and distillation duty. Optional acetone thinning alone does not change the extension order. | [1], [2] (general process description) |
| Blocked-isocyanate grade | Preserve latent reactivity for heat cure. Blocking agent, release products and baking require separate accounting. | [4], related baking system |
| Externally crosslinked grade | Add a compatible polyisocyanate, carbodiimide or aziridine at formulation. Reactive group availability and pot life require grade-specific tests. | [1], §9 |

## Boundary and basis

| Item | Decision or uncertainty |
| --- | --- |
| Functional unit and grade | Choice of 1,000 kg net filtered liquid dispersion in drums, one-component aliphatic polyurethane-urea. **ASSUMED** 40 wt% nominal salt-inclusive solids. |
| Capacity and location | **OPEN** annual output, batch size, cycle, utilisation, country and local utility mix. A tonne is a normalisation unit. |
| Reactor feeds | Choice of dry polycarbonate diol melt, liquid isophorone diisocyanate (IPDI) and solid dimethylolpropionic acid (DMPA). **ASSUMED** difunctional diol of 2,000 kg/kmol and pure reagents. Moisture and actual assays **OPEN**. |
| Finishing feeds | Choice of liquid triethylamine (TEA), ethylenediamine (EDA) diluted from neat liquid with deionised water, and liquid dispersion water. Dilution split **OPEN**. |
| Solvent | **ASSUMED** no added solvent to simplify the balance. Neither example demonstrates solvent-free operation. Example 3 [3] retains 4.14–6.45 wt% NMP in the product and [2] reports 12.6 wt% organic solvent. DMPA dissolution and mixability **OPEN**. Optional liquid acetone charge, recovery purity and finished residual limit **OPEN**. |
| Release tests | **OPEN** particle size distribution by dynamic light scattering, pH, viscosity, storage stability, free monomer and measured nonvolatiles. Confirm the drying method because TEA may volatilise. |

Include receipt, conditioning, reaction, recovery, filtration, filling and
batch cleaning through waste handoff. Exclude feed and drum manufacture,
off-site treatment and use. If a folder follows, consult proposed
[ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md) for a dedicated batch train.

**Reported comparison.** Example 3 [3] uses a 2,000 g/mol polycarbonate
diol, IPDI, DMPA and 1,4-butanediol in N-methyl-2-pyrrolidone (NMP).
The prepolymer reaction runs at 80–90 °C with an overall NCO/OH of 1.40.
The dispersion water contains TEA (100 mol %), so neutralisation occurs in
the water phase. Aqueous EDA (70 equivalent %) then extends the dispersed
prepolymer. Variants 3A–3C yield dispersions with 40–42 wt% solids.

## Calculated screening balance per tonne

**ASSUMED** molar recipe for checking functionality, independent of the
published formulations. Use one kmol each of macrodiol and DMPA, three of
IPDI. Six NCO equivalents divided by four OH equivalents give **NCO/OH =
1.50**. With complete selective OH addition (R–NCO + R′–OH → R–NH–CO–O–R′),
two NCO equivalents remain. One TEA accepts the one carboxyl proton
(COOH + Et₃N → COO⁻ + Et₃NH⁺), giving 100% nominal neutralisation.
One EDA supplies two primary amine groups, each consuming one NCO
(R–NCO + R′–NH₂ → R–NH–CO–NH–R′). No condensate leaves these steps.
The **ASSUMED** ideal EDA dose covers 100% of residual NCO equivalents.
Example 3 [3] reports 70 equivalent % EDA.

| Feed | Formula or representation | Rounded kg/kmol from formula or assumed mean | kg/t wet binder |
| --- | --- | ---: | ---: |
| Polycarbonate diol | HO–P–OH pseudo-component | 2,000 | 270.061 |
| IPDI | C12H18N2O2 | 222.29 | 90.048 |
| DMPA | C5H10O4 | 134.13 | 18.112 |
| TEA | C6H15N | 101.19 | 13.664 |
| EDA | C2H8N2 | 60.10 | 8.115 |
| Total water | H2O | 18.02 | 600.000 |

The dry recipe weighs 2,962.29 kg. Scaling by 400/2,962.29 gives
0.54012 kmol OH, 0.81018 kmol initial NCO and 0.27006 kmol residual
NCO before extension. The 378.221 kg prepolymer plus TEA and EDA gives
400 kg retained material. Water by difference includes the EDA carrier.
This ideal closure excludes catalyst, evaporative losses, rejects and washings.

For the optional loop let A be kg acetone (C3H6O) charged per tonne,
r retained in product and v lost before condensation. Strip A − r,
condense A − r − v and return A − r − v − p after a purge p
(all on an acetone basis). Steady makeup is r + v + p and retained
water becomes 600 − r kg. Replace net overhead water losses separately.
All splits and losses are **OPEN**. No recovery credit is established.

## Batch train and evidence gaps

1. Dry and charge polyol, react with DMPA and metered IPDI in a jacketed stirred vessel under nitrogen. Check residual NCO before cooling and dosing TEA. A 250 mL cosolvent experiment [2] used 80 °C for 2.5 h and another 0.5 h for neutralisation at reduced temperature. These are comparison points only. Establish calorimetry, pressure, catalyst identity, dose and fate, and endpoint kinetics for the selected mixture.
2. Disperse under high shear, then meter aqueous EDA with cooling. Measure torque, addition time and particle size. In [2], 1,4-butanediol extended the polymer in cosolvent for 1.5 h before water addition at 30 °C. Its d50 < 100 nm applies to that diol-extended polymer and cannot benchmark the selected sequence. Check competing hydrolysis (R–NCO + H₂O → R–NH₂ + CO₂) followed by urea formation. Use the reported EDA dose in [3] as a comparison and measure conversion, selectivity and gas evolution for the selected recipe.
3. If diluted, strip and condense acetone, test recycle water content, then adjust solids, filter and fill. Screen NRTL for acetone–water vapour equilibrium against measured data. Treat polymer as nonvolatile and validate phase inversion, dispersion stability and rheology experimentally. Equilibrium alone cannot predict particle size.
4. Meter heating or steam, cooling, agitation, vacuum power and nitrogen per tonne, including cleaning. Fuel demand and peak loads are unknown. Account for vent organics, condensate purge, coagulum and wash water. No saleable coproduct assumed. Review wetted materials, closed handling of sensitising isocyanates and corrosive amines, solvent ignition, exotherms and CO₂ relief before scale-up.

**Next deliverable for review** is a batch block flow diagram with charge
order, sampling points and separate solvent and wash streams. Example 3 [3] provides an open batch record with
NCO assay and measured solids. Verify solvent-free mixing, test neutralisation
before water addition and measure particle size for that sequence. Owner acceptance, Project updates and any
further modelling remain pending.

## Source register

1. [Polyurethanes, Ullmann’s Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a21_665.pub3), pub3, 76 pp. §3.4 p. 15, §5.3 pp. 25–26, §9 pp. 57–59, §10 pp. 60–61 and §12 p. 64. Read status from issue author only. Licensed pointer for route and application scope, no extracted design data.
2. [Green alternative cosolvents to N-methyl-2-pyrrolidone in water polyurethane dispersions](https://doi.org/10.1039/D1RA03157K), RSC Advances 11 (2021), pp. 19070–19075. [Open article](https://pmc.ncbi.nlm.nih.gov/articles/PMC9033607/), introduction, synthesis and particle results consulted in part. CC BY-NC 3.0, factual benchmarks only.
3. [US 6,855,764 B2, USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6855764), Example 3, col. 13, lines 34–67 and col. 14, lines 1–58 (formulation, acidimetric NCO monitoring, dispersion and extension). Table 3, col. 15, lines 10–14 (solids and residual NMP).
4. [JP2011174075A](https://patents.google.com/patent/JP2011174075A/en), blocked polyisocyanate examples, public English translation excerpt read for variant scope only. Facts only, no reproduction or inference of permission to practise.
