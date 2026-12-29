# Metal matrix composites: stir-cast aluminium with silicon carbide particles

**Unreviewed discovery brief for [#1083](https://github.com/ChemE-as-Code/process-library/issues/1083) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Calculation maturity and review: **not assessed**.

**Recommendation: model one tonne of foundry ingot made of an aluminium alloy with 10% silicon and 20 vol% silicon carbide (SiC) particles, mixed under vacuum in an induction-heated vessel.** The composition is that of a commercial grade, Duralcan F3N.20S [1]. It was made at Alcan's Dubuc Works in Quebec, which had 16,000 t/a of composite capacity in 1992 [2].

Numbers in brackets point to the [source register](#source-register). Patent locations are column:line. **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks missing data.

**Main results, per tonne of accepted ingot:**

- **Feeds:** 785 kg of alloy metal and 234 kg of SiC (*calculated*, with ASSUMED losses).
- **Heat:** 1.20 GJ in theory to melt the metal and heat the SiC (*calculated*).
- **Gaps:** no open source gives this plant's yield, reject rate, dross or measured energy. Whether the grade is still made is also OPEN.

## Routes and evidence of scale

| Route | Named producer | Scale | Decision |
| --- | --- | --- | --- |
| **Stir casting under vacuum** | Alcan, later Rio Tinto Alcan, Dubuc Works, Chicoutimi [1, p. 3-12] | 16,000 t/a composite capacity in 1992 [2, Table 1.5]. A 14,000 lb (6.35 t) batch is described [3, 7:26–33] | **Selected** |
| Pressure infiltration of a SiC preform | CPS Technologies, Norton, Massachusetts [4, p. 1] | Thousands of parts per week [4, p. 2]. Tonnage **OPEN** | Not selected: makes net-shape parts, with 30–63 vol% reinforcement [4, p. 1] |
| Powder metallurgy: mechanical alloying, then hot isostatic pressing | Materion Aerospace Metal Composites, Farnborough, UK [5, pp. 1–2] | Commercial grade with 15 vol% SiC sold as billet, forgings and extrusions [6]. Tonnage **OPEN** | Not selected: needs alloy powder, with no open plant data |

**Why stir casting.** It is the only route here with a sourced plant capacity, batch size and batch time. Its product is a plain ingot, so the boundary is simple.

**The capacity is historical.** In 2005 the site listed 27,000 t/a, but 23,000 t/a of that was a line for busbar. The other 4,000 t/a was a casting pit shared by lithium alloys, automotive products and composites [2, Table 1.5]. A 2015 die-casting standard still names the site as the producer [1, p. 3-12]. Later production is **OPEN**.

## Product and boundary

| Item | Reference case | Basis |
| --- | --- | --- |
| Functional unit | 1 t of accepted composite foundry ingot at the plant gate | Proposed |
| Matrix, wt% | 10.0 Si, 1.0 Fe, 0.65 Mn, 0.60 Mg, balance (87.75) Al | Midpoints of the F3N.20S ranges [1, p. 3-13]. Impurities left out |
| Reinforcement | 20 vol% SiC particles, not fibres or whiskers | [1, p. 3-13] |
| Particle size | 10–20 µm | **ASSUMED** from a lecture on a similar alloy [7, slides 13–15]. The size used in F3N.20S is **OPEN** |
| Capacity | 16,000 t/a over 8,000 h/a, or 2.0 t/h | Capacity from [2]; hours **ASSUMED** |

**Inside:** drying the SiC, melting and alloying, gas treatment, adding and mixing the SiC, ingot casting, inspection, and return of rejected ingot.

**Outside:** making the metals and SiC, grinding and sizing the SiC, remelting at the customer's foundry, shaped casting, heat treatment and machining.

### From volume to mass fraction

Densities in g/cm³ are SiC 3.23, Al 2.70 and Si 2.33 [8], and Fe 7.87, Mn 7.3 and Mg 1.74 [9]. Volumes are ASSUMED to add without voids.

- Matrix: 100 / (87.75/2.70 + 10/2.33 + 1/7.87 + 0.65/7.3 + 0.60/1.74) = **2.677**
- Composite: 0.20 × 3.23 + 0.80 × 2.677 = 0.646 + 2.142 = **2.788**
- SiC mass fraction: 0.646 / 2.788 = **23.17 wt%**

**Check:** the standard lists 2.71 for this grade [1, p. 3-14], 2.8% below our value. With that density the SiC fraction would be 0.646 / 2.71 = 23.8 wt%. Voids or rounded data could explain the gap. The cause is OPEN.

## Process steps

| Step | Conditions | Source |
| --- | --- | --- |
| 1. Dry the SiC | 200 °C | Laboratory example [10, 7:5–6] |
| 2. Melt and alloy | Induction furnace inside a vacuum vessel; melt is also degassed | [3, 6:12–13] |
| 3. Evacuate | 1–5 torr. Staying above 0.1–1 torr limits magnesium loss | [3, 6:37] |
| 4. Add SiC | Impeller at 400–500 rpm; 60–75 min for a 6.35 t batch | [3, 6:56 and 7:26–30] |
| 5. Mix | Up to about 60 min more | [3, 7:30–31] |
| 6. Cast | Vent the vessel, then cast ingot | [3, 7:31–33] |

**Melt temperature: 718 °C (1,325 °F), ASSUMED for the model.**

**Batches.** At an ASSUMED 96% accepted yield, a batch gives 6.35 × 0.96 = 6.10 t. The plant then needs 2,625 batches a year, one every 3.0 h (*calculated*). Adding and mixing SiC alone take up to 2.25 h. One vessel leaves only 0.8 h for everything else, so the number of vessels is OPEN.

## Wetting and the carbide reaction

Molten aluminium attacks SiC: 4 Al + 3 SiC → Al₄C₃ + 3 Si. The carbide makes the remelted composite less fluid and harms its properties [11, 5:13–18; 12, 3:53–58]. Two limits control it.

| Limit | Value | Source |
| --- | --- | --- |
| Silicon in the matrix | Above about 8.5 wt% the carbide is much reduced; above about 9.5 wt% none forms | [11, 5:13–18] |
| Same alloy type with 7 wt% Si | Acceptable for about 1 h near 718 °C, but not for 24 h at 788 °C (1,450 °F) | [11, 4:52–64] |
| Temperature when treating returns with 7 wt% Si | No more than 750 °C | [12, 3:53–56] |
| SiC content | Above about 35 vol% the melt is too viscous to cast | [11, 4:26–28] |

**The selected matrix has 10 wt% Si, so it meets the 9.5 wt% limit.** That margin matters because customers remelt the ingot and may hold it for up to 24 hours [11, 2:8–12]. Both silicon limits are findings in the producer's own patent.

**Wetting.** An early patent gives 680–725 °C as the best mixing range. Hotter melt wets SiC faster but oxidises faster too [10, 4:3–5 and 4:59]. Vacuum and high shear remove the gas film around the particles [3, 2:28–40].

**Pre-oxidising the SiC is not in the base case.** Roasting in air at 800–1,300 °C forms a protective silica layer [13, 4:49–53]. It helps most in low-silicon alloys [13, 10:29–32].

**Size of the effect** (*calculated*): if 1% of the SiC in a tonne of ingot reacted (2.32 kg), it would use 2.08 kg of Al and form 2.77 kg of Al₄C₃ and 1.62 kg of Si. This is an illustration, not a prediction.

## Balance per tonne of accepted ingot

**No plant balance was found.** These ASSUMED values close the case:

- **Rejects: 4% of cast ingot**, all returned to the mixing vessel. This matches the 96% typical yield of ordinary secondary aluminium casting [14, p. 77]. It is not composite data.
- **Metal loss: 2% of the metal in the vessel.** The range for ordinary aluminium melting is 1–8% [14, p. 73].
- **SiC loss: 1% of the SiC in the vessel.** No source.
- Lost metal has the matrix composition.

| Flow, kg | Metal | SiC | Total |
| --- | ---: | ---: | ---: |
| Fresh feed | 784.6 | 234.1 | 1,018.8 |
| Returned rejects | 32.0 | 9.7 | 41.7 |
| **Into the vessel** | **816.6** | **243.8** | **1,060.4** |
| To dross and dust | 16.3 | 2.4 | 18.8 |
| Rejected ingot | 32.0 | 9.7 | 41.7 |
| **Accepted ingot** | **768.3** | **231.7** | **1,000.0** |

Totals may differ by 0.1 because of rounding.

**Arithmetic.** Metal: 768.3 / 0.96 = 800.3 cast; 800.3 / 0.98 = 816.6 into the vessel. SiC: 231.7 / 0.96 = 241.4 cast; 241.4 / 0.99 = 243.8 into the vessel.

| Fresh metal, kg | Al | Si | Fe | Mn | Mg |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pure-element equivalent | 688.5 | 78.5 | 7.8 | 5.1 | 4.7 |

The form of the iron and manganese additions (master alloy or other) is OPEN.

**Open residuals.** The two balances close only because the losses are assumed. They leave out:

- **Oxygen in the dross.** If all the lost aluminium (14.3 kg) became Al₂O₃, it would take up 12.7 kg of oxygen (*calculated* upper bound). The real dross mass is OPEN.
- **Extra magnesium loss** by evaporation and oxidation.
- **Transfer between metal and SiC** through the carbide reaction.
- **Metal and SiC left in the vessel** between batches.

**Sensitivity.** Metal loss of 1% or 8% changes fresh metal to 776 or 838 kg. If no rejects were returned, fresh feed would be 817 kg of metal and 244 kg of SiC.

**Process gas.** Plant use is OPEN. A laboratory batch of 2.06 kg of metal took 100 cm³/min of argon for 15 min [10, 7:15–25]. Scaled by mass this is about 0.6 m³, or 1 kg, per tonne of ingot (*calculated*, gas at 0 °C and 1 atm ASSUMED). It does not cover purging a large vessel.

## Reinforced scrap

| Scrap | Destination | Evidence |
| --- | --- | --- |
| Rejected ingot in the plant | Back to the mixing vessel | Shown for wrought composite scrap [15, abstract]. **ASSUMED** to work for this foundry grade |
| Gates and risers from customers | Gas treatment, then reuse as composite | Confirmed at commercial foundries [15, abstract]. Outside the boundary |
| Scrap no longer fit for reuse | Rotary salt furnace, which separates the SiC from the metal | Large trials reported [15, abstract]. Recovery and salt use **OPEN** |

**Customer returns are large.** Permanent-mould casting may lose 40–70% of the incoming metal, much of it as gates and risers [12, 4:20–25]. Keep this loss out of the ingot plant's balance.

**Avoid copying the patent's gas.** Its example treats 300 kg with argon containing 15% SF₆, at 6 L/min for 10 min [12, 5:22–35]. That is 30 L of SF₆ per tonne treated (*calculated*). SF₆ is a strong greenhouse gas. The patent also allows chlorine, which is toxic. A present-day treatment is OPEN.

## Energy

**Theoretical heat, 25 °C to 718 °C** (*calculated* from NIST heat-capacity equations [16]):

| Material in the vessel | kg | MJ/kg | MJ |
| --- | ---: | ---: | ---: |
| Aluminium, with Fe, Mn and Mg counted as Al | 735.0 | 1.131 | 831 |
| Silicon, as liquid | 81.7 | 2.397 | 196 |
| SiC, solid | 243.8 | 0.713 | 174 |
| **Total** | | | **1,201 MJ = 334 kWh** |

Heat of mixing is neglected. Hot metal from a smelter would lower the total.

**Plant energy is OPEN.** Two figures for ordinary aluminium give a sense of scale and must not be added together:

- Induction furnaces are typically over 90% efficient [14, p. 75]. At 90%, melting would take 334 / 0.90 = **371 kWh per tonne** (*calculated*). Stirring, vacuum pumps, holding and SiC drying are extra and OPEN.
- Secondary ingot casting used about 2.5 kWh per kg in the United States, mostly from fuel [14, p. 77]. This covers whole plants without composite mixing.

## Library feeds and neighbouring briefs

| Feed | Fit |
| --- | --- |
| [`aluminium-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/aluminium-1) | **Good.** Supplies unalloyed ingot. The case needs about 11,000 t/a |
| [`silicon-carbide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/silicon-carbide-1) | **Not directly usable.** Supplies crushed crude SiC at 98 wt%. Milling, purifying and sizing to 10–20 µm are missing. The 3,750 t/a needed is 9% of its 40,000 t/a |
| [`silicon-metal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/silicon-metal-1) | **Likely.** Supplies metallurgical-grade silicon; check its iron against the alloy limit |
| [`alumina-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/alumina-1) | **Not used.** Alumina particles belong to the wrought composite grades [15, abstract]. This process makes smelter-grade alumina, and its fit as reinforcement is OPEN |
| Magnesium, manganese and iron | No library process supplies the alloying form. Primary magnesium is covered by the [#787 brief](787-primary-magnesium.md) |

**Scope limits:**

- [**#841, aluminium alloys**](841-aluminium-alloys.md) ends at unreinforced ingot from scrap. That metal could feed this process if its copper and zinc are low enough. AlSi9Cu3 is not suitable, because this grade allows at most 0.20 wt% Cu [1, p. 3-13].
- [**#962, cermets**](962-cermets.md) and [**#1609, cemented carbides**](1609-cemented-carbides.md) cover hard phases with a small share of cobalt binder, made by pressing and sintering powder. Here metal is the main phase and is cast from the melt.

## Hazards

| Hazard | What to control |
| --- | --- |
| Molten metal and water | Water carried into molten metal can cause an explosion, most often from wet scrap in a furnace [17]. Dry the returns, SiC, tools and moulds |
| SiC dust | US limits as 8-hour averages: 5 mg/m³ respirable (NIOSH and OSHA), and 10 (NIOSH) or 15 mg/m³ (OSHA) total dust [8]. Enclose the feeder and extract dust |
| SiC fibres and whiskers | IARC rates whiskers as probably carcinogenic (Group 2A) and fibrous SiC as possibly carcinogenic (Group 2B). Work at the Acheson furnace, upstream, is Group 1 [18, Section 6]. **Specify particles only, and ask suppliers for the fibre content** |
| Aluminium powder | Only in the powder route. It can ignite with halogens [8] and react with air [10, 2:20–22] |
| Dross with aluminium carbide | The carbide reacts with water: Al₄C₃ + 12 H₂O → 4 Al(OH)₃ + 3 CH₄ (textbook reaction, no source read). Keep dross dry and ventilated. The amount of carbide is OPEN |

## Open points

1. **Present production:** whether any plant still makes this grade, and how much.
2. **Yield:** reject rate, dross mass and SiC loss, measured on one plant over the same period.
3. **Particles:** size range, purity and fibre content of the SiC, and the milling step that supplies it.
4. **Energy:** metered electricity for melting, stirring, vacuum and holding.
5. **Batch cycle:** full cycle time and number of vessels.
6. **Gas:** argon per batch and a treatment without SF₆.
7. **Scrap:** how often rejects can be returned before the metal and SiC must be separated.

**Recommended next step.** Ask a producer or a foundry that uses the ingot for one batch record: weights in and out, dross, rejects, cycle time and electricity. **Keep the issue at P3 until such a record exists.** If it cannot be found, a concept model can use the assumed losses above, clearly marked. SiC milling and sizing should be defined first.

## Source register

Accessed 2026-12-29. Only single facts are used, in our own words. No text, tables or figures are reproduced. "Facts only" means that no licence to reproduce the source was found.

1. North American Die Casting Association, [*Product Specification Standards for Die Castings*, 2015](http://fortrecoveryindustries.com/wp-content/uploads/2016/04/A-3-1.pdf), pp. 3-12 to 3-14. Copyright; facts only.
2. M.-U. Proulx, [*Le Complexe Jonquière dans l'industrie mondiale de l'aluminium*, chapter 1](https://constellation.uqac.ca/id/eprint/1853/2/030268595T2.pdf), Université du Québec à Chicoutimi, 2010, pp. 1-23 and 1-24. It cites Alcan's press guides of 1993 and 2006. Copyright; facts only.
3. [US 6,106,588](https://patents.google.com/patent/US6106588A/en), mixing at atmospheric pressure. Its background section describes the Duralcan process; it is not a record from the producer. Patent; facts only.
4. CPS Technologies, [*AlSiC* brochure, 2025](https://cpstechnologysolutions.com/wp-content/uploads/2025/09/CPS-Alsic-2025-Final.pdf). Copyright; facts only.
5. Falsafi et al., [*Lower cost automotive piston from 2124/SiC/25p metal-matrix composite*, 2017](https://strathprints.strath.ac.uk/59452/1/Falsafi_etal_WCX17_2017_Lower_cost_automotive_piston_from_2124_SiC_25p_metal_matrix_composite.pdf). Copyright; facts only.
6. Materion, [*SupremEX 215XK* data sheet, 2023](https://hkvxni.files.cmp.optimizely.com/download/54086104ed1f11ee8e68025e5b46caea). Copyright; facts only.
7. European Aluminium Association, [TALAT Lecture 2110.01, 1994](https://www.slideshare.net/slideshow/talat-lecture-211001-automobile-brake-rotor-lca-in-product-design/2318179), slides 13–15. The energy table could not be read reliably and is not used. Reuse terms not found; facts only.
8. NIOSH Pocket Guide: [silicon carbide](https://www.cdc.gov/niosh/npg/npgd0555.html), [aluminium](https://www.cdc.gov/niosh/npg/npgd0022.html), [silicon](https://www.cdc.gov/niosh/npg/npgd0554.html). US federal work; no reuse statement on the pages.
9. PubChem, density entries for [iron](https://pubchem.ncbi.nlm.nih.gov/compound/23925), [manganese](https://pubchem.ncbi.nlm.nih.gov/compound/23930) and [magnesium](https://pubchem.ncbi.nlm.nih.gov/compound/5462224). Terms depend on the original source; facts only.
10. [US 4,759,995](https://patents.google.com/patent/US4759995A/en), early stir-casting patent with laboratory examples. Patent; facts only.
11. [US 5,394,928](https://patents.google.com/patent/US5394928A/en), high-silicon matrix, Alcan. Patent; facts only.
12. [US 4,992,241](https://patents.google.com/patent/US4992241A/en), recycling of composite scrap. Patent; facts only.
13. [US 4,865,806](https://patents.google.com/patent/US4865806A/en), roasted carbide particles. Patent; facts only.
14. US Department of Energy, [*U.S. Energy Requirements for Aluminum Production*, 2007](https://www.energy.gov/sites/prod/files/2013/11/f4/al_theoretical.pdf), printed pages. US federal report; facts only.
15. Schuster et al., [*The Recycling and Reclamation of Metal-Matrix Composites*, SAE 930182, 1993](https://saemobilus.sae.org/content/930182). Abstract only, written by the producer. Copyright; facts only.
16. NIST Chemistry WebBook: [aluminium](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7429905&Mask=2), [silicon](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7440213&Mask=2), [silicon carbide](https://webbook.nist.gov/cgi/cbook.cgi?ID=C409212&Mask=2) (alpha phase). Copyright US Secretary of Commerce; only our calculated results are shown.
17. UK Health and Safety Executive, [*Molten metals: safety topics*](https://www.hse.gov.uk/moltenmetals/safety-topics.htm). Open Government Licence v3.0.
18. IARC, [Monograph 111, silicon carbide chapter](https://publications.iarc.who.int/download/mono111-03.pdf), 2017, PDF pp. 63–64. All rights reserved; facts only.

**Not read:** the Ullmann and Kirk-Othmer chapters and the ScienceDirect review named in the issue. Scope notes on the Ullmann chapter come from the issue comment.
