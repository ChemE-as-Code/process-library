# Synthetic sapphire and ruby single crystals

[Issue #1578](https://github.com/ChemE-as-Code/process-library/issues/1578) · P3 · defined brief for review · parents #306 and #174

**Recommend undoped Kyropoulos sapphire for optical blank stock.** The deliverable at the gate is a cooled, inspected, as-grown solid single-crystal α-Al₂O₃ boule. Large bulk crystals suit later blank selection, and a published example identifies both charge and purity. Optical use is a target. No transmission, orientation tolerance, inclusion, crack, dislocation or usable-volume acceptance limits have been established. No claim of qualified wafer, laser or window grade.

## Coverage and route decision

[Coverage](../../coverage.yaml) and the local chemical records show no sapphire, ruby or corundum growth entry. [Bayer alumina](../../processes/alumina-1/DESIGN.md) ends at smelter grade. Activated alumina balls and aluminium electrolysis are separate products. Purchasing crystal feed leaves purification and densification outside this study. Do not connect Bayer output directly. The issue flags #1235 and #1346 alongside the parent trackers. Their live scopes were unavailable locally. Check for duplicate high-purity feed or growth work before assigning an ID or opening children.

Open evidence reviewed for this comparison is historical or supplier-specific. It establishes applications without ranking current market shares.

- **Kyropoulos** grows much of the boule within the melt by controlling heat removal. **Czochralski** rotates and withdraws a crystal through the free surface, attractive for controlled cylindrical stock and high quality, including ruby. **Heat exchanger growth** freezes the charge from a cooled base and is a credible large optical ingot alternative. It needs a separate heat exchanger and cooling gas balance. See [GIA, Sapphire Series Part 2](https://www.gia.edu/gia-news-research-sapphire-series-next-generation-growth-techniques), online article read around figures 2–5, including commercial furnace examples. No comparable charge and power basis established here for the latter two.
- **Horizontal directional solidification** moves the freezing front along a boat for plate stock. **Edge-defined film-fed growth** feeds melt through a die for near-final sections such as tubes. Both change the relevant geometry and machining yield. See GIA above and [SaphTec production methods](https://www.saphtec.de/en/technologies/), HDSM and EFG supplier descriptions reviewed in indexed excerpts only.
- **Verneuil** builds up droplets from flame-melted powder for gems and watch stock. It replaces the crucible balance with burner gases, powder capture and exhaust water (2 H₂ + O₂ → 2 H₂O, actual excess unknown). See [Scientific Visual, Verneuil inspection](https://scientificvisual.ch/scientific-visual-unveils-inspection-technology-for-verneuil-grown-sapphire-used-in-the-watch-industry/), process paragraph reviewed in indexed excerpt.

Ruby requires deliberate Cr₂O₃ addition, dopant partition and colour or laser acceptance data, and segregated returns to prevent chromium carryover. Keep it a separate case. Cubic zirconia changes both chemistry and containment and is excluded.

## One furnace batch

[CN111411394A](https://patents.google.com/patent/CN111411394A/en), published 2020-07-14, description, Example 1 steps 1–12 and Comparative Example 1 reviewed in Chinese and machine translation. Use the disclosed **210 kg solid alumina charge at 99.999% purity** and separate A-direction sapphire seed. Powder delivery is ASSUMED pending verification of charge form, packing, moisture and trace analysis. Geography is unspecified. The patent jurisdiction does not establish a site or power mix.

1. Receive, weigh and load feed. Prepare and anneal the seed, mount it and evacuate the furnace. Meter seed preparation separately.
2. Electrically melt, contact the seed, develop the shoulder, grow and detach. Example 1 step 7 describes 900 g/h × 0.001 kg/g = 0.9 kg/h above 20 kg only. This excludes earlier growth and all turnaround. No annual capacity inferred.
3. Anneal in the furnace, cool with argon backfill, equalize, unload and inspect. Sort accepted boules, rejected crystal and residual heel. Exclude coring, cutting, polishing, epitaxy and end use.
4. Weigh clean segregated returns before reuse in a later batch. Require assay and contamination limits before crediting recovery. Track dirty scrap, dust, vacuum deposits, spent crucibles and other hot-zone parts separately. No co-product credit.

For each run, fresh plus returned alumina equals charge. Add seed mass separately. Reconcile this total to gross recovered crystal including attached seed, detached seed, heel and losses on an oxide basis. Split gross crystal into accepted and rejected mass before allocating returns. Never count returned rejects twice. Report accepted kg per kg charged with seed correction and aggregate failed runs too. Step 8 gives a detachment threshold of at least 240 kg against 210 kg loaded. The discrepancy is unresolved. The comparative example reports fracture. Neither a reliable gross yield nor saleable kg per batch follows.

## Energy and model limits

[Scientific Visual, watch sapphire eco-audit, SSC, 29 September 2022](https://scientificvisual.ch/wp-content/uploads/Scientific_Visual_Eco-audit-watch-sapphire_slides_SSC_29_Sept_2022.pdf#page=9), manual inspection comparison reviewed on PDF p. 9. Its Kyropoulos raw material embodied energy of 923 kJ/g equals 923 MJ/kg or about 256 kWh-equivalent/kg (divide by 3.6 MJ/kWh). Its 26% combined yield includes geometry, coring and slicing. Neither number supplies a furnace meter reading or charge-to-accepted yield. Do not multiply them into the patent batch.

Use temperature-dependent solid and liquid Al₂O₃ enthalpy with fusion heat for the phase balance. No intended chemical conversion, catalyst, selectivity, VLE or LLE calculation. Obtain open heat capacities, latent heat and validated growth temperature and pressure histories. Integrate heater, vacuum and auxiliary power over the entire cycle, including holds and failed runs. Include thermal storage in tooling, insulation losses and cooling duty without double counting rejected heat. Record electricity per accepted tonne as total kWh × 1000 / accepted kg over matched runs. Cooling water supply and return, argon, crucible composition and lifetime, seed consumption and any steam or fuel demand remain unquantified. Screen refractory metals such as Mo and W for compatibility and contamination. Review molten oxide containment, cooling leaks, vacuum failure, suspended crystal fracture and oxygen displacement before design.

## Review and next evidence

[Ullmann, Crystal Growth, pub2](https://doi.org/10.1002/14356007.a08_099.pub2), §§6.1–6.3 pp. 557–561, §6.5 pp. 563–564, §5.3 p. 552, §1.4 pp. 531–532 and table 7 p. 575. Issue author reports reading these sections. Locator only here. All sources above are cited for facts and original analysis only. Public access implies no permission to republish illustrations, tables or text or to practise patented methods.

Next deliverable is a **single-batch inventory** with matched weigh tickets, inspection criteria, rejected-run log, return assays, cycle times and metered utilities. Resolve the patent mass conflict against independent production records before balancing a flowsheet. Calculation maturity remains unassessed. Maintainer acceptance, live issue reconciliation and Project updates remain pending. No process ID, plant approval or 3D progression.
