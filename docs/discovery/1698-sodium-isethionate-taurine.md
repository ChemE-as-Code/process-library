# Sodium isethionate and taurine

Sourcing brief for [#1698](https://github.com/ChemE-as-Code/process-library/issues/1698), under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). P3 candidate. Calculation maturity and review are **not assessed**. No process ID is reserved and no design is approved.

## Decision

**Reference product: sodium isethionate (HOCH2CH2SO3Na) as a 57 wt% aqueous solution, from ethylene oxide, sulfur dioxide and caustic soda.** Taurine is a named variant with its own boundary, which takes isethionate as a feed.

- The solution is a traded product. The US producers' submission to EPA [E] gives a nominal 57% active content for supply to sodium cocoyl isethionate makers, and says most isethionate goes to that use.
- The commercial ethylene oxide route to taurine passes through sodium isethionate [T1]. One isethionate model can therefore serve both chains.
- Taurine adds a different plant: high-pressure ammonolysis, ammonia recovery, acidification and separation of sodium sulfate. Merging the two would hide the isethionate inventory.

The encyclopedia chapter behind this issue names amination to taurine only as a use of isethionic acid and does not describe a process (as summarised in the issue). Open sources for that step **were found**: patents T1 and T2 below. They give conditions and yields, but no plant data.

A text search of this repository found no isethionate or taurine entry. Live issue status was not checked. #1635 (methanesulfonic acid), #1499 and #867 (aromatic sulfonates) share no reaction step with this route, judging by the summaries in #1698 and the merged briefs.

## Routes compared

| | (a) Ethylene oxide and bisulfite | (b) Ethylene and SO3 | (c) Isethionate to taurine |
| --- | --- | --- | --- |
| Steps | NaOH + SO2, then ring opening in water | Carbyl sulfate, ethionic acid, isethionic acid, neutralisation | Ammonolysis, ammonia recovery, acidification, crystallisation |
| Conditions found | 60–65 °C, pH 5.8–6.2 preferred [H]; 40–70 °C, pH 4.5–8 claimed [D] | Hydrolysis at 80–160 °C, about 35 wt% ethionic acid preferred [L] | 180–270 °C, up to 260 bar [T1] |
| Reported yield | About 97.5% on ethylene oxide, near-quantitative on NaOH and SO2 [D, Example 1] | 91.5–95.8% for the hydrolysis step at 20–60 wt% acid [L, Table I] | See the taurine section |
| Main outlets | Ethylene glycol, residual sulfite | One mole of sulfuric acid per mole of product [W], as gypsum if limed | About half a mole of Na2SO4 per mole of taurine |
| Decision | **Selected** | Variant only | Separate boundary |

L states that alkali isethionates were made from ethylene oxide and bisulfite at the time of that patent, and E describes the same route in 2006. No operating plant for route (b) was found. L starts from ethanol-derived ethionic acid, so its evidence covers route (b) only from ethionic acid onwards. The SO3 addition step to ethylene has no read source here.

## Boundary and basis

**ASSUMED:** 20,000 t/y of contained sodium isethionate (35,088 t/y of 57 wt% solution), a generic European site, semi-batch reaction with buffer storage. No source found gives a plant capacity.

- **In:** liquid ethylene oxide, sulfur dioxide, 50 wt% NaOH, demineralised water, nitrogen, cooling water, power.
- **Out:** 57 wt% solution at the storage tank; vent gas from nitrogen purging, carrying SO2 and ethylene oxide to a scrubber; wash water and scrubber liquor to wastewater treatment.
- **Excluded:** manufacture of feeds, dried salt, acyl isethionates, taurine and acyl taurates, transport.

Glycol and residual sulfite stay in the product, because the route has no purification step. A dried grade is a variant that would evaporate about 743 kg of water per tonne of salt.

Proposed product limits, to be agreed with a user:

| Property | Starting value | Origin |
| --- | --- | --- |
| Sodium isethionate | 57 wt% | [E], nominal |
| Ethylene glycol | at most 0.6 wt% of solution | **ASSUMED**, from the balance below |
| Sodium sulfite | 0.1 wt% of dry salt | [D], Example 1 |
| Sodium sulfate, free ethylene oxide, iron, colour | open | no source read |

## Selected process

1. **Bisulfite make-up.** Absorb SO2 in aqueous NaOH. D starts at pH 5, measured at room temperature, and warns that below pH 4.5 both ethylene oxide use and by-products rise.
2. **Ring opening.** Add ethylene oxide and the rest of the SO2 in alternating portions. The ethylene oxide addition raises the pH and the SO2 lowers it, so pH controls the feed ratio. No catalyst is reported. H worked under nitrogen and kept the total pressure at or below 50 psig (about 4.5 bar absolute) for the ammonium salt.
3. **Finish.** D ends with ethylene oxide until pH 8. H instead oxidises the last 0.05–0.25% of sulfite with hydrogen peroxide, which leaves sulfate. The balance below follows D.
4. **ASSUMED finishing.** Hold until the free ethylene oxide is consumed, strip with nitrogen to the scrubber, dilute, cool, filter and store.

Glycol control sets the operating window. In H, Table 1, 14 ammonium isethionate runs show 0.40–0.46 wt% glycol at 61–66 °C and pH 5.8–6.2, against 1.2–1.4 wt% in the runs at 83–87 °C where pH strayed to 5.0–5.3 at the low end and 6.5–6.6 at the high end. The percentages refer to a 60 wt% solution. Glycol matters because it forms fatty esters that cloud acyl isethionate products [H]. H's data are for the ammonium salt; transfer to sodium is **ASSUMED**.

Caustic strength decides whether an evaporator is needed. D used 15.2 wt% NaOH, which gives about 40 wt% product and would require evaporating about 764 kg of water per tonne of salt to reach 57 wt%. With 50 wt% NaOH the same chemistry could reach about 78 wt%, so the plant dilutes instead. Whether bisulfite, sulfite or product salt crystallises on the way is unknown. E lists 650 g/L water solubility at 20 °C with a low reliability rating, so cold storage of 57 wt% solution also needs a test.

## Mass balance per tonne of sodium isethionate

Reactions:

- NaOH + SO2 → NaHSO3
- NaHSO3 + C2H4O → HOCH2CH2SO3Na
- C2H4O + H2O → HOCH2CH2OH (side reaction)
- 2 NaOH + SO2 → Na2SO3 + H2O (residual sulfite at the final pH)

Basis: 2.5 mol% ethylene oxide excess over product and 1 kg of Na2SO3 per tonne, both from D, Example 1. **ASSUMED:** all excess ethylene oxide becomes monoethylene glycol; no sulfate forms; vent, wash and handling losses are zero; 50 wt% NaOH is the only wet feed. Values are calculated with atomic weights C 12.011, H 1.008, O 15.999, S 32.06 and Na 22.990.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Ethylene oxide | 304.87 | Sodium isethionate | 1000.00 |
| Sulfur dioxide | 433.02 | Ethylene glycol | 10.48 |
| NaOH, 100% | 270.69 | Sodium sulfite | 1.00 |
| Water with caustic | 270.69 | Water | 742.91 |
| Dilution water | 475.12 | | |
| **Total** | **1754.39** | **Total** | **1754.39** |

Water out is set by the 57 wt% specification, and dilution water closes the total. The independent check is by element: C 166.25, H 118.19, O 1097.65, S 216.72 and Na 155.59 kg on each side, with zero difference before rounding.

The calculated glycol is 0.60 wt% of the solution. This lies inside H's range of 0.40–0.66 wt% for the runs held within pH 5.8–6.2, although those use a 60 wt% basis.

**What the reagent excess costs**

- With purchased bisulfite, D needed 15–25 mol% excess ethylene oxide. That would form 63–105 kg of glycol per tonne if it all hydrolysed to monoethylene glycol. D also found 2–4 wt% sodium sulfate in that product.
- The opposite choice is excess bisulfite. T2 uses 1.05 mol per mol of ethylene oxide when the isethionate goes on to taurine. The 5% excess leaves about 35 kg of NaHSO3 per tonne. This would suit an integrated taurine plant, not the surfactant grade.

**Route (b) for comparison**

- C2H4 + 2 SO3 → C2H4O6S2 (carbyl sulfate)
- C2H4O6S2 + H2O → HO3SOCH2CH2SO3H (ethionic acid)
- HO3SOCH2CH2SO3H + H2O → HOCH2CH2SO3H + H2SO4

At ideal yield one tonne of sodium isethionate needs 189 kg of ethylene, 1081 kg of SO3, 500 kg of Ca(OH)2 and 270 kg of NaOH, and leaves **1162 kg of gypsum** (dihydrate). L, Table I, finds no unhydrolysed ethionic acid at 34 wt% feed acid, but 1.5–2% at 50 wt%. Each 1% left unhydrolysed is about 14 kg of ethionic acid per tonne of product. L also reports discoloured esters from this material, which it links to a trace acid precursor. The solid waste and colour risk are the reasons for not selecting this route.

## Taurine variant

- HOCH2CH2SO3Na + NH3 → H2NCH2CH2SO3Na + H2O
- 2 H2NCH2CH2SO3Na + H2SO4 → 2 H2NCH2CH2SO3H + Na2SO4

Ideal demand per tonne of taurine is 1184 kg of sodium isethionate, 136 kg of NH3 and 392 kg of H2SO4. It gives 567 kg of Na2SO4 and 144 kg of water (1711 kg on each side).

- **Selectivity.** T1 reports that ammonolysis at 220 °C for 2 h reaches a mixture of about 74% taurinate, 23% ditaurinate and 3% tritaurinate. Recycling the last two returns them to taurinate.
- **Yield.** T1 puts established practice below 80% overall and claims more than 95% with recycle. Isethionate demand is then 1479 kg at 80% or 1246 kg at 95% per tonne of taurine. The 95% figure is a patent claim, not plant performance.
- **Ammonia loop.** T1 cites earlier work at 6.8–9 mol of NH3 per mol of isethionate. At an **ASSUMED** 8 mol, about 1090 kg of NH3 circulates per tonne of taurine at ideal yield, eight times the net demand. Its recovery is likely to dominate steam use.
- **Separation.** T1 crystallises taurine at 28–35 °C, near the solubility maximum of sodium sulfate, and removes sulfate at 70–95 °C. T2 uses ion exchange instead, after ammonolysis at 255 °C and 10–18 MPa for 45 min.
- **Market.** T1 states production above 50,000 t/y, mostly from ethylene oxide. This is a background statement in a patent, not a statistic.

N-methyltaurine would use methylamine in place of ammonia. No source was read for it.

## Supply chain in this library

Demand below is for the ASSUMED 20,000 t/y.

| Feed | Supplier | Fit |
| --- | --- | --- |
| Ethylene oxide, 6,100 t/y | `ethylene-oxide-1` | **Fits.** 99.998 wt%, chilled liquid. Demand is 3.8% of its 160 kt/a. |
| NaOH, 5,410 t/y (100%) | `chlor-alkali-1` | **Fits on strength** (50 wt%). Check chloride and iron. |
| SO2, 8,660 t/y | none | **Gap.** No library process was identified that exports liquid SO2. |
| Sodium sulfite | `sodium-sulfite-1` | **Partial.** See below. |

**`sodium-sulfite-1`** makes the sulfite, not the bisulfite. It can replace the caustic and half of the SO2 through Na2SO3 + SO2 + H2O → 2 NaHSO3. Per tonne of isethionate this needs about 433 kg of its salt and 216 kg of SO2. Its product is 98.2 wt% Na2SO3 with the rest modelled as Na2SO4, so about 7.8 kg of sulfate per tonne (0.44 wt% of the solution) passes to the product. That is well below the 2–4 wt% D saw with commercial bisulfite, but above the sulfate-free caustic route. Drying a salt only to dissolve it again also wastes heat. Use it as an alternative, not the reference.

**Sulfur dioxide** can come from 217 kg of sulfur per tonne of isethionate (`sulfur-recovery-1`). The burner step in `sodium-sulfite-1` and `sulfuric-acid-1` is reusable, but its gas contains nitrogen and leftover oxygen. Oxygen turns sulfite into sulfate, and D claims operation essentially without molecular oxygen. Burner gas must therefore be absorbed in a separate vessel, and must never reach the ethylene oxide reactor. The reference uses purchased liquid SO2 until this is resolved.

For the variants, `ethylene-1`, `ammonia-1` and `sulfuric-acid-1` are candidate suppliers. Downstream acyl isethionate and acyl methyltaurate surfactants are context only.

## Hazards of the selected route

- **Ethylene oxide** is flammable from 3 to 100 vol% in air, burns without air, and decomposes violently above about 800 °F (427 °C) [O]. The OSHA limit is 1 ppm over 8 h and 5 ppm over 15 min; NIOSH treats it as a carcinogen with a limit below 0.1 ppm [N1]. Nitrogen blanketing, closed transfer and vent scrubbing are needed.
- **Accumulation** is the main reactor hazard. If ethylene oxide is fed while the mixture is cold or lacks bisulfite, it can build up and then react at once. Provide feed interlocks on temperature, pH, agitation and pressure. Backflow of caustic, bisulfite or water into ethylene oxide storage must be prevented. These are our engineering judgements for a later hazard study.
- **Heat of reaction** was not found in the sources read. Calorimetry or a sourced value is needed before sizing cooling or relief.
- **Sulfur dioxide** is toxic, with an IDLH of 100 ppm [N2]. Acidifying sulfite liquor releases it, so keep acids away from drains and scrubber liquor.
- **Route (b)** would instead handle SO3 and hot sulfuric acid. No hazard source for SO3 was read; one is needed if that route is reopened.

## Weakest numbers

1. **Zero losses and zero sulfate.** Any air ingress forms sulfate, and vent and wash losses are unknown.
2. **Ethylene oxide yield.** The 2.5% excess comes from one 2 mol laboratory run in the 1950s.
3. **Glycol as the only by-product.** D mentions polyethylene glycols too, but does not quantify them.
4. **Capacity and site.** Both are planning assumptions.
5. **Taurine yield above 95%.** It is a patent claim.

## Open questions

- Which user specification applies for glycol, sulfite, sulfate, iron and free ethylene oxide?
- Liquid SO2 or an on-site sulfur burner?
- Semi-batch or continuous? No source read describes a continuous reactor.
- Reaction kinetics, heat of reaction and residence time at 60–65 °C.
- Property data: density, viscosity, heat capacity and solubility of the solution. An electrolyte NRTL model is a suggestion for SO2, sulfite and bisulfite speciation, and needs data for the isethionate ion.
- Vapour–liquid equilibrium of ethylene oxide over the salt solution, for pressure and vent load.
- Specific steam, power and cooling demand; none was found.
- Materials of construction for warm sulfite and bisulfite liquor, with low iron pickup.
- Wastewater load from scrubber liquor and washing.

## Next deliverable

One block flow diagram of the 57 wt% solution route: SO2 absorption, ring opening, finishing, dilution and vent scrubbing, with the balance above as its stream table. Agree the capacity and SO2 source first. Acceptance of this brief and Project updates remain with the maintainers. No automatic progression to 3D.

## Source register

| Key | Source | Read status and use |
| --- | --- | --- |
| D | [US 2,820,818](https://patents.google.com/patent/US2820818A/en), Dow, 1958 | Description and Example 1 read (machine-scanned text). pH window, yield, excess, residual sulfite. |
| H | [US 5,646,320](https://patents.google.com/patent/US5646320A/en), Henkel | Description, Example 1 and Table 1 read. Glycol against pH and temperature, ammonium salt. |
| L | [US 4,435,328](https://patents.google.com/patent/US4435328A/en), Lever Brothers | Description and Examples 1–3 read in part. Ethionic acid hydrolysis and liming. |
| W | [US 4,499,028](https://patents.google.com/patent/US4499028A/en), Witco | Background passage on the SO3 routes read. Equimolar sulfuric acid. |
| T1 | [US 9,428,451](https://patents.google.com/patent/US9428451B2/en) | Background and process description read. Ammonolysis, recycle, crystallisation. Its account of earlier patents is second-hand. |
| T2 | [US 11,578,037](https://patents.google.com/patent/US11578037B2/en) | Background and examples read in part. Bisulfite ratio, ammonolysis conditions, ion exchange. |
| E | [Sodium isethionate assessment plan](https://19january2021snapshot.epa.gov/sites/static/files/2015-07/documents/c16599tp.pdf), Sodium Ethyl Sulfonates Coalition for the US EPA HPV programme, 2006 | Pages 2–7 read. Route, 57% strength, uses, solubility. |
| O | [29 CFR 1910.1047, Appendix B](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1047AppB) | Search excerpt only. Ethylene oxide flammability. |
| N1 | [NIOSH Pocket Guide, ethylene oxide](https://www.cdc.gov/niosh/npg/npgd0275.html) | Search excerpt only. Exposure limits. |
| N2 | [NIOSH IDLH, sulfur dioxide](https://www.cdc.gov/niosh/idlh/7446095.html) | Search excerpt only. |
| U | [Ullmann's, Sulfonic Acids, Aliphatic](https://doi.org/10.1002/14356007.a25_503), original edition, Sections 1–2, pp. 2–3 | Not accessed for this brief. Known only through the summary in #1698. |

Library interfaces come from the `process.yaml` files of the named processes and `processes/sodium-sulfite-1/DESIGN.md`.

Facts are restated in our own words with their source, and all balances are our own calculations. No text, table, figure or licensed-database value is reproduced. The patents' legal status and freedom to operate were not checked.
