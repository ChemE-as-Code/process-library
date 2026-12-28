# Thiophene and alkylthiophenes

[Issue #1683](https://github.com/ChemE-as-Code/process-library/issues/1683) · P3 · Defined brief for review under #306 and #174. `thiophene-1` is a candidate only. Calculation maturity and review remain unassessed.

## Route decision

Choose **n-butanol and carbon disulfide** for catalytic vapour-phase cyclisation. The chapter points to this class of process, the fixed-bed study below tests this particular straight-chain C4 alcohol with CS2, and the library has a potential alcohol supplier. Feed selection is our design choice. The study establishes feasibility at bench scale only.

The earlier furan/H2S process (#1013, #1033) would require a different feed chain and imports acid gas. The chapter favours the CS2 route. Coal-tar benzol (#1253) historically supplied thiophene, but acid washing removes it from benzene and the close boiling points complicate fine-chemical recovery. Laboratory sulfurisation and ring closures lack a comparable plant basis here.

Keep the variants in US 3,822,289 separate, each with its own isomer specification. Example 3 uses 1-pentanol for 2-methylthiophene and Example 1 uses 3-methyl-1-butanol for 3-methylthiophene. Exclude 2-acetylthiophene, thiophene carboxylic and acetic acids, the aldehyde, bromothiophenes, downstream polythiophene (#1313) and tetrahydrothiophene from `thf-1` and H2S.

## Laboratory evidence

In Example 2 of US 3,822,289, equal volumes of n-butanol and CS2 made up a combined feed of 76 mL/h. The reactor held 100 mL of K2CO3-promoted chromia-alumina at 500 °C. Over 11.5 h, n-butanol conversion reached 97.5 % and thiophene molar yield was 67.5 % based on n-butanol fed.

The patent generally favours 350–650 °C and 4–8 s catalyst contact time, normally at atmospheric pressure. It recommends controlled steam/air burn-off of carbon deposits after about 12–24 h of operation. These are laboratory-scale references. Plant conditions, performance and regeneration interval remain OPEN.

## Coverage and interfaces

The [coverage register](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no dedicated thiophene producer. `pygas-hydrotreating-1` consumes thiophene as an impurity. The related issue scopes above and #891 come from the discovery record. No child proposed.

| Library entry | Connection |
| --- | --- |
| `oxo-butanols-1`, `carbon-disulfide-1` (#891) | Potential purchased feeds. Check water, isobutanol and sulfur impurities before linking. |
| `1-butene-1` | Alternative C4 supply only. Its olefin cannot replace the alcohol in the balance below. |
| `btx-1` | Reformate aromatics separation, outside the coal-tar recovery question. |
| `methanethiol-1` | Precedent for condensation, acid-gas stripping and Claus routing. Verify compatibility independently. |

## Battery limits

ASSUMED basis per tonne of distilled liquid thiophene at the product tank, calculated as pure component. Commercial assay, residual CS2, water and organics limits, delivery conditions, annual capacity, operating hours and geography are OPEN.

1. Receive separate liquid feeds, meter, vaporise and preheat. Assume neat components for bookkeeping. Plant feed ratio and actual analyses are OPEN.
2. Feed vapour to a catalytic multitubular fixed bed with controlled heat supply and removal. Assume parallel swing reactors for continuous production during short-cycle regeneration. Isolate and nitrogen-purge the offline bed for steam/air burn-off. Keep air separate from process gas.
3. Cool and condense with cooling water, separate gas and liquid, then strip dissolved gases. Wash the condensate with caustic to remove thiols as in Example 2 (NaOH with cresylic acid). Export spent caustic for treatment. Recover light CS2 and distil thiophene away from heavies (separation sequence ASSUMED). Target near-complete alcohol conversion because the patent warns that thiophene/alcohol azeotropes can hinder distillation. Verify this risk for residual n-butanol. Test CS2 recycle for impurity build-up before specifying a purge.
4. Include closed vent collection and acid-gas separation. Send H2S to external Claus sulfur recovery (`sulfur-recovery-1`, subject to acceptance), residual combustibles to controlled oxidation with sulfur oxide treatment, and regeneration exhaust to separate treatment (ASSUMED). Export heavy residues, contaminated water and spent catalyst for appropriate waste treatment. No co-product credit.
5. Import heating medium or fuel, reboiler steam, cooling water and electricity for pumps and blowers. Utility generation, feed manufacture, final waste disposal and customer use are outside. All specific duties and flow rates remain OPEN.

## Element check

One **ASSUMED** accounting reaction assigns the extra carbon and oxygen to CO and the excess hydrogen to H2 after H2S formation. This illustrates why H2S alone cannot close the balance. Actual gas speciation needs measurement.

`C4H10O + CS2 → C4H4S + H2S + CO + 2 H2`

For each species multiply its stoichiometric coefficient by its molar mass and by 1000 divided by the molar mass of thiophene. Element columns use only the corresponding atomic contributions. All entries are kg per tonne, rounded independently from unrounded calculations.

| Stream | Mass | Carbon | Sulfur |
| --- | ---: | ---: | ---: |
| In · n-butanol | 880.936 | 570.989 | 0 |
| In · CS2 | 904.933 | 142.747 | 762.186 |
| **Total in** | **1785.870** | **713.737** | **762.186** |
| Out · thiophene | 1000.000 | 570.989 | 381.093 |
| Out · H2S | 405.052 | 0 | 381.093 |
| Out · CO | 332.900 | 142.747 | 0 |
| Out · H2 | 47.918 | 0 | 0 |
| **Total out** | **1785.870** | **713.737** | **762.186** |

This benchmark counts reacted material only. At the 67.5 % molar yield in Example 2, gross n-butanol feed before purification losses is about **1.31 t per tonne of thiophene** (0.881 / 0.675), compared with 0.881 t stoichiometric. Plant per-pass and overall conversion, selectivity, purification recovery and net fresh feed after recycle remain OPEN. Do not size treatment from this table.

## Review gates

NIOSH identifies CS2 vapour ignition and neurological exposure risks and potentially fatal respiratory effects of H2S. Evaluate containment, gas detection and ignition control. The CSB refinery investigation flags wall loss in hot sulfiding service. Review metallurgy and inspection needs for the actual sulfur species and temperatures before selecting materials.

Next deliverable after human review is a **block flow diagram** with separate process and regeneration streams. Seek openly reusable plant operating data (temperature, pressure, feed ratio and space velocity), catalyst life across regeneration cycles, kinetics and measured gas, water and coke balances. Check for COS and CO2. Test an ASSUMED NRTL liquid model with a gas equation of state against measured VLE and aqueous LLE before fixing splits. Phase data, recycle closure, utility benchmarks and an independent plant balance remain missing. Project acceptance and field updates are pending. No automatic progression to a balanced PFD or 3D.

## Source register

- [US 3,822,289, Synthesis of thiophens](https://patents.google.com/patent/US3822289A/en), expired US patent. Description and Examples 1–3 support the laboratory conditions, yields, variant feeds, regeneration and separation discussion.
- [Ullmann’s, Thiophene, pub2, DOI 10.1002/14356007.a26_793.pub2](https://doi.org/10.1002/14356007.a26_793.pub2), §§3–4 pp. 659–660, §5 pp. 660–661, §6 pp. 660–668. Production reading reported in #1683, full text not independently accessed here. Wiley copyright, route context only.
- Li, Liu and Kim, [Korean Journal of Chemical Engineering 26(1), 57–63 (2009), DOI 10.1007/s11814-009-0010-4](https://doi.org/10.1007/s11814-009-0010-4). [NDLI record of the n-butanol/CS2 catalyst study](https://ndl.iitkgp.ac.in/re_document/springer_link/1234_Springer_11814/4139). Indexed abstract read for feed and reactor pairing. Springer copyright, no open licence verified.
- US CDC/NIOSH Pocket Guide entries for [carbon disulfide](https://www.cdc.gov/niosh/npg/npgd0104.html) and [hydrogen sulfide](https://www.cdc.gov/niosh/npg/npgd0337.html), hazard sections consulted. US federal work, public domain.
- [US CSB Chevron refinery investigation, PDF p. 46, printed p. 36](https://www.csb.gov/assets/1/17/chevron_final_investigation_report_2015-01-28.pdf#page=46), sulfidation discussion consulted by analogy. US federal report, public domain for agency-authored material.
- Repository coverage and issue links above, reviewed locally and via supplied issue text for scope only. Library design data CC BY 4.0, no reuse of issue prose assumed.

Atomic masses from Caleb Bell and contributors, [chemicals 1.5.2](https://pypi.org/project/chemicals/1.5.2/), MIT. Queried `chemicals.elements.periodic_table` for C, H, O and S atomic masses. All stream quantities are original calculations.
