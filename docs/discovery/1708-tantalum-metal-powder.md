# Tantalum metal and capacitor powder

[Issue #1708](https://github.com/ChemE-as-Code/process-library/issues/1708) · Proposed brief for review. No process ID, calculation rating or design approval.

## First boundary

Start with purchased dry potassium heptafluorotantalate (K₂TaF₇). Choose metered sodium reduction because published experiments compare feed strategies on both powder size and recovery. Stop at classified, dry, passivated capacitor powder. **ASSUMED** screening target of at least 1 m²/g by BET after finishing. Require a customer test protocol for specific charge, leakage, pressing and sintering before claiming capacitor qualification. Limits for oxygen, nitrogen, carbon, residual fluoride, alkalis, Mg, Fe and Nb remain open.

The local coverage register and chemical records show no competing Ta metal route. Reserve concentrate, HF digestion, Ta/Nb separation and refined salt or oxide production for [#795](https://github.com/ChemE-as-Code/process-library/issues/795) to keep ore-dependent recovery outside the metal yield. The related niobium (#1196) and ferroniobium (#785) issues concern different products. Issue comparison uses the supplied scope summaries. Exclude anode pressing, sintering, anodising, component assembly and semifinished metal working.

## Route evidence

- **Fluoride feed.** [Materials Transactions 46 (2005), 272–276](https://doi.org/10.2320/matertrans.46.272), open abstract reviewed. Metering both feeds gave 2–3 µm spherical particles and 90% powder yield versus 80% with the entire charge added together. These results do not establish finished BET or electrical performance. **ASSUMED** stirred molten KCl bath at 850 °C under argon for screening. Feed rate and heat removal constrain temperature excursions and particle growth. Pressure, hold time and actual bath composition need confirmation.
- **Oxide variant.** [J. Korean Powder Metall. Inst. 25 (2018), 390–394](https://doi.org/10.4150/KPMI.2018.25.5.390), open abstract and experimental sections reviewed. Ta₂O₅ + 5 Mg → 2 Ta + 5 MgO. Mg vapour contacts solid oxide under argon without the fluoride bath. Tests at 1073–1223 K for 10 h gave particles around 50–300 nm after acid removal of MgO. Higher temperature promoted coarsening. Even the minimum oxygen content was about 1.3 wt% at 1173 K. Investigate for higher surface area once isolated yield, residual Mg, deoxidation and passivation losses are known.
- **Ingot branch.** Keep compacted metal bars and sorted scrap on a separate vacuum melting boundary. [Metals 6 (2016), article 287](https://doi.org/10.3390/met6110287), open experimental and results sections reviewed, tested electron beams at 18–21.6 kW for 2–20 min on scrap. Evaporation removes impurities and can cost Ta. Obtain charge-specific ingot recovery before scaling. Vacuum arc remelting is an alternative with operating data and yield open. Returning ingot to powder via hydriding, grinding, screening and dehydrogenation would require separate size and hydrogen specifications.

[Ullmann’s, Tantalum and Tantalum Compounds, pub2](https://doi.org/10.1002/14356007.a26_071.pub2), §§5.1–5.3 pp. 601–603 and §7 pp. 604–605, is a discovery pointer only. The issue reports a prior reading. No independent full-text review or numerical use here. References support factual notes only. No rights to redistribute source text, figures or tables are assumed.

## Screening balance

**ASSUMED throughout this calculation** including rounded atomic masses, ideal splits and scale. A hypothetical Ohio, USA site ships 100 t/year in 1,000 batches of 100 kg. Divide the following kg per tonne shipped by ten for one batch. Use pure feeds and complete single-pass conversion without catalyst or side reactions. Apply the metered study's yield as an assumed Ta recovery, assigning all losses to captured fines.

1. K₂TaF₇ + 5 Na → Ta + 2 KF + 5 NaF. For 999 kg shipped Ta, reduce 1,110 kg contained Ta (1,110/181 kmol). Cool and break up the salt cake. Verify absence of reactive metal before washing. Filter and segregate the fluoride wash slurry. No salt or water recycle credit pending solubility, recovery and contamination tests.
2. Dry and thermally agglomerate retained powder. Model 2 kg oxygen pickup before Mg deoxidation and 1 kg retained during final controlled passivation. Mg + [O] → MgO consumes 3 kg Mg. Separately acid-leach the 5 kg MgO via MgO + 2 HCl → MgCl₂ + H₂O. Rinse, dry, passivate, screen and pack. Oxygen inputs are net uptake. Inert carrier and unchanged purge gas cancel.

| Inlet | kg | Outlet | kg |
| --- | ---: | --- | ---: |
| Dry K₂TaF₇ | 2403.978 | Powder including surface oxygen | 1000 |
| Liquid Na | 705.249 | Captured Ta fines | 111 |
| KCl diluent | 1000 | Wash slurry including salts | 32999.227 |
| Wash water | 30000 | Spent leach and rinse | 1014.125 |
| Mg metal | 3 | | |
| Oxygen | 3 | | |
| HCl equivalent | 9.125 | | |
| Leach and rinse water | 1000 | | |
| **Total** | **35124.352** | **Total** | **35124.352** |

Wash carries 711.381 kg KF, 1287.845 kg NaF and unchanged KCl plus water, allowing for rounding. This is a combined discharge including undissolved solids. Leach carries 11.875 kg MgCl₂ and 1002.25 kg water. Neither stream is treated for discharge within the balance.

Element check in kg using Ta 181, Na 23, K 39, F 19, Mg 24, Cl 35.5, H 1 and O 16. Ta closes as 999 + 111. All Na (705.249), F (815.635) and K (478.343 from feed plus 1000 × 39/74.5 from diluent) leave in wash. All Mg (3) leaves in leach. Oxygen in is 31000 × 16/18 + 3 and out is 31002.25 × 16/18 + 1. Chloride and hydrogen follow the unchanged diluent and balanced leach equation.

## Interfaces and review gates

- No library source identified for concentrate, K₂TaF₇, refined Ta₂O₅ or the reductant metals. Upstream candidates include `hydrogen-fluoride-1` and `potassium-hydroxide-1` (brief only). Screen `chlor-alkali-1` for treatment caustic, `hydrated-lime-1` for fluoride precipitation, `hydrogen-chloride-1` for leach acid and `demineralised-water-1` for washing. Caustic cannot supply metallic Na directly. Check `asu-1` for inert utility service where nitrogen is acceptable. It lacks argon recovery, so budget purchased Ar.
- [NIOSH on tantalum](https://www.cdc.gov/niosh/npg/npgd0585.html) flags pyrophoric powder. Validate inert containment, dust controls and passivation before air exposure. Separate molten sodium from wet operations because [water contact releases heat and hydrogen](https://cameochemicals.noaa.gov/react/45). Check residual Mg for hydrogen evolution in acid. Review HF release if acid contacts fluoride waste. The [NIOSH REL for inorganic solid fluorides](https://www.cdc.gov/niosh/npg/npgd0559.html) is 2.5 mg/m³ as F, time-weighted average. Assess HF separately. NORM carryover remains open pending U/Th assays of incoming intermediates and residues.
- **Next deliverable for review** is a batch block flow diagram with separate wash and acid circuits. The weakest estimates are wash volume, salt loading, oxygen uptake and the allocation of yield loss. Request measured cake assays, liquor splits, Mg excess, acid demand and finished BET before an inventory. Check molten salt phase data and aqueous electrolyte solubility with solids, corrosion compatibility, reaction calorimetry, cooling duty, furnace electricity, vacuum, drying heat and argon use before a balanced flowsheet. No progression to 3D is proposed.
