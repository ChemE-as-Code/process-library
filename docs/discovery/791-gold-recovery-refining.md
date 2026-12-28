# Gold recovery and refining

**Unreviewed discovery brief** · [Issue #791](https://github.com/ChemE-as-Code/process-library/issues/791) · [Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)
No process ID reserved. Maturity not assessed.

## Where to start

Start with **purchased doré to cast gold by Miller chlorination**, including silver recovery. Rand Refinery reports both feed and product assays and a separable electricity duty. This lets us test the metal accounting without inferring the silver content of a particular mine's doré. USGS estimates US mine output at 160 t Au in 2025 (U, Domestic Production and Use), evidence of a commercial market only.

| Proposed boundary | Feed and operations | Gate outputs and functional unit (ASSUMED) |
| --- | --- | --- |
| Recovery, separate future case (D, ch. 17) | Delivered ore at the crusher through grinding, gravity recovery, cyanidation, carbon-in-pulp adsorption, elution, electrowinning, smelting and tailings detoxification. Exclude mining and dam operation. | 1 kg fine Au contained in doré at the mine gate. Track contained Ag, treated tailings, slag and gas separately. |
| Refining, first case (R, pp. 618–637) | Purchased mine doré through receipt, sampling melt, chlorination, casting, chloride slag processing and silver finishing. Include collection of fumes and return of recovered metal. Exclude ore treatment and downstream fabrication. | 1 kg fine Au in cast bars at the refinery gate, alongside silver metal, residual solids, effluent and stack releases. |

For a future link, match the mine's actual doré assay and refinery settlement terms. Rand's historical average cannot supply Detour Lake's missing silver balance.

## Refinery route choice

- **Miller through casting.** At Rand, chlorine transfers impurities into molten chlorides and fumes. The bar average was 996.5 parts Au per thousand (R, pp. 621–625). This commercial route meets the proposed bullion grade directly. Rand reported about 678 t fine Au for the year to September 1984 (R, p. 616, table 10.1), a site total across products.
- **Miller followed by Wohlwill.** Rand also cast chlorinated metal as anodes for chloride electrolysis to make 99.99% gold (R, pp. 618, 626–629). This is an industrial finishing option with additional rectifier duty, electrolyte inventory and sludge recovery. Its separate annual throughput is OPEN. Reserve it for a higher purity requirement.

## Screening balance before allocation

Use a nominal 125 kg receipt lot with 84% Au, 11% Ag and 5% base metals (R, p. 619). The lot is an accounting basis, independent of furnace charge size. ASSUMED steady state after internal returns, with 99.9% of feed Au in bars and 99% of feed Ag in the silver product. For this test assign 0.100 kg Ag to the bars, the remaining bar impurities to base metals and no Au to silver. These are closure assumptions, not measured recoveries.

| Element, kg per lot (calculated) | Feed | Gold bars | Silver product | Net loss to all residues and releases |
| --- | ---: | ---: | ---: | ---: |
| Au | 105.000 | 104.895 | 0 | 0.105 |
| Ag | 13.750 | 0.100 | 13.6125 | 0.0375 |

Calculated gross bar mass is 104.895 / 0.9965 ≈ 105.263 kg, leaving about 0.268 kg base metals in bars. The Ag split matters. At the assumed silver recovery only 0.1375 kg Ag remains available for bars and losses combined, less than total bar impurities. Obtain a bar assay before fixing both recoveries. Divide each lot flow by 104.895 for the functional unit (calculated 1.192 kg doré and 0.130 kg coproduct Ag per kg fine Au, rounded). Losses are balancing differences pending stream assays. No overall chemical balance is claimed.

### Inputs and residual streams

- **Sampling melt.** R (pp. 619, 621) gives 70 kW for 20–25 minutes. Calculated at constant power this is 23.3–29.2 kWh per lot, or 0.222–0.278 kWh per kg fine Au. Total electricity remains OPEN, including refining, extraction fans, pumps and silver electrolysis. Cooling water is shared (R, p. 621). Makeup, fuel and heat losses are OPEN.
- **Chlorination and slag.** Track purchased chlorine, borax and sodium carbonate, return gold recovered from slag and send silver chlorides to reduction (R, pp. 621–626, 630–633). R reports about 3 kg of flux per 450 kg charge (p. 622) and three 1.5 kg additions of sodium carbonate per roughly 120 kg de-golding charge (p. 626). Check chlorine and carbonate supply against the local `chlor-alkali-1` and `soda-ash-1` manifests. Net consumption per kg fine Au, base-metal speciation, captured dust recycle and net fume losses are OPEN.
- **Silver.** Include zinc dust reduction and silver electrorefining (R, pp. 632–637). Zinc, acids, wash water, bleed liquor, spent refractories and final sludge quantities and destinations are OPEN. ASSUMED no separate payable platinum-group metals or copper pending assays and contracts.

## Precious-metal allocation

Apply [system model §2](../system-model.md) separately at each gate. Assign dedicated finishing duties directly, including silver electrolysis to Ag. Shared melting and separation have no established physical allocation key. For the refinery screen use kg of contained fine metal sold (ASSUMED). Ag represents 13.6125 / (104.895 + 13.6125) ≈ 11.49% by mass (calculated), so both metals clear the 1% threshold.

For shared burdens compare highest to lowest price per kg among products at or above 1% of product mass. Above 5 use economic allocation, giving Au the fraction
`104.895 × pAu / (104.895 × pAu + 13.6125 × pAg)`.
Otherwise use mass, including when only one product qualifies for comparison (calculated Au share 88.51% here). Ag takes the remainder. **OPEN** matched refinery-gate Au and Ag prices per fine kg for actual grades, period, region and currency. Economic allocation is provisional pending that test.

At the mine gate treat doré as a single output if sold undivided. If accounting for separately payable metals, repeat the test with mine payabilities, assays and net prices, all OPEN. Do not credit silver again by substitution.

## Other interfaces and next deliverable

The ore case needs fresh NaCN consumption per dry tonne reconciled with recycle, reaction, residual cyanide and destruction by sulfur dioxide and air (D, §§13.3.8 and 17). Those quantities and detoxification reagent duties are OPEN and outside the refinery balance. Local manifests suggest `sodium-cyanide-1`, `lime-1` and `activated-carbon-1` for makeup subject to grade checks. `cyanide-detoxification-1` treats chemical wastewater with peroxide and cannot represent that slurry circuit directly.

[Primary copper refining](777-primary-copper-smelting.md) sends precious-metal-bearing anode slimes off site. Exclude raw slimes here. A separate recovery step must document conversion to assayed bullion and account for residues before that feed can enter this boundary.

**Next deliverable** — reconcile one refinery campaign from purchased lots to weighed bars and silver, including opening and closing inventories, residue assays and utility meters. Replace the assumed splits, test the price rule and report any remaining metal discrepancies before proposing a process entry.

## Source register

- **R** — [K. G. Fisher, Refining of Gold at the Rand Refinery](https://www.saimm.co.za/Conferences/ExtractiveMetallurgyOfGold/0615-Chapter10.pdf). Read selected passages, pp. 616–637. Historical plant evidence. Treat as copyrighted, facts and independent calculations only.
- **D** — [Agnico Eagle, Detour Lake technical report](https://s205.q4cdn.com/243646470/files/doc_downloads/operations/Detour/N1-43-101-Detour-Lake-Mine.pdf). Selected passages in chapters 13 and 17 checked for scope. Corporate copyright, factual references only.
- **U** — [USGS, Mineral Commodity Summaries 2026, Gold](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-gold.pdf). Opening production section read. US federal government data, public domain.

[Ullmann’s gold chapter](https://doi.org/10.1002/14356007.a12_499) is a licensed discovery pointer only, unread and unused for data. No licensed inventory values used.
