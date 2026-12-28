# Hydroxyethylcellulose by the tert-butanol slurry process

**First model proposed for [#721](https://github.com/ChemE-as-Code/process-library/issues/721)** (tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174)): dissolving pulp is alkalised with caustic soda and etherified with ethylene oxide in aqueous tert-butanol under pressure, neutralised with acetic acid, washed with aqueous tert-butanol, dried and milled. Candidate name `hydroxyethylcellulose-1`; no process ID is reserved. This is an unreviewed brief: maturity is unassessed, and grade, capacity and wash design await agreement. Numbers in parentheses such as (1) point to the source register, which also states the reuse terms. Every design value without a source is **ASSUMED** or left **OPEN**.

## The three decisions the issue asks for

| Question | Proposal | Basis |
| --- | --- | --- |
| Feed pulp | Dissolving wood pulp, at least 95% alpha-cellulose on dry basis. Purified cotton linters are the variant for high viscosity | Both are the usual feeds (1, col. 3 l. 18–20). The 95% is **ASSUMED**; see [Feed pulp](#feed-pulp) |
| Product grade | Molar substitution (MS) 2.5, medium viscosity: 1,000 to 2,000 cP in a 1% solution, washed | **ASSUMED** inside the evidence under [Grade](#grade) |
| Washing and recovery | Aqueous tert-butanol wash and its distillation are **inside** the gate. Column bottoms with sodium acetate, glycols and dissolved polymer **leave** as effluent | **ASSUMED** split; see [Washing and recovery boundary](#washing-and-recovery-boundary) |

## Grade

MS is the average number of ethylene oxide units bound per anhydroglucose unit. It can exceed three, because each bound group carries a new hydroxyl that can react again (2, col. 1 l. 28–40).

| Property | What the sources report |
| --- | --- |
| MS of water-soluble product | About 1 and above; 1.5–2.5 preferred for most uses (2, col. 3 l. 31–37). A standard product is placed at 2.0–2.5 (4, col. 6 l. 25–26) |
| MS for good solutions | About 1.9 and up from isopropanol, 2.5 and up from tert-butanol (1, col. 1 l. 59–65) |
| Viscosity, 1% solution | From wood pulp 1,740 cP at MS 1.9; from linters 5,200–5,700 cP at MS 2.3–2.4 (1, Table I, runs without borax in tert-butanol). One commercial paint grade: about 1,000 cP (4, col. 6, Table II note b) |
| Ash, as sodium sulfate | 4.1% after seven washes of a one-stage product at MS 2.5 (3, col. 3 l. 72–74). Commercial products of 1960 held up to 8% (3, col. 2 l. 17–19) |

MS 2.5 is chosen because the selected solvent needs it. No measurement at MS 2.5 from wood pulp was found, so the viscosity class is a target to test. Ash, moisture, residual glycol, residual ethylene oxide and particle size limits are **OPEN**: no sales specification with open reuse terms was found. The pharmacopoeia monographs were not used for values.

## Feed pulp

Wood pulp gives the lower viscosity in the only side-by-side test found (1, Table I). It therefore suits a medium grade, and the library already has a dissolving pulp entry but none for linters.

The alpha-cellulose content is thinly documented. The pulp of one hydroxyethylcellulose example is given as 96.9% alpha-cellulose and 3.1% water (6, col. 31 l. 18–20). These add up to 100%, so the figure seems to count all dry matter as cellulose and is no proof of purity. The [carboxymethylcellulose brief](719-carboxymethylcellulose.md) cites linters with 99% alpha-cellulose. The purchase limit for hemicellulose, and what it does to ethylene oxide use and solution clarity, is **OPEN**. Particle size before alkalisation should be below about 1 mm (5, col. 6 l. 61–64).

## Route choice and variants

| Route | What the sources show | Decision |
| --- | --- | --- |
| Slurry in tert-butanol | About 65% of the ethylene oxide is bound (1, col. 1 l. 57–58); complete recipe including the wash (3, example 1) | **Selected**: least glycol among the slurry routes, and one solvent for reaction and wash |
| Slurry in isopropanol | About 50% bound (1, col. 1 l. 58), but clear solutions at lower MS | Variant with a lower MS and more glycol per bound group |
| Slurry in 90% tert-butanol, 10% isopropanol | 63.5% bound at MS 2.12, clear solution, no insolubles (2, Table 1, example 7) | Variant once the base case works; two alcohols in the recovery |
| Two stages with an intermediate wash | Salt is washed out at low MS. The second stage needs about a tenth of the caustic (3, col. 2 l. 50–60) and gave 0.9% ash after two washes (3, col. 4 l. 20–23) | Variant for low ash |
| Slurry with borax | 70–71% bound in tert-butanol (1, Table I) | Out of scope: adds borate to product and effluent |
| No diluent | 78–81% bound at MS 2.4 with 0.05 MPa(g) at 40 °C, in a 1.1 L reactor; purified by dialysis (6, cols. 31–32) | Out of scope: no industrial wash is shown |

## How this differs from the carboxymethylcellulose brief

The [carboxymethylcellulose brief](719-carboxymethylcellulose.md) (#719) shares the pulp, the caustic and the slurry layout. The rest is different:

| Point | Carboxymethylcellulose | Hydroxyethylcellulose |
| --- | --- | --- |
| Reagent | Chloroacetic acid, as an aqueous solution | Ethylene oxide, liquefied under pressure |
| Role of caustic | Consumed by the reaction | Catalyst and swelling agent; all of it is neutralised afterwards |
| Salt | Sodium chloride from the reagent | Salt of the neutralising acid only, here sodium acetate |
| Organic by-product | Sodium glycolate | Ethylene glycol and polyglycols |
| Wash | 75–80% methanol in the cited patents | Aqueous methanol or ethanol dissolve the product above MS 1 (3, col. 1 l. 42–49); acetone or tert-butanol mixtures are used |
| Unwashed grade | Sold as technical grade | Not proposed; most uses need purification (3, col. 1 l. 30–32) |

## Overlap with the library

A search of `coverage.yaml`, `chemicals/`, `lci/` and `processes/` for hydroxyethylcellulose, in one or two words, found nothing. `lci/open/chemicals-organics-b3.yaml` has two cellulose ether estimates, `carboxymethylcellulose-sodium-monochloroacetic` and `methyl-cellulose-chloromethane`. It has no ethylcellulose entry. A hydroxyethylcellulose entry would stand beside these two. Their steam, electricity and solvent figures are ASSUMED there and are not evidence here.

| Existing entry or issue | Relation to this brief |
| --- | --- |
| `ethylene-oxide-1` | **Feed.** 99.998 wt% ethylene oxide, chilled to 283 K |
| `chlor-alkali-1` | **Feed.** 50 wt% caustic soda |
| `tert-butanol-1` | **Feed.** Solvent make-up at 99.96 wt%. Its records cite the azeotrope with water at 88.24 wt% alcohol, the value used below. The 88.9 wt% of its recycle is an ASSUMED column overhead, not the azeotrope |
| `acetic-acid-1` | **Feed.** Neutralising acid |
| `pulp-dissolving` in `lci/open/pulp-paper.yaml` | **Feed for a first inventory.** An ASSUMED multiple of `kraft-pulp-1`, not a modelled process |
| `kraft-pulp-1` | **Comparison.** Paper-grade pulp with 76% cellulose in its dataset; not a direct feed |
| `ethylene-glycol-1` | **Comparison** for glycol recovery; no credit is assumed |
| `isopropanol-1`, `acetone-1`, `nitric-acid-1` | Feeds of variants only |
| [Methylcellulose brief](720-methylcellulose-ethers.md) (#720) | Covers hydroxyethyl methylcellulose, a mixed ether that is washed with hot water. That wash does not work here |
| [#898](https://github.com/ChemE-as-Code/process-library/issues/898) cellulose, [#900](https://github.com/ChemE-as-Code/process-library/issues/900) cellulose ethers | Upstream pulp and parent group |

## Proposed basis and battery limits

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t of hydroxyethylcellulose at MS 2.5, counted as 100% dry polymer, at the plant gate | **ASSUMED** |
| Capacity, operating time, site | **OPEN** | No plant data with open reuse terms was found. A US rule of 2020 confirms commercial production (7, p. 39986) |
| Operation | Batch pressure reactors; continuous wash, distillation and drying | **ASSUMED**. The usual processes for the water-soluble product are batch slurries; a continuous one is patented (5) |
| Included | Pulp milling, ethylene oxide day storage and dosing, alkalisation, etherification, neutralisation, separation, wash, solvent stripping, drying, milling, dust filters, tert-butanol distillation, vent treatment | **ASSUMED** split |
| Excluded | Manufacture of pulp, ethylene oxide, caustic, acid and alcohol; effluent treatment after the gate; glyoxal surface treatment; packing, distribution, use | **ASSUMED** |

**First flowsheet.** Mill → alkalisation → pressure etherification → cooling and neutralisation → centrifuge → counter-current wash → solvent stripper → dryer → mill and screen. Mother liquor and spent wash go to the tert-butanol column.

### Washing and recovery boundary

The step order follows (5, col. 8 l. 13–31): neutralise, centrifuge, wash with aqueous organic solvent, dry, and redistil the solvent.

| Stream | Where it goes |
| --- | --- |
| Aqueous tert-butanol, at best the azeotrope | Column overhead, **recycled inside** the gate to the wash, diluted with water, and to the reactor. The reactor share may need drying; see [Open points](#open-points) |
| Sodium acetate, polyglycols, dissolved polymer, water | Column bottoms, **leave** as effluent. High-boiling and non-volatile compounds stay in the residue (8, col. 1 l. 59–66) |
| Ethylene glycol | **ASSUMED** to leave with the bottoms. One source lists it with the distilled low boilers (8, col. 5 l. 29–38), so the split must be checked |
| Unreacted ethylene oxide, solvent vapour | Vent treatment **inside** the gate; the treated vent leaves |
| Dissolved polymer | Counted in the effluent. Ultrafiltration of the still bottoms is known for a related ether (8, col. 5 l. 39–53) and is a variant |

## Operating conditions reported

These are laboratory or pilot values unless noted. They are evidence, not design values. Ratios are per kg of cellulose as weighed in the source.

| Step | One stage, tert-butanol (3, example 1, col. 3 l. 63–74) | One stage, tert-butanol, with borax and a control without (1, example 1, col. 4 l. 5–19) | Alcohol mixtures (2, col. 2 l. 28–41) |
| --- | --- | --- | --- |
| Solvent | 12.1 kg | 9.8 kg (calculated) | 10.4 kg |
| Water | 1.6 kg with the caustic (calculated) | 1.6 kg (calculated) | 1.8 kg |
| NaOH | 0.30 kg (calculated) | 0.34 kg (calculated) | 0.32 kg |
| Alkalisation | 30 min | 60 min, under nitrogen | 30 °C, 30 min |
| Ethylene oxide | 1.3 kg | 0.74 kg (calculated) | 0.68–1.12 kg (Table 1) |
| Etherification | 50–60 °C, 4.5 h | 45 °C for 1 h, then 60–65 °C for 2 h | 50 °C for 90 min, then 80 °C for 30 min |
| Neutralisation | Propionic acid | Acid not named | Acid not named |
| Wash | Seven times 8.5 kg of 80% tert-butanol | Three times 80% acetone, then pure acetone | 80% acetone, then pure acetone |
| Drying | Not described | Temperature not given | Preferably below about 90 °C (col. 3 l. 73–75) |

**Pressure.** The recipes above give none. A related batch with a hydrophobic modifier, 1.5 kg of ethylene oxide per kg and a tert-butanol–acetone solvent reached 20 psig (1.4 bar(g)) at 60 °C and fell to 9 psig (0.6 bar(g)) at 75 °C (1, col. 5 l. 12–19). The continuous process claims up to about 3 bar(g) at up to 40 °C and up to about 10 bar(g) in the hot tube reactor (5, col. 5 l. 25–38). The design pressure must come from the vapour pressure of the mixture and a relief study. **OPEN.**

## Mass balance per tonne

Etherification, for one anhydroglucose unit at MS *x*:

C6H10O5 + *x* C2H4O → C6H10O5(C2H4O)x

Side reactions of ethylene oxide with water:

C2H4O + H2O → C2H6O2 (ethylene glycol)

2 C2H4O + H2O → C4H10O3 (diethylene glycol)

Neutralisation: NaOH + CH3COOH → CH3COONa + H2O

Atomic masses are those of the MIT-licensed `chemicals` library (11).

1. The repeat unit at MS 2.5 is 162.1406 + 2.5 × 44.0526 = 272.2720 kg/kmol.
2. Cellulose units per tonne: 1000 / 272.2720 = 3.6728 kmol. Bound ethylene oxide: 2.5 × 3.6728 = 9.1820 kmol.
3. **ASSUMED** ethylene oxide efficiency 65%, the general value for tert-butanol in (1). Charged: 9.1820 / 0.65 = 14.1261 kmol. Lost: 4.9442 kmol.
4. **ASSUMED** all lost ethylene oxide ends as glycols, half of it (by moles) as ethylene glycol and half as diethylene glycol: 2.4721 and 1.2360 kmol. They take up 3.7081 kmol of water.
5. NaOH at 0.32 kg per kg cellulose (2): 595.510 × 0.32 = 190.563 kg, or 4.7644 kmol. Acetic acid, sodium acetate and water of neutralisation are the same number of kmol.

| Component | Molar mass, kg/kmol | 100% efficiency, kg | 65% efficiency, kg |
| --- | ---: | ---: | ---: |
| *In* | | | |
| Cellulose, C6H10O5 | 162.1406 | 595.510 | 595.510 |
| Ethylene oxide | 44.0526 | 404.490 | 622.293 |
| NaOH | 39.9971 | 190.563 | 190.563 |
| Acetic acid | 60.0520 | 286.113 | 286.113 |
| Water taken up by the glycols | 18.0153 | 0.000 | 66.803 |
| **Total in** | | **1476.676** | **1761.281** |
| *Out* | | | |
| Hydroxyethylcellulose, MS 2.5 | 272.2720 | 1000.000 | 1000.000 |
| Ethylene glycol | 62.0678 | 0.000 | 153.436 |
| Diethylene glycol | 106.1204 | 0.000 | 131.169 |
| Sodium acetate | 82.0338 | 390.844 | 390.844 |
| Water of neutralisation | 18.0153 | 85.832 | 85.832 |
| **Total out** | | **1476.676** | **1761.281** |

Both cases close to **0.000 kg**, from unrounded values; displayed entries may differ from the totals in the last digit. **ASSUMED** in both: pure cellulose, no polymer loss, no unreacted or vented ethylene oxide, exact neutralisation and a salt-free product. Solvent, slurry water and wash water are left out. This checks the stoichiometry only.

**What the sources do not give:** the split between ethylene glycol, diethylene glycol and higher glycols, ethers formed with the alcohol solvent, unreacted ethylene oxide, the acid dose, polymer losses in the wash, and the composition of the effluent. They name the by-products (3, col. 1 l. 37–41; 8, col. 1 l. 45–50) but not their amounts.

**What follows from it (65% case):**

- Of each tonne of ethylene oxide bought, 350 kg becomes glycol. The glycols weigh 285 kg/t of product. With ethylene glycol alone they would be 307 kg/t, with diethylene glycol alone 262 kg/t.
- The wash must handle 391 kg of sodium acetate per tonne. Leaving 4.1% ash, as in example 1 of (3), means about 50 kg of acetate stays and 87% is removed. An ash of 1% would need about 97%.
- Complete oxidation takes 396 kg of oxygen for the glycols, whatever their split, and 305 kg for the acetate. This is a calculated floor for the effluent, before any alcohol or polymer.
- With nitric instead of acetic acid, the same caustic gives 405 kg of sodium nitrate; with hydrochloric acid, 278 kg of sodium chloride. That removes the oxygen demand of the acetate but adds nitrate or chloride to effluent and product. Both acids are named as options (4, col. 3 l. 17–21).

### Efficiency and its range

| Source | MS | Efficiency |
| --- | ---: | ---: |
| 1, runs without borax in tert-butanol (Table I) | 1.9–2.4 | 65–67% |
| 1, runs without borax in isopropanol (Table I) | 1.8–1.9 | 46–48% |
| 2, example 1, tert-butanol (Table 1) | 1.67 | 66.8% |
| 2, example 6, isopropanol (Table 1) | 2.05 | 49.7% |
| 3, example 1, tert-butanol | 2.5 | 52% (calculated, air-dry linters as pure cellulose) |

Recalculating examples 1, 6 and 7 of (2) from their charges reproduces the reported 66.8, 49.7 and 63.5%, so the definition used here matches.

The 65% may be optimistic: the one recipe at exactly MS 2.5 gives only about 52%. Vary it from 50 to 70%: ethylene oxide then runs from 809 to 578 kg/t and the glycols from 529 to 227 kg/t. This is the most important number to settle.

## Open points

**Wash ratio.** Example 1 of (3) uses 59.5 kg of 80% tert-butanol per kg of cellulose, or 35 kg per kg of product (calculated), and still leaves 4.1% ash. It is a batch wash with fresh solvent each time. A counter-current wash should need much less, but salt solubility, cake liquor content, swelling and stage efficiency are missing.

**Distillation duty.** Boiling up the alcohol of that wash as azeotrope (88.24 wt% alcohol) takes about 24 MJ per kg of product, with **ASSUMED** latent heats of 0.53 MJ/kg for tert-butanol and 2.4 MJ/kg for water, without reflux or slurry solvent. The batch wash is therefore no design basis. No measured steam, power or cooling use was found.

**Solvent losses.** Slurry (9.8 kg per kg cellulose) and batch wash together circulate about 34 kg of tert-butanol per kg of product. Each percent lost per pass would be about 340 kg/t. No recovery figure with open reuse terms was found.

**Water balance of the loop.** The azeotrope, 88.24 wt% alcohol (12), carries 0.133 kg of water per kg of alcohol. The table assumes that all reactor solvent is recycled at this composition, with 50 wt% caustic and pulp with an **ASSUMED** 7% moisture. All figures are calculated, in kg per kg of cellulose.

| Water to the reactor | Slurry ratio of (1), 9.75 kg alcohol | Slurry ratio of (3), 12.1 kg alcohol |
| --- | ---: | ---: |
| With the recycled azeotrope | 1.30 | 1.61 |
| With 50 wt% caustic | 0.34 | 0.30 |
| With the pulp | 0.08 | 0.07 |
| **Total** | **1.72** | **1.98** |
| Water in the recipe | 1.60 | 1.60 |
| Excess | 0.11 (7%) | 0.38 (24%) |
| Alcohol content of the recycle that would match the recipe | 89.1 wt% | 90.8 wt% |

Azeotrope recycle therefore overshoots the water of both recipes. It would match that of (1) only below about 8.9 kg of alcohol per kg of cellulose, less than either recipe uses. The 88.9 wt% overhead of `tert-butanol-1` is no way out: its column feed holds less water than the azeotrope, while spent wash at 80% alcohol or less holds more, so simple distillation here gives the azeotrope at best. **It is not shown that solvent drying can be avoided.** It could be if tests at MS 2.5 accept the extra water without losing too much ethylene oxide to glycols, or if a leaner slurry, stronger caustic or drier pulp works. Otherwise part of the recycle must be dried or replaced by dry alcohol. Until then, carry a drying step as an option; its energy is not in the duty above. Confirm the balance with a vapour–liquid model that includes sodium acetate (**ASSUMED** starting point: electrolyte NRTL).

**Effluent.** Water volume, glycol recovery, biodegradability in the salt load and discharge limits are open. No credit is assumed for glycol or acetate.

**Product losses and dust.** Dissolved low-molecular polymer, fines and milling dust are not quantified. The balance counts none.

**Data not found.** Kinetics of etherification and hydrolysis with open terms, reaction enthalpy, cake liquor retention, drying isotherms, and viscosity against pulp chain length at MS 2.5.

## Hazards

**Not assessed.** No hazard study was made, and the points below are not a complete list.

- **Fire and decomposition.** US workplace rules list ethylene oxide with a flash point below 0 °F (−18 °C), flammable limits of 3 to 100% by volume in air, and violent decomposition above 800 °F (about 427 °C) (9, appendix B, section II). An upper limit of 100% means that excluding air alone does not make the vapour safe.
- **Pressure.** Ethylene oxide boils at 10.7 °C at atmospheric pressure (9, appendix B, section I), well below the reactor temperatures reported above. Its phase in the reactor is not fixed by temperature alone: how much is dissolved in the slurry, present as a separate liquid or in the vapour space depends on the pressure and on the composition of the mixture, and changes as it is dosed and consumed. This needs a vapour–liquid equilibrium calculation for the actual mixture. Runaway reaction with caustic and water, relief sizing and the dosing rate are open. Example 1 of (1) adds all of it within five minutes (col. 4 l. 10–12), which says nothing about safe dosing at plant scale.
- **Health.** The US EPA characterises it as carcinogenic to humans by inhalation (10). The US workplace limits are 1 ppm over eight hours and 5 ppm over 15 minutes (9, paragraph c).
- **Emissions.** In its 2020 review of US cellulose ether plants, the EPA named ethylene oxide from process equipment making hydroxyethylcellulose as the driver of the highest cancer risk of the source category. It put that risk at 80 in 1 million (7, p. 39986). Holding ponds, tanks and unloading were named as further sources outside the category. Vents, leaks, effluent and unloading all belong in the first design.
- **Others to resolve.** Tert-butanol vapour in centrifuging and drying, combustible cellulose and product dust, residual ethylene oxide in cake and dryer exhaust, and heat release during alkalisation and neutralisation.

## Next deliverable

A block flow diagram with the tert-butanol loop, and a component balance that closes on alcohol, water, acetate, glycols and ethylene oxide. Check the reactor against Table I of (1) and the wash against example 1 of (3). First agree on the grade (MS 2.5, medium viscosity), the pulp, the neutralising acid, the ash limit and the capacity. Settle the efficiency at MS 2.5 before any inventory. No 3D work is proposed.

## Source register

**Numerical sources**

1. Majewicz and Ropp (Hercules), [US 4,298,728, Method of preparing hydroxyethyl ethers of cellulose](https://patents.google.com/patent/US4298728A/en), 1981. Description, examples and Table I read in the scan. Reuse: see the patent note.
2. Stidham (Hercules), [US 3,287,353, Dispersants used in the preparation of hydroxyethyl cellulose](https://patents.google.com/patent/US3287353A/en), 1966. Description and Table 1 read in the scan. Reuse: see the patent note.
3. Klug (Hercules Powder), [US 3,131,176, Manufacture of water-soluble hydroxyalkyl cellulose ethers](https://patents.google.com/patent/US3131176A/en), 1964. Columns 1 to 4 read in the scan. Reuse: see the patent note.
4. Union Carbide, [US 4,084,060, Process for the synthesis of hydroxyethyl cellulose with improved resistance to enzyme catalyzed hydrolysis](https://patents.google.com/patent/US4084060A/en), 1978. Columns 1 to 6 read in part in the scan. Reuse: see the patent note.
5. Hoechst, [US 4,310,663, Continuous process for producing water-soluble hydroxyalkyl cellulose and related ethers](https://patents.google.com/patent/US4310663A/en), 1982. Columns 5 to 10 read in the scan. Reuse: see the patent note.
6. Kao, [US 9,416,198, Method for producing alkali cellulose](https://patents.google.com/patent/US9416198B2/en), 2016. Example 16 and comparative example 7 read in the scan. Reuse: see the patent note; this patent may still be in force.
7. US Environmental Protection Agency, [85 FR 39980](https://www.govinfo.gov/content/pkg/FR-2020-07-02/html/2020-05901.htm), final rule on cellulose products manufacturing, 2 July 2020. Read in part. Public domain.
8. Hoechst, [US 4,672,113, Process for purifying aqueous distillation residues during the treatment of liquids in the preparation of cellulose ethers](https://patents.google.com/patent/US4672113A/en), 1987. Columns 1, 2, 5 and 6 read in the scan. Used for stream destinations only. Reuse: see the patent note.
9. US Occupational Safety and Health Administration, [29 CFR 1910.1047, Ethylene oxide](https://www.ecfr.gov/current/title-29/section-1910.1047), paragraph (c), 2023 edition read, for the exposure limits; and its [appendix B, Substance Technical Guidelines for Ethylene Oxide](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1047AppB), for the physical properties (section I) and fire hazards (section II). US federal regulation, public domain.
10. US Environmental Protection Agency, [IRIS summary for ethylene oxide](https://iris.epa.gov/static/pdfs/1025_summary.pdf), inhalation carcinogenicity. Read in part. Public domain.
11. C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, `chemicals.elements.periodic_table`. [MIT licence](https://github.com/CalebBell/chemicals/blob/master/LICENSE.txt).

Patent note: the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that the text of a US patent is typically not subject to copyright restrictions, except where it carries a notice under 37 CFR 1.71(d). No such notice was seen in the parts read. Only facts are used, and nothing here is a licence to practise. By their dates, all patents listed except (6) are past their term.

**Library records**

12. `coverage.yaml`, `lci/open/chemicals-organics-b3.yaml`, `lci/open/pulp-paper.yaml` and the process folders named above, at the time of writing. Data under CC BY 4.0. Feed strengths are quoted from these. The azeotrope composition, 11.76 wt% water, is the value `tert-butanol-1` (D-007) takes from `potassium-tert-butoxide-1`, which cites Hüls, [US 5,053,560](https://patents.google.com/patent/US5053560A/en), 1991.

**Scope pointers, not used for values**

13. [Cellulose Ethers, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a05_461.pub2), the [Kirk-Othmer chapter](https://doi.org/10.1002/0471238961.0305121213011005.a01) and the [Chemical Economics Handbook abstract](https://www.spglobal.com/content/dam/spglobal/ci/en/documents/products/pdf/CI_0325_Global_CEH_Cellulose_Ethers_Abstract.pdf), all listed in #721. All rights reserved; not accessed for this brief.
