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
| Vacuum and temperature | OPEN reactor total pressure and design temperature | ASSUMED 0.1 Torr absolute and 25 °C at deposition, distinct from hot cracking zone |
| Utilisation | ASSUMED complete isolation of formed dimer | ASSUMED 50% of charge reaches accepted parts |
| Limits, choice | Feed receipt through drying, including solvent recovery and waste collection | Dimer charging through venting, including wall deposits and cold trap. Parts supply, cleaning, masking and downstream use outside |

## Calculated screening balances

All scenario inputs below are **ASSUMED** sensitivity cases. They carry no plant performance claim.

**Dimer.** Use 2 C8H10 → C16H16 + 2 H2 and the competing net reaction
n C8H10 → (C8H8)n + n H2. Ignore chain ends and other cracking products.
At 20% conversion per pass and 80% selectivity on converted C8 units,
the single-pass dimer yield is 16% of fed C8 units. With complete recovery
of unreacted feed, overall yield on fresh C8 units is 80%.

- Dimer plus polymer = 1,000 / 0.80 = 1,250 kg, including **250 kg polymer purge**.
- Using rounded formula masses (C = 12.01, H = 1.008), fresh xylene = 1,250 × 106.16 / 104.144 = **1,274.2 kg**. The remaining 24.2 kg exits as hydrogen equivalent without credit.
- Furnace feed = 1,274.2 / 0.20 = 6,371 kg, including **5,096.8 kg recycled xylene**. Separate quench solvent circulation cancels at steady state under complete recovery. Its rate, makeup and steam condensate load remain OPEN.

Proposed recovery sequence after quench is polymer filtration, water decanting,
xylene distillation and return, then dimer crystallisation, filtration and drying.
Verify solids partitioning, mother liquor losses and the purge needed for real feed impurities.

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

Only factual summaries and original calculations are used. No redistribution rights assumed for chapter or patent text, drawings or tables. Patent locators refer to unpaginated HTML.

1. [Ullmann’s, Specialty Plastics, original edition](https://doi.org/10.1002/14356007.a24_529), §3.2 pp. 20–22 and §3.4 p. 23 per issue. Discovery reader’s scope note only, chapter and pagination independently unverified. No numerical inputs.
2. [US3412167A](https://patents.google.com/patent/US3412167A/en), description of prior steam pyrolysis, indexed excerpt read. The 800–1,000 °C range is a historical comparison only.
3. [US3311668A](https://patents.google.com/patent/US3311668A/en), description of aromatic solvent collection, indexed excerpt read. Supports liquid capture, no verified quench ratio.
4. [US4853488A](https://patents.google.com/patent/US4853488A/en), description around formula III, indexed excerpt read. Reported molar yields above 80% concern promoted elimination from hydroxide, independent of the thermal scenario.
5. [Gorham, US3342754A](https://patents.google.com/patent/US3342754A/en), description of cyclic dimer cleavage and room-temperature collection, selected passages read. The disclosed 450–700 °C cleavage range gives no useful-part capture fraction.

## Next decision

Seek review of this boundary before a **dimer-only block flow diagram**.
First check full patent examples for residence time, selectivity, gas composition,
quench ratio and isolated purity. Test an ideal hot gas and NRTL liquid model
against water–xylene phase data and measure dimer solubility and fouling kinetics.
Quantify furnace fuel, steam, cooling, drying and electrical duties. Review hot
flammable gas containment, plugging, vent treatment and materials compatibility.
For coating, obtain supplier batch logs, weighed residues, heater and trap duties
and metered pump energy before publishing an inventory. Review and Project updates
remain pending. No equipment layout is proposed.
