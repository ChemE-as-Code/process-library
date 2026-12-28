# Parylene dimer and vapour-deposition coating

For [#1682](https://github.com/ChemE-as-Code/process-library/issues/1682), select **dry, purified [2.2]paracyclophane** for Parylene N as the reference product. The stable solid can leave the plant and supply many coating lines. Keep Gorham coating as a separate downstream service because chamber loading determines consumption per useful film mass. This discovery proposal awaits review and assigns no process ID, tier or maturity.

## Route selection

| Route or grade | Process and decision |
| --- | --- |
| Steam pyrolysis, N [1–3] | Reference for screening because it connects directly to the library feed. Vaporise p-xylene with steam, crack briefly in a hot tube and quench into a large excess of liquid xylene. Dilution reduces the chance that a growing pair of p-xylylene units encounters another monomer before ring closure. Insoluble linear polymer still forms and can foul the quench. |
| Hofmann elimination [1,4] | Prepare a quaternary ammonium salt from p-methylbenzyl bromide and trimethylamine, then eliminate in hot aqueous alkali via the hydroxide. This lower-temperature liquid route avoids the cracking furnace but adds precursor synthesis, amine recovery and saline waste. Compare isolated yields over the full chain before choosing commercially. |
| Szwarc [1,5] | Historical direct deposition from cracked p-xylene bypasses isolated dimer. Exclude from both balances. |
| Parylene C [1,5] | Ring chlorination of N dimer targets two Cl per dimer, one per repeat. Separate under- and overchlorinated material and verify substitution on both rings. |
| Parylene D [1] | Target four Cl per dimer, two per repeat. Positional isomers and mixed chlorination levels require an assay and purification strategy. Neither variant inherits N yields. |

## Boundary and basis

| Item | Dimer manufacture | Gorham service |
| --- | --- | --- |
| Functional unit, choice | 1 t isolated solid N dimer at plant gate | 1 kg solid poly(p-xylylene) deposited on accepted parts |
| Capacity and geography | OPEN annual output, operating hours and site | OPEN batches/year, site and electricity mix |
| Feed and specification | Liquid p-xylene, pure component ASSUMED for arithmetic. OPEN allowable isomers, dimer assay and residual solvent | Dry N dimer, OPEN thickness, uniformity and adhesion limits |
| Vacuum and temperature | PATENT [3] atmospheric reactor at 950 °C | ASSUMED 0.1 Torr absolute and 25 °C at deposition, distinct from hot cracking zone |
| Utilisation | ASSUMED complete isolation of formed dimer | ASSUMED 50% of charge reaches accepted parts |
| Limits, choice | Feed receipt through drying, including solvent recovery and waste collection | Dimer charging through venting, including wall deposits and cold trap. Parts supply, cleaning, masking and downstream use outside |

## Calculated screening balances

**Patent conditions [3], not plant data.** The preferred atmospheric reactor runs at
950 °C with 0.03–0.06 s contact time and 1–10 mmHg p-xylene partial pressure.
Steam dilution is 50–300 mol/mol xylene, most preferably 100–200. At 120 mol/mol
the ideal binary inlet gives 760 / 121 = 6.28 mmHg p-xylene. Cool the effluent
before liquid capture. Keep the quench bath below about 300 °C, preferably 100–250 °C.

**Dimer.** Use 2 C8H10 → C16H16 + 2 H2 and the competing net reaction
n C8H10 → (C8H8)n + n H2. Ignore chain ends and other cracking products.
At an ASSUMED 20% conversion per pass and 80% selectivity on converted C8 units,
the single-pass dimer yield is 16% of fed C8 units. With complete recovery
of unreacted feed, overall yield on fresh C8 units is 80%.

- Dimer plus polymer = 1,000 / 0.80 = 1,250 kg, including **250 kg polymer purge**.
- Using rounded formula masses (C = 12.01, H = 1.008), fresh xylene = 1,250 × 106.16 / 104.144 = **1,274.2 kg**. The remaining 24.2 kg exits as hydrogen equivalent without credit.
Table II [3] reports **0–11.1% yield** across reactor alloys at 950 °C and
120 mol steam/mol xylene. The patent does not define the yield basis.
The assumed 16% exceeds every reported value. For sensitivity only, interpret
the highest result as 11.1% of furnace-feed C8 units recovered as dimer.
Hold selectivity at an assumed 80% so fresh demand and polymer purge stay
fixed. Conversion then equals yield / 0.80. Zero yield cannot supply the product.

| Case per tonne of isolated dimer | Pass yield | Conversion | Furnace p-xylene (kg) | Recycled p-xylene (kg) | Gross dilution steam (t) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Optimistic assumption | 16% | 20% | 6,371.0 | 5,096.8 | 129.7 |
| Table II maximum interpreted on feed | 11.1% | 13.875% | 9,183.4 | 7,909.2 | 187.0 |

Furnace xylene equals fresh feed divided by conversion, and recycle equals
furnace minus fresh feed. Steam (t) = furnace xylene (kg) × 120 × 18.016 / 106.16 / 1,000.
Even the optimistic case needs about **130 t steam/t dimer**. Keep pyrolysis
provisional until its steam generation, superheating and quench cooling duties
can be compared with precursor and separation duties for Hofmann elimination.
In the life-cycle inventory (LCI), model heat recovery and condensate return
before estimating net fuel and water purchases. Separate quench solvent
circulation cancels under complete recovery. Its rate and makeup remain OPEN.

**Recovery.** Filter polymer and decant condensed water. Distil a light
fraction containing benzene and toluene to a separate purge for recovery or
treatment before returning xylene. Both form during cracking [2]. With steam
alone, [2] reports about 2:1 polymer/toluene by weight. That comparison cannot
size the purge for this dimer quench. Both aromatics are omitted from the
simplified balance above. Crystallise dimer from concentrated bottoms, filter
and dry. Verify solids partitioning, mother liquor losses and impurity buildup.

**Coating.** Sublime dimer, split C16H16 → 2 C8H8 in a hot zone,
then polymerise on cooler surfaces under vacuum without solvent [5].
Assume complete cracking and mass fractions of charge of 50% on parts,
40% on walls and 10% captured in the cold trap as organic residue.
Each kg of useful film takes **2 kg dimer**, leaving 0.8 kg on walls
and 0.2 kg in the trap. For an ASSUMED 0.2 kg charge per batch,
1 kW average pump draw and 4 h pumping, ten batches require
**40 kWh/kg film** for vacuum alone. At 25% utilisation the same
charge and cycle require 4 kg and 80 kWh/kg. **Deposition yield governs
the life-cycle inventory**, even with perfect stoichiometric mass retention.

## Overlap with the library

Checked `coverage.yaml` and process manifests against the issue descriptions supplied for #1682. No library process makes a vapour-deposited coating.

| Entry or issue | Interface |
| --- | --- |
| `p-xylene-1` (#1102) | Candidate feed at 99.76 wt% per coverage. Check impurity fate before linking. |
| `btx-1`, `toluene-disproportionation-1` | Upstream xylene sources requiring isomer separation. Avoid counting them again with purified feed. |
| `chlor-alkali-1`, `chlorine-from-hcl-1` | Alternative chlorine supplies for C and D only. HCl recovery remains OPEN. |
| #1367 thin-film deposition | Share vacuum, trapping and batch energy accounting. Keep dimer chemistry here. |
| #1344 ionomers, specialty plastics [1] | Shared chapter only. Coordinate scope with parent trackers #306 and #174. |

## Source register

Only factual summaries and original calculations are used. No redistribution rights assumed for chapter or patent text, drawings or tables. Selected passages and cited tables read in the linked patent PDFs. Locators use printed columns and lines.

1. [Ullmann’s, Specialty Plastics, original edition](https://doi.org/10.1002/14356007.a24_529), §3.2 pp. 20–22 and §3.4 p. 23 per issue. Discovery reader’s scope note only, chapter and pagination independently unverified. No numerical inputs.
2. [US3412167A](https://patentimages.storage.googleapis.com/cb/c2/8c/db2aa8d7f70bc6/US3412167.pdf), Col. 1, lines 25–37 and 54–59 (by-products and historical 800–1,000 °C range), col. 2, lines 1–7 and col. 3, lines 11–26 (Table I, weight ratios).
3. [US3311668A](https://patentimages.storage.googleapis.com/e4/4c/46/b44864313c6ddd/US3311668.pdf), Col. 3, lines 5–12 (steam), col. 4, lines 53–61 (solvent), col. 5, lines 4–20 and 41–66 (quench, reactor and recovery), col. 9, lines 14–25 (Table II, alloy comparison).
4. [US4853488A](https://patentimages.storage.googleapis.com/e0/8d/e4/5dd55d75c4bc31/US4853488.pdf), Col. 1, lines 24–43 and 64–68 through col. 2, lines 1–6 (formula III and precursor), col. 2, lines 22–35 (promoted elimination from hydroxide, reported molar yields above 80% apply only to that route).
5. [Gorham, US3342754A](https://patentimages.storage.googleapis.com/9c/7c/ea/a4e299acc3e72f/US3342754.pdf), Col. 1, lines 18–33 (Szwarc), col. 2, lines 39–55 (450–700 °C cleavage and condensation), col. 6, lines 24–36 and 49–64 (chlorination and room-temperature deposition of the chloro derivative, no useful-part capture fraction).

## Next decision

Seek review of this boundary before a **dimer-only block flow diagram**.
Obtain measured conversion, selectivity, gas composition, quench ratio and
isolated purity at the cited contact times. Confirm the yield denominator. Test an ideal hot gas and NRTL liquid model
against water–xylene phase data and measure dimer solubility and fouling kinetics.
Quantify furnace fuel, steam, cooling, drying and electrical duties. Review hot
flammable gas containment, plugging, vent treatment and materials compatibility.
For coating, obtain supplier batch logs, weighed residues, heater and trap duties
and metered pump energy before publishing an inventory. Review and Project updates
remain pending. No equipment layout is proposed.
