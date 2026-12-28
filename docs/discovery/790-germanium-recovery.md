# Germanium recovery from zinc concentrates

**Unreviewed discovery brief for [#790](https://github.com/ChemE-as-Code/process-library/issues/790) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Maturity is **not assessed**. Numbers in brackets refer to the [source register](#source-register). Values are sourced, *calculated*, **ASSUMED** or **OPEN**.

## Decisions

| Item | Decision |
|---|---|
| Product | **Germanium dioxide, GeO₂**. Metal is an optional add-on, not in the balance |
| Grade | 99.999 % GeO₂, **ASSUMED** to match the minimum purity of the USGS price quotation [1, p. 1, note 4]. Limits for single impurities are OPEN |
| Functional unit | **1 kg Ge contained in GeO₂** = 1.4406 kg GeO₂ (*calculated* below) |
| Where refining occurs | On the smelter site, as at Trail, Canada [2, p. 4]. Other plants sell a concentrate: Clarksville, USA, exported one until its supply of concentrate stopped in 2023 [1, p. 1] |
| Host | Roast-leach-electrowin zinc plant joined to a lead smelter with slag fuming |
| Reference route | Fume leach, iron precipitate, re-leach, solvent extraction, chlorination and distillation, hydrolysis |
| Separate scopes | Germanium from coal fly ash and recycled germanium. Neither enters the feed, the yields or the allocation |

**Conversion.** M(Ge) = 72.630 and M(O) = 15.999 kg/kmol [10], so M(GeO₂) = 104.628. GeO₂ holds 72.630 / 104.628 = 0.6942 kg Ge per kg, and 1 kg Ge corresponds to 1 / 0.6942 = 1.4406 kg GeO₂. USGS uses 69 % [1, p. 2, note 1].

## Plant evidence

- **Trail, British Columbia** (Cominco, now Teck). The 1997 plant description [2] gives the route: lead smelter slag is fumed with coal and air (p. 17), the zinc oxide fume is washed with soda ash and leached with acid, and ferric hydroxide carries down most of the germanium with arsenic and antimony (p. 4). Indium and germanium are recovered from the concentrate of the first neutralisation stage. Sodium germanate is the intermediate and GeO₂ the main product (p. 4).
- **Trail today.** USGS reports that concentrate from Alaska still goes to a Canadian refinery that makes germanium dioxide and tetrachloride [1, p. 1]. A 2026 government release says planned investment could double the germanium capacity [3]. Neither gives tonnes. Whether the 1997 flowsheet is unchanged is **OPEN**.
- **Yunnan, China.** Lead-zinc smelters fume the zinc leach residue, leach the fume with sulfuric acid, precipitate germanium with tannic acid and burn the precipitate to a concentrate [4, §1; 5, §1].

## Germanium through the zinc plant

| Step | Germanium goes to | Share used here |
|---|---|---|
| Concentrate | Sits in the sphalerite. Red Dog sphalerite averages 104 to 249 g/t Ge, depending on the mineral stage [6, p. I8] | 120 g/t in concentrate, **ASSUMED** |
| Roasting and calcine leach | Almost all to the leach residue [4, §1]. The rest leaves with zinc solution, purification cake and gas-cleaning solids | 95 % to residue, **ASSUMED** |
| Lead smelter and slag fuming | Volatilises with zinc and lead. The rest stays in barren slag, bullion and matte | 90 % to fume, **ASSUMED** |
| Fume leach | Industrial leaching dissolves 70–80 % [4, §1] or 60–80 % [5, §1]. The rest stays in the lead sulfate residue | 77.29 %, laboratory test on plant fume [4, §4] |

**Check of the assumed assay** (*calculated*). Red Dog concentrate holds 55 % Zn [2, p. 3]. If all zinc is ZnS (67.1 % Zn), sphalerite is at most 0.55 / 0.671 = 82 % of the concentrate, and its germanium at most 85 to 204 g/t. The assumed 120 g/t lies inside this range. It is not a measured assay.

Most zinc plants do not recover germanium. USGS cites an estimate that less than 5 % of the germanium in zinc concentrates reaches a refinery able to extract it [6, p. I5]. That is a figure for the whole sector and does not contradict a plant recovery near 50 %.

## Options

| Step | Option | Decision |
|---|---|---|
| Concentrate | **Solvent extraction** with LIX 63, D2EHPA and M2EHPA in kerosene, stripped with NaOH | **Reference.** Tested by the operator of Trail on its zinc plant solution, in a 58 h continuous pilot run with a full germanium balance [7, cols. 17–18]. Industrial use at Trail is not shown |
| | Tannin precipitation | **Main alternative**, in industrial use in Yunnan [4, 5]. Burning the precipitate loses the reagent and leaves organic waste. No open recovery figure found for this step |
| | Ferric hydroxide alone | Used first to raise the concentration, as at Trail. Too impure to refine directly |
| | Cementation on zinc dust | Not selected. It carried germanium down with copper in the Clarksville pilot, which was aimed at gallium [8, p. 44] |
| Other feed | Tails of zinc distillation columns, enriched by vacuum distillation, then leached with chlorine water | Separate case for smelters that refine zinc by distillation [9, cols. 2–6]. Its refining data are used below |
| Refining | **HCl distillation of GeCl₄, then hydrolysis** | **Reference.** The standard route in every source read |
| Metal | Hydrogen reduction of GeO₂, melting, zone refining | Optional. USGS gives 760 °C [11, p. 6], a 2026 review 650–670 °C [12, §4.1] |

The reference is **assembled from several sources and is not one plant**. Trail gives the order of steps, Yunnan the fume assay and leach yield, Cominco the extraction, and Penarroya the distillation.

## Reactions

| Step | Reaction |
|---|---|
| Fuming | GeO₂ + CO → GeO(g) + CO₂, then 2 GeO + O₂ → 2 GeO₂ in the gas duct |
| Fume leach | ZnO + H₂SO₄ → ZnSO₄ + H₂O; GeO₂ + 2 H₂O → Ge(OH)₄(aq) |
| Ferric reduction before extraction | Fe₂(SO₄)₃ + PbS → 2 FeSO₄ + PbSO₄ + S |
| Strip, overall | Ge(OH)₄ + 2 NaOH → Na₂GeO₃ + 3 H₂O |
| Germanate to oxide | Na₂GeO₃ + H₂SO₄ → GeO₂ + Na₂SO₄ + H₂O |
| Chlorination | GeO₂ + 4 HCl → GeCl₄ + 2 H₂O |
| Arsenic oxidation | 3 H₃AsO₃ + NaClO₃ → 3 H₃AsO₄ + NaCl |
| Hydrolysis | GeCl₄ + 2 H₂O → GeO₂ + 4 HCl |
| Metal option | GeO₂ + 2 H₂ → Ge + 2 H₂O |

Fuming follows the GeO route described in [12, §2.3.1]. Species are simplified: germanium in the strip liquor and the precipitate can be a polygermanate.

## Screening balance

Basis: **1 kg Ge in GeO₂**, once through, no internal recycle. All values are *calculated* from the yields in the second column, in kg Ge.

| Step | Yield and basis | In | Out | Loss | Loss leaves with |
|---|---|---:|---:|---:|---|
| Roasting and calcine leach | 95 %, ASSUMED | 1.9660 | 1.8677 | 0.0983 | Zinc solution, purification cake, dusts |
| Lead smelter and fuming | 90 %, ASSUMED | 1.8677 | 1.6809 | 0.1868 | Barren slag, bullion, matte |
| Fume leach | 77.29 % [4, §4] | 1.6809 | 1.2992 | 0.3817 | Lead sulfate residue to the lead smelter |
| Iron precipitation | 95 %, ASSUMED | 1.2992 | 1.2342 | 0.0650 | Zinc solution |
| Re-leach | 95 %, ASSUMED | 1.2342 | 1.1725 | 0.0617 | Residue to the lead smelter |
| Solvent extraction | 93.45 % [7], see below | 1.1725 | 1.0957 | 0.0768 | Raffinate and scrub acid to the zinc plant |
| Germanate precipitation | 97 %, ASSUMED | 1.0957 | 1.0628 | 0.0329 | Sodium sulfate liquor |
| Chlorination and distillation | 97 %, laboratory [9, col. 8, lines 15–17] | 1.0628 | 1.0309 | 0.0319 | Spent hydrochloric acid |
| Hydrolysis, washing, drying | 97 %, ASSUMED | 1.0309 | 1.0000 | 0.0309 | Acid filtrate, dust |
| **Total** | **50.9 % from concentrate, 59.5 % from fume** | **1.9660** | **1.0000** | **0.9660** | Closes: 1.0000 + 0.9660 = 1.9660 |

**Solvent extraction yield.** From Table 7 of the pilot [7, col. 18], per litre of feed with organic to aqueous ratios of 1/3 in extraction and 1/1 in scrubbing and regeneration: 0.590 g Ge in, 0.030 to raffinate, 0.025 / 3 to scrub acid, 0.001 / 3 to regeneration acid and (1.695 − 0.041) / 3 = 0.5513 to strip liquor. The outputs add up to 0.590 g and the yield is 0.5513 / 0.590 = 93.45 %. The organic concentrations were themselves found by difference, so this closure is not an independent test. The measured strip liquor, 14.0 g/L, is above the 8.3 g/L expected from the phase ratio; the patent puts this down to loss of aqueous volume.

**Sensitivity** (*calculated*).

- A fume leach yield of 60 % or 80 % gives 46.2 % or 61.6 % recovery from fume.
- Lowering any one ASSUMED yield by 10 percentage points lowers the recovery from concentrate from 50.9 % to about 45–46 %.
- If the whole leach residue returns to the lead smelter and 90 % of its germanium is fumed again, recovery from concentrate rises to 0.509 / (1 − 0.90 × 0.2271) = 63.9 %. This is an upper bound: a real circuit needs outlets for silica, arsenic and other impurities.

### Main flows

| Flow per kg Ge product | Amount | Basis |
|---|---:|---|
| Zinc concentrate, dry | 16.4 t, with 9.0 t Zn | 1.9660 kg Ge at 120 g/t, ASSUMED; 55 % Zn. At 85 to 204 g/t: 23.1 to 9.6 t |
| Zinc oxide fume | 2,709 kg | 1.6809 kg Ge at 620.4 g/t [4, Table 1] |
| of which Zn, Pb, As | 1,345, 431 and 26.8 kg | 49.65, 15.92 and 0.99 % [4, Table 1] |
| Fume leach solution | 13,547 kg = 12.3 m³ | Liquid to solid **mass** ratio 5:1 [4, §4], at an **ASSUMED** density of 1.10 kg/L, see below |
| Sulfuric acid to fume leach, 100 % | 1,970 kg | 160 g/L [4, §4] × 12.3 m³. About 1,680 kg of it binds the dissolved zinc. Belongs to the zinc circuit |
| Ferric iron | 30.8 kg | 2.5 g/L [2, p. 4], ASSUMED to apply to this solution, × 12.3 m³ |
| Extraction feed | 1.99 m³ | 0.590 g/L Ge [7, col. 17] |
| Lead sulfide concentrate | 62–92 kg | 2–3 g per g ferric iron [7, col. 15, lines 3–5], if all the iron reports to the re-leach as Fe(III) |
| Iron grit | 3.0 kg | 1.5 g/L [7, col. 15, lines 6–7] |
| Sodium hydroxide for stripping | 26.5 kg | 200 g/L, organic to aqueous 5/1 [7, col. 17]. Stoichiometry needs 1.2 kg |
| Sulfuric acid to neutralise the strip liquor | 32.5 kg | Stoichiometric for all the NaOH |
| Hydrogen chloride consumed in chlorination | 2.13 kg | Stoichiometric, 2.008 kg per kg Ge |
| Free hydrogen chloride in the still | 6.2 kg | 8 mol/L [12, §4.1] at an **ASSUMED** 50 g/L Ge. Recovery and make-up OPEN |
| GeCl₄ to hydrolysis | 3.04 kg | 1.0309 kg Ge × 214.43 / 72.630 |
| Deionised water to hydrolysis | about 11 L | Sized for 5 mol/L HCl at the end, **ASSUMED**: transferred from a different patent route, see below. Reaction uses 0.50 kg |
| Hydrogen chloride released in hydrolysis | 2.01 kg | Stoichiometric, may return to chlorination |
| Hydrogen, metal option only | 0.056 kg (0.62 m³ at 0 °C, 1 atm) | Stoichiometric per kg Ge reduced. Real excess OPEN |

**Fume leach volume.** The source gives the ratio by mass and no solution density [4, §§2.2, 4]. The density of 1.10 kg/L is **ASSUMED** for the cold leach acid: 160 g/L is then 14.5 wt% H₂SO₄. So 2,709 kg fume × 5 = 13,547 kg, and 13,547 / 1.10 = 12.3 m³, or 4.5 L per kg fume. The liquor after the leach is **ASSUMED** to have the same volume; dissolved zinc, evaporation and wash water would change it. A density of 1.00 to 1.20 kg/L gives 13.5 to 11.3 m³, and acid, iron and lead sulfide change in proportion. The germanium yields do not depend on the density.

**Hydrolysis endpoint.** The 5 mol/L is **ASSUMED**, not sourced for this route. The patent gives "about 5N" for its second route, where water strips GeCl₄ out of an organic solvent and hydrolyses it, and chooses it to limit losses to both phases [9, col. 8, lines 65–67]. The reference here hydrolyses distilled GeCl₄ with no solvent. For its own distillation route the patent gives very pure water but no amount or final acidity, and the 2026 review describes direct hydrolysis in high-purity water at 0 °C, also without either [12, §4.1]. No directly applicable value was found in the sources read. The 11 L is the 2.01 kg (55 mol) of HCl released divided by 5 mol/L, with the water volume taken equal to that of the final acid. An endpoint of 3 or 6 mol/L would give about 18 or 9 L. The assumed hydrolysis yield of 97 % is not linked to this endpoint.

**OPEN:** extractant and kerosene losses, soda ash for the fume wash, sodium chlorate (0.47 kg per kg of As(III) by stoichiometry, but the arsenic reaching the still is unknown), fuming coal, steam, cooling, refrigeration, electricity, wash water and effluent treatment. No source read gives utilities for a germanium plant.

### What the balance shows

1. **The leach liquor is too dilute for the extraction pilot.** It holds 1.2992 kg / 12.3 m³ = 0.105 g/L Ge at the assumed density, 5.6 times less than the pilot feed of 0.59 g/L. This is why the reference keeps the iron precipitation and re-leach. Their yields and the impurity load of the re-leach solution are the least supported part of the route.
2. **Iron capture has a price.** The iron would give about 15.5 g/L in the extraction feed, close to the 15 g/L ferrous iron of the pilot, but it must first be reduced. That takes much more lead sulfide than there is germanium. The lead sulfate formed goes back to the lead smelter.
3. **Caustic is used at more than 20 times stoichiometry.** Reuse of the strip solution at a higher germanium loading is the first item to test.

## Arsenic, antimony and hazards

- The fume carries about 16 kg As per kg Ge (*calculated*). Iron precipitation takes arsenic and antimony along with germanium [2, p. 4]. The pilot saw no significant arsenic extraction, but about 91 % of the antimony was extracted and part of it precipitated as sodium antimonate [7, col. 18]. Outlets for both elements are needed.
- **Arsine** can form where arsenic meets metallic iron or zinc in acid. The patent took precautions for this in the iron grit step and detected none [7, col. 15, lines 15–19]. A design needs gas detection and extraction there.
- In distillation, AsCl₃ follows GeCl₄. Oxidising arsenic first keeps it in the still [12, §4.1].
- GeCl₄ releases HCl with water. Keep it dry until hydrolysis and scrub all vents.
- Germane, GeH₄, is highly toxic. The US workplace limit is 0.2 ppm over 8 h [6, p. I18]. Whether it can form in this flowsheet is **not assessed**.
- Spent acid, chloride-bearing effluent, organic losses to the zinc electrolyte and residue leachability are **not assessed**.

## Host process and allocation

The library has **no zinc smelter process**. Its only zinc supply is the open entry `zinc` in `lci/open/chemicals-feeds-w7.yaml`, one climate figure per kg of zinc. That entry cannot be split by stage, so it cannot supply the burden of the fume. The library also has an open entry `germanium` in `lci/open/metals-alloys.yaml`, 170 kg CO₂e/kg, from one published study. A later process should be compared with it and not added to it.

Proposed treatment under [system model §2](../system-model.md#2-multi-functionality):

1. **Subdivide.** Everything after the iron precipitate serves germanium, or indium and germanium together at Trail, and is charged to them. Charge the fume leach itself to zinc: it would run without germanium.
2. **Shared units.** Roasting, calcine leaching, lead smelting and fuming also make zinc, lead and sulfuric acid. No physical relationship is clear, so step 3 of the hierarchy applies. Germanium is below 1 % of the output mass and does not enter the price-ratio test. If the test gives economic allocation, germanium still takes its share by value.
3. **Size of the choice** (*calculated*, zinc and germanium only). Per kg Ge the concentrate brings 9.0 t Zn. With an **ASSUMED** 90 % zinc recovery at the 2025 London Metal Exchange estimate of 1.30 USD/lb [13, p. 1] this is worth 23,200 USD. The 1.44 kg GeO₂ at 2,500 USD/kg [1, p. 1, **ASSUMED** per kg of oxide] is worth 3,600 USD. Germanium takes 13 % by value and 0.02 % by mass. Lead, silver and acid would lower the value share. The GeO₂ price nearly doubled from 2024 to 2025 [1, p. 1], so use an average over several years.
4. **Purchased residue.** If a separate refinery buys the residue or fume, allocate at the smelter gate with the price paid for it. Do not treat it as a burden-free waste: it is sold for its metal content.

Allocation stays **OPEN** until a host balance exists. Take no credit for zinc returned to the host.

## Library interfaces

| Item | Use |
|---|---|
| `hydrogen-chloride-1` | Hydrochloric acid, 33 wt%, for chlorination. Check arsenic and metal limits |
| `demineralised-water-1` | Hydrolysis and washing. The purity needed for 99.999 % GeO₂ may call for polishing |
| `hydrogen-1` | Metal option only. The tiny flow suggests cylinder or electrolytic supply |
| `chlor-alkali-1` | Sodium hydroxide, 50 wt%, for stripping |
| `sulfuric-acid-1` | Neutralisation acid. The leach acid comes from the host's own acid plant |
| `soda-ash-1`, `sodium-chlorate-1` | Fume wash and arsenic oxidation |
| No entry found | LIX 63, D2EHPA, M2EHPA, tannic acid |
| [#1169](https://github.com/ChemE-as-Code/process-library/issues/1169) zinc, [#1063](https://github.com/ChemE-as-Code/process-library/issues/1063) lead | Host processes, supply the fume |
| [#1018](https://github.com/ChemE-as-Code/process-library/issues/1018) germanium compounds | Takes over the refining chain. This brief should feed it a germanate or concentrate, so that refining is modelled once |
| [#789](https://github.com/ChemE-as-Code/process-library/issues/789) gallium, [#1043](https://github.com/ChemE-as-Code/process-library/issues/1043) indium | Sister by-products of the same residues |
| [Waelz oxide](1714-waelz-oxide.md), [thallium](1690-thallium-recovery.md), [arsenic trioxide](1584-arsenic-trioxide.md) | Related fume, allocation and arsenic outlet questions |

## Open points and next deliverable

1. Germanium assays of concentrate, leach residue, slag and fume from one plant over the same period.
2. Yields of iron precipitation and re-leach, and the composition of the re-leach solution.
3. The present Trail flowsheet, its output, and whether it uses solvent extraction.
4. Recovery and reagent use of tannin precipitation, for a fair comparison.
5. Impurity specification of GeO₂ from a buyer or producer.
6. Density and volume of the fume leach liquor, and the water ratio, final acidity and yield of hydrolysis of distilled GeCl₄.
7. Utilities, solvent losses, acid recovery and the arsenic and antimony outlets.
8. The EU non-ferrous metals BREF, which could not be read for this brief.

**Next bounded deliverable:** a block flow diagram and stream list from **zinc oxide fume to sodium germanate**, with Ge, Zn, Fe, As, Sb and In followed through every outlet, for both solvent extraction and tannin. Settle the gate to #1018 first. Do not open a process folder before point 2 has a source or a measured value.

## Source register

Facts and single values only, in our own words. No tables, figures or text reproduced.

| No. | Source | Read | Reuse |
|---|---|---|---|
| 1 | USGS, *Mineral Commodity Summaries 2026*, [Germanium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-germanium.pdf) | In full | US public domain. Prices credited there to Argus |
| 2 | Cominco Ltd., [*Technical Description of Trail Metallurgical Operations*](https://propertyfile.gov.bc.ca/reports/PF888921.pdf), August 1997. Printed page numbers | pp. 1–4 and 17 | No open licence found. Facts only |
| 3 | Natural Resources Canada, [news release, 7 July 2026](https://www.canada.ca/en/natural-resources-canada/news/2026/07/canada-announces-first-agreement-under-new-canada-critical-minerals-accelerator.html) | Archived copy | Government of Canada, facts only |
| 4 | Xin et al., *Minerals* 12, 1200 (2022), [10.3390/min12101200](https://doi.org/10.3390/min12101200) | §§1–3.2 and 4 | CC BY 4.0 |
| 5 | Hu et al., *Processes* 14, 757 (2026), [10.3390/pr14050757](https://doi.org/10.3390/pr14050757) | §§1, 2 and 4 | CC BY 4.0 |
| 6 | Shanks et al., USGS Professional Paper 1802-I, *Germanium and Indium* (2017), [10.3133/pp1802I](https://doi.org/10.3133/pp1802I) | Germanium parts | US public domain |
| 7 | Boateng et al. (Cominco), [US 4,915,919](https://patents.google.com/patent/US4915919A/en), 1990 | Examples 1–14, cols. 15–18 on the page scan | US patent text. No copyright notice seen in the parts read |
| 8 | Fayram and Anderson, [SAIMM Lead and Zinc 2008, pp. 33–56](https://www.saimm.co.za/Conferences/PbZn2008/033-56_Fayram.pdf) | In full | No open licence found. No value used |
| 9 | Lebleu et al. (Penarroya), [US 4,090,871](https://patents.google.com/patent/US4090871A/en), 1978 | Description; cols. 3–4 and 7–8 on the page scan | US patent text. No copyright notice seen in the parts read |
| 10 | CIAAW, [abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm) | Elements used | No open licence assumed. Facts only |
| 11 | Butterman and Jorgenson, *Germanium*, [USGS Open-File Report 2004-1218](https://pubs.usgs.gov/of/2004/1218/2004-1218.pdf) (2005) | Production Technologies | US public domain, except its Figure 1, not used |
| 12 | Xu et al., *Separations* 13, 235 (2026), [10.3390/separations13080235](https://doi.org/10.3390/separations13080235) | §§1–5 | CC BY 4.0 |
| 13 | USGS, *Mineral Commodity Summaries 2026*, [Zinc](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-zinc.pdf) | Price rows | US public domain |

[Ullmann's, Germanium and Germanium Compounds](https://doi.org/10.1002/14356007.a12_351) is a discovery pointer named in the issue. It was not opened and no value comes from it.
