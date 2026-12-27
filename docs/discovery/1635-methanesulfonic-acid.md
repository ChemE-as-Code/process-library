# Methanesulfonic acid

**Proposed brief for [#1635](https://github.com/ChemE-as-Code/process-library/issues/1635).** Select methanethiol via dimethyl disulfide (DMDS) with nitric acid regeneration. This keeps the requested feed boundary, avoids dependence on a large hydrochloric acid outlet and follows the industrial oxidation and separation sequence described in review R. The trade is a toxic sulfur gas outlet and a nitrogen recovery system whose losses remain unknown. Human acceptance is open. `methanesulfonic-acid` remains a candidate only.

## Gate and basis

ASSUMED global generic site (GLO), continuous operation, normalized capacity of 1 t/h of contained methanesulfonic acid (MSA). Annual throughput and operating hours remain open. The functional unit is 1 t of 100% MSA equivalent at the plant gate. R (pp. 8585, 8587) identifies 70 wt% as the usual commercial aqueous strength. ASSUMED bulk delivery at this strength gives 1000/0.70 = 1428.57 kg solution including 428.57 kg water per functional unit. Adjust blending for residual water. Pure grade is outside scope. Agree limits for sulfate, nitrate, chloride, methyl methanesulfonate and colour before specifying recovery.

ASSUMED feeds are neat pressurized liquid methanethiol, molten elemental sulfur, air, liquid water, secondary amine and aqueous nitric acid makeup. Verify actual assays, transfer conditions and conditioning duties. Include feed conditioning, reaction, internal recovery, vacuum purification, dilution, vent treatment and waste collection. Count imported utilities and all discharges. Exclude upstream supply, offsite treatment, transport and use. Send separated H₂S to site sulfur recovery without credit pending a receiving specification. An alternative is reuse in methanethiol synthesis.

## Alternatives and overlap

- **A — chlorine** (R, reactions 3–4). R reports that Arkema still used this route in 2024. Oxidize methanethiol in aqueous hydrochloric acid, then hydrolyse the intermediate. Provide HCl absorption, liquid recycle and a net acid draw. Establish chlorine breakthrough control, chloride removal, export concentration and local demand before considering this option.
- **B — DMDS** (R, production discussion following reaction 6). According to R (2024), BASF has produced MSA continuously by this route at Ludwigshafen since 2003. Couple methanethiol with sulfur using an amine promoter, disengage H₂S and distil DMDS away from polysulfides. R reports roughly 90% yield at this stage only. Oxidize DMDS with excess aqueous nitric acid. In a separate regeneration loop, recover NOx by air oxidation and water absorption, return nitric acid and treat the tail gas. Strip nitric acid, water and NOx under vacuum for recovery, then vacuum-distil MSA away from sulfate-rich residue and check ester carryover before blending.
- **C — historical** (issue route C). Photochemical methane chlorosulfonation with SO₂ and Cl₂ followed by hydrolysis bypasses methanethiol. The issue reports closure. No current operating benchmark verified.
- **Direct methane** (R, p. 8584 and local background). CH₄ + SO₃ → CH₃SO₃H avoids the sulfur coupling and NOx loop but changes the feed and requires separate evidence for initiation, methane recovery and refining.

R’s BASF process section (p. 8585) reports a DMDS:HNO₃ molar ratio of 1:5. The first vacuum column removes nitric acid, water and NOx at 180–190 °C and 95–100 mbar. The second operates at 180–190 °C and 5–10 mbar and yields 99.5% MSA before blending. These literature values carry no design approval.

The [coverage register](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no dedicated MSA production entry. [Methanethiol](https://github.com/ChemE-as-Code/process-library/tree/main/processes/methanethiol-1) is a possible supplier. [Methanesulfonyl chloride](https://github.com/ChemE-as-Code/process-library/tree/main/processes/methanesulfonyl-chloride-1) ([#159](https://github.com/ChemE-as-Code/process-library/issues/159)) consumes MSA and thionyl chloride. Feeding its output to hydrolysis would create a cycle. Keep A's chloride internal. Check water compatibility before supplying that downstream process. [#137](https://github.com/ChemE-as-Code/process-library/issues/137) covers HCl synthesis. Its absorption concept may transfer to A after contamination review.

Against the issue summaries, [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174) are trackers, the sulfoxide sibling targets another product and [#867](https://github.com/ChemE-as-Code/process-library/issues/867) covers aromatic acids. No children proposed.

The [open C1 inventory](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/chemicals-feeds-c1.yaml) activity `methanesulfonic-acid-methane-sulfur-trioxide` is a global Tier-0 proxy with stoichiometric natural gas and SO₃ and assumed electricity and steam. For matching consumers a sourced B inventory would replace that entire supply estimate per kg contained acid with actual feeds, utilities, emissions and waste treatment. Preserve direct methane as a distinct scenario and account for solution water separately. No background change here.

## Ideal reaction check

Derived from R's individual steps by atom balance. For B use NO₂ alone as an ASSUMED bookkeeping species, with complete regeneration. The resulting 10 mol HNO₃ per mol DMDS is twice the 5 mol reported by R. The actual NO/NO₂ split and acid circulation therefore differ from this idealization and require independent data.

```text
A  CH3SH + 3 Cl2 + 2 H2O → CH3SO2Cl + 5 HCl
   CH3SO2Cl + H2O → CH3SO3H + HCl
B  2 CH3SH + S → CH3SSCH3 + H2S
   CH3SSCH3 + 10 HNO3 → 2 CH3SO3H + 10 NO2 + 4 H2O
   10 NO2 + 2.5 O2 + 5 H2O → 10 HNO3
```

Sum atomic weights (W) using H 1.008, C 12.011, O 15.999, S 32.06 and Cl 35.45. Multiply each net coefficient per mole MSA by its molar mass and by 1000/96.100. Entries are kg per functional unit at ASSUMED complete conversion and selectivity, excluding air inerts, circulating solvent and blending water.

| Stream | kg/kmol | A | B |
|---|---:|---:|---:|
| CH₃SH in | 48.103 | 500.552 | 500.552 |
| Cl₂ in | 70.900 | 2213.319 | — |
| O₂ in | 31.998 | — | 416.207 |
| S in | 32.060 | — | 166.805 |
| H₂O in, net | 18.015 | 562.383 | 93.730 |
| MSA out | 96.100 | 1000 | 1000 |
| HCl out, dry equivalent | 36.458 | 2276.254 | — |
| H₂S out | 34.076 | — | 177.294 |
| Total in | | 3276.254 | 1177.294 |
| Total out | | 3276.254 | 1177.294 |

Both residuals (absolute difference divided by input) are 0% at displayed precision, within the issue's 0.5% criterion.

## Evidence needed for the next decision

After review, prepare **one block flow diagram for B** with a stream list and explicit nitrogen and water balances.

**Direct oxygen oxidation is outside route B.** US2697722A (P, Example I) feeds O₂ directly to DMDS in 41% nitric acid (1.41 mol HNO₃ to 1.67 mol DMDS). The acid acts as a catalyst and oxygen carrier. This experiment cannot establish conditions for B’s excess-HNO₃ oxidation or separate NOx regeneration. R describes Standard Oil’s air-oxidation process as obsolete, citing poor product purity and explosion hazards. Include the explosion hazard from DMDS/O₂ mixtures in the review of possible oxygen ingress or stream mixing.

Seek an integrated plant benchmark for per-pass and overall yields, catalyst life, kinetics, acid makeup, purge composition, column recoveries and specific steam, cooling, fuel and electricity use. Include air compression, vacuum generation and dilution heat. Screen an electrolyte activity model against measured aqueous acid equilibria and obtain DMDS phase splits. Require corrosion data for hot mixed acids and wet chloride service, thermal runaway tests and a containment review for toxic methanethiol, H₂S, NOx and chlorine before equipment selection. No materials, operating envelope or safety controls approved.

## Source register

Open sources read in the indicated sections. Use attributed facts and independent calculations only, with no reproduction of text or graphics.

- **R** — K. Binnemans and P. T. Jones, [Methanesulfonic acid (MSA) in clean processes and applications: a tutorial review](https://pubs.rsc.org/en/content/articlepdf/2024/gc/d4gc02031f), *Green Chemistry* 26 (2024), 8583–8614, DOI 10.1039/D4GC02031F. Read pp. 8584–8585, especially reactions 3–8 and accompanying discussion, and p. 8587 for commercial strengths. Secondary evidence.
- **P** — C. E. Johnson and W. F. Wolff, [Manufacture of sulfonic acids](https://patents.google.com/patent/US2697722A/en), US2697722A (1954). Read description and Example I. Patent experiment only, no rights assessment.
- **W** — CIAAW, [Abridged Standard Atomic Weights](https://ciaaw.org/abridged-atomic-weights.htm), online table, rows H, C, O, S and Cl read for formula calculations.
- **Issue pointers only** — *Ullmann’s Encyclopedia of Industrial Chemistry*, [Oxidation](https://doi.org/10.1002/14356007.a18_261.pub2), pub2, §2.2.15 p. 49 and [Sulfonic Acids, Aliphatic](https://doi.org/10.1002/14356007.a25_503), original, §§1–2 pp. 1–4. Issue notes reviewed, licensed chapters not consulted here. Citation only, no design inputs.
