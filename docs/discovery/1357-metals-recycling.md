# Metals recycling: used beverage cans to remelted aluminium

[Issue #1357](https://github.com/ChemE-as-Code/process-library/issues/1357) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Unreviewed discovery brief.** No process ID is reserved. Calculation maturity and review are not assessed.

**Recommendation: model baled used beverage cans (UBC) as the scrap and aluminium as the recovered metal.** The cans are
shredded, decoated in a kiln and melted without salt. The skimmed dross is treated separately to recover its metal.

**Main results, per tonne of baled cans holding 940 kg of metal:**

- **Metal tapped from the melting furnace: 876 kg**, or 93.2% of the metal in the scrap (*calculated*).
- **Metal after dross treatment: 926 kg**, or 98.5%. The 98.5% is a published model result [1], used here as an input.
- **Metal lost as oxide: 14 kg** (*calculated*).
- **Largest residue: 89 kg of dross** (*calculated*). Treating it leaves 40 kg of non-metallic residue.
- **Energy: 4.1 GJ per tonne of ingot** for a mixed charge in which cans are about a third of the metal [2]. A figure for
  cans alone is **OPEN**.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source.

## Why this scrap and this metal

- **No library entry covers it.** The [aluminium alloys brief, #841](841-aluminium-alloys.md), leaves can recycling to this issue.
- **The scrap has a published composition and a published recovery**, both from the same mass-balance study [1].
- **It runs at industrial scale.** US producers melted 1,511 million lb of used cans in 2023 [3, p. 9], or about 686,000 t
  (*calculated*).
- **The scrap is uniform.** Can alloys typically hold 0.9% Mn and 1.95% Mg [4, p. 5761], so the metal can return to can sheet.

**Named plant:** Novelis in Latchford, UK. A 2024 announcement adds 85,000 t/a of can recycling capacity, more than
doubling the plant. It includes shredding, sorting, decoating, melting and a dross house [5]. Whether the new line is
running is **OPEN**.

## Difference from neighbouring briefs

| Entry | What it covers | Why this case is different |
| --- | --- | --- |
| [Aluminium alloys, #841](841-aluminium-alloys.md) | Dross, incineration bottom ash and shavings, melted under salt to AlSi9Cu3 cast alloy | Here the feed is coated can scrap. It needs decoating, is melted without salt and stays a wrought alloy |
| [Waelz oxide, #1714](1714-waelz-oxide.md) | Zinc oxide fumed from steelworks dust in a kiln | Other metal. The product is an oxide, not a metal |
| [Lithium-ion battery recycling, #1108](1108-lithium-ion-battery-recycling.md) | Black mass leached to nickel, cobalt and lithium salts | Wet chemistry. Aluminium is an impurity there |
| [Material recovery facility, #1133](1133-material-recovery-facility.md) | Sorting of household recyclables. Aluminium bales are one output | **Upstream.** It stops at the bale, and this case starts there |
| `aluminium-1` | Primary aluminium from alumina by electrolysis | Its `DESIGN.md` excludes scrap remelting |
| `iron-steel-1` | Steel from ore, with 190 kg of steel scrap per tonne as converter charge | Other metal. Scrap is a minor feed |
| `copper-sx-ew-1` | Copper cathode from leached ore | Other metal, no scrap |
| `aluminium-secondary` in `lci/open/` | Open estimate for remelted scrap with **ASSUMED** energy | Has no scrap composition, yield or residues. A process folder could replace it |

**Overlap with #841:** both treat dross under salt. A process folder should share that block and not model it twice.

## Boundary

**Functional unit: 1 t of baled used cans, as received at the plant gate.** To convert to 1 t of recovered metal, multiply
by 1.080 (*calculated*, 1,000 / 925.9).

| Item | Treatment |
| --- | --- |
| Inside | Bale breaking, shredding, magnetic separation, decoating with afterburner, melting, holding, skimming, casting, dust filters, dross treatment |
| Outside | Collection, deposit schemes, sorting and baling, ingot rolling, can making, use of the non-metallic residue |
| Not in the balance | Primary metal and alloying additions, fuel and combustion air, lime, filter media, refractory. Amounts for a can-only charge are **OPEN** |
| Scale | 85,000 t/a of bales, **ASSUMED** at the size of the Latchford addition [5]. At 7,500 h/a (**ASSUMED**) that is 11.3 t/h |

**The bales enter burden-free** under the library's `aluminium-recycling` cut-off in `lci/mappings.yaml`. No credit is
given for avoided primary metal.

## Process chain

1. **Shred** the bales. This frees trapped water and contaminants. Magnets take out steel [2, p. 39].
2. **Decoat** at about 550–570 °C with a few percent of excess oxygen [4, p. 5757]. The paint and lacquer burn off, and an
   afterburner destroys the vapours.
3. **Melt** the hot shreds in a gas-fired furnace by submerging them in liquid metal, without salt
   (**ASSUMED** arrangement).
4. **Hold, adjust and cast.** Primary metal and alloying additions bring the melt to specification [2, p. 39].
5. **Treat the dross** in a salt-covered rotary furnace. Then process the salt slag to return salt and metal granules
   [1, pp. 30–32].

**Decoating has to be complete but not excessive.** Leftover char and oxidised metal both raise the dross [6, p. 71]. In
laboratory melts, coated sheet gave two to three times as much dross as bare sheet [6, abstract].

## Scrap composition

The 94.0 / 0.8 / 5.2 split is published [1, Table II]. **How the 5.2% of foreign material divides is ASSUMED.**

| Component | kg per t of bales | Basis |
| --- | ---: | --- |
| Metal | 940 | [1, Table II], treated as pure aluminium (**ASSUMED**) |
| Aluminium oxide | 8 | [1, Table II] |
| Coatings, part that burns | 22.5 | **ASSUMED**: 30 kg of coatings, of which 75% burns |
| Coatings, mineral ash | 7.5 | **ASSUMED**: the other 25% |
| Moisture | 20 | **ASSUMED**, equal to the 2% allowance in a buyer's moisture deduction [7, p. 5] |
| Loose steel | 1 | **ASSUMED** |
| Dirt | 1 | **ASSUMED** |
| **Total** | **1,000** | |

- **Coating mass:** tests on Norwegian deposit cans point to 3–4% [4, p. 5759]. We take the low end.
- **Ash share:** 75% of the coating burnt off in tests on another painted sheet [6, p. 72]. Can coatings may differ.
- **Dross-forming part of the feed:** oxide, ash and dirt, together 16.5 kg or 1.65%. New oxide formed in the furnace adds to it.
- **Bales vary.** The US industry also quotes about 94% metal, but reports bales as low as 85% [8, p. 6].

## Mass balance per tonne of baled cans

**All flows are *calculated* from the composition above and these parameters:**

| Parameter | Value | Basis |
| --- | --- | --- |
| Overall metal recovery | 98.5% | Model result for end-of-life cans in the EU, 2002 [1, Table IV] |
| Metal in cooled dross | 60% | [1, p. 30] |
| Non-metals leaving as filter dust | 3% in melting, 5% in dross treatment | [1, p. 30] |
| Metal oxidised in the salt furnace | 3% of the dross metal | [1, p. 30], fixed-axle rotary furnace |
| Salt slag | 50% salt, 8.5% metal | [1, p. 30], same furnace |
| Metal in slag that is recovered | 75%, the rest oxidises | [1, pp. 31–32] |
| Metal oxidised before the dross leaves | 10.6 kg, or 1.13% | *Calculated* so that the overall recovery is 98.5% |

Oxidation takes up 0.889 kg of oxygen per kg of aluminium (2 Al + 1.5 O₂ → Al₂O₃).

### Step 1: decoating and melting

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Baled cans | 1,000.0 | **Metal tapped** | **876.1** |
| Oxygen taken up by metal | 9.5 | Dross: 53.2 metal, 35.5 non-metals | 88.7 |
| | | Filter dust | 1.1 |
| | | Steel to scrap | 1.0 |
| | | Moisture to off-gas | 20.0 |
| | | Coatings burnt to off-gas | 22.5 |
| **Total** | **1,009.5** | **Total** | **1,009.4** |

The 0.1 kg difference is rounding. The arithmetic runs as follows:

- Non-metals: 16.5 from the feed + 10.63 × 1.889 formed = 36.6 kg. Less 3% to dust, 35.5 kg reach the dross.
- Dross: 35.5 / (1 − 0.60) = 88.7 kg, with 53.2 kg of metal.
- Metal tapped: 940 − 10.6 − 53.2 = 876.1 kg (rounded from unrounded values).

### Step 2: dross treatment

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Dross | 88.7 | **Metal recovered** | **49.8** |
| Salt | 44.1 | Salt returned | 44.1 |
| Oxygen taken up by metal | 3.1 | Non-metallic residue | 40.1 |
| | | Filter dust | 1.9 |
| **Total** | **135.9** | **Total** | **135.9** |

Between the furnace and the slag plant there are 88.1 kg of salt slag. Salt is shown as fully returned (**ASSUMED**). Real
furnaces also evaporate about 4.5 kg of salt per tonne of charge [1, p. 30], or 0.4 kg here, which must be made up.

### Whole plant

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Baled cans | 1,000.0 | **Metal, tapped and recovered** | **925.9** |
| Oxygen taken up by metal | 12.5 | Non-metallic residue | 40.1 |
| | | Coatings burnt to off-gas | 22.5 |
| | | Moisture to off-gas | 20.0 |
| | | Filter dust | 3.0 |
| | | Steel to scrap | 1.0 |
| **Total** | **1,012.5** | **Total** | **1,012.5** |

**The balance closes because it was built that way.** It does not prove the plant data.

### Metal recovery against the scrap composition

| Metal | kg | Share of metal in the scrap |
| --- | ---: | ---: |
| Tapped from the melting furnace | 876.1 | 93.2% |
| Recovered from dross | 49.8 | 5.3% |
| Lost: oxidised in decoating, melting and dross cooling | 10.6 | 1.1% |
| Lost: oxidised in dross treatment | 1.6 | 0.2% |
| Lost: oxidised in slag processing | 1.9 | 0.2% |
| **Total** | **940.0** | **100.0%** |

**Recovery and yield are different numbers.** The recovery is 98.5% of the metal in the bale. The yield is 92.6% of the bale
weight, because the bale also holds oxide, coatings and water.

### Off-gas from the coatings

Burning the 22.5 kg of coatings needs 41 kg of oxygen and gives 53 kg of CO₂ and 10 kg of water (*calculated*). This treats
them as equal masses of epoxy C₂₁H₂₄O₅ and polyester C₈H₆O₄, the formulas in [6, p. 72], burnt completely. Applying them
to can coatings is **ASSUMED**. The oxygen is not in the tables above, which show the coatings as they leave the metal.

### Checks

| Quantity | This brief | Other evidence | Result |
| --- | ---: | --- | --- |
| Mass lost in decoating | 4.25% | About 4% for Norwegian deposit cans [4, p. 5759] | Agrees |
| Total metal per t of bales | 926 kg | 94% recycling yield in a North American survey [2, p. 29]. Its basis is not stated | Close |
| Dross per t of cans | 89 kg | At most 128 kg, if cans caused all the dross of the mixed charge (*calculated*, 41.2 / 0.321 [2, Table 3-1]) | Below the limit |
| Dross per t of tapped metal | 101 kg | Up to 80 kg for closed-well furnaces, as quoted in [6, p. 70] | **Above** |
| Salt slag per t of metal | 95 kg | 110 kg for cans [1, Table IV] | Lower |
| Salt per t of metal | 48 kg | 50 kg for cans [1, Table IV] | Agrees, but uses the same study's parameters |

**Two results disagree with this picture:**

- **Furnace oxidation.** The same study uses only 0.2% for a salt-free melting furnace plus 0.25% for holding [1, pp. 30–31].
  Our 1.13% also has to cover decoating and dross cooling.
- **Laboratory yield.** Small melts of used cans and packaging returned only 42–54% of the scrap mass as metal, without
  treating the dross [4, p. 5759]. This shows how much metal poor practice can trap in dross. It is not a plant figure.

### Sensitivity

| Case | Metal tapped, kg | Dross, kg | Total metal, kg | Overall recovery |
| --- | ---: | ---: | ---: | ---: |
| Oxidation before the dross leaves at 0.45% | 900 | 59 | 933 | 99.3% |
| **Reference, 1.13%** | **876** | **89** | **926** | **98.5%** |
| Oxidation doubled, 2.26% | 836 | 137 | 913 | 97.2% |
| Bales with 85% metal | 768 | 120 | 836 | 98.3% |

The 85% case keeps the reference oxidation rate. It adds 30 kg of water, 30 kg of plastics that burn completely, 15 kg of
steel and 15 kg of dirt (all **ASSUMED**). **Dross depends far more on oxidation and dirt than total recovery does.**

## Energy

No open source gave a meter reading for a plant that melts only cans. The best figure is an industry average for making
1,000 kg of can-sheet ingot [2, Table 3-1]. It covers scrap treatment, melting and casting.

| Carrier | MJ per t of ingot |
| --- | ---: |
| Heat from natural gas | 3,780 |
| Heat from diesel and LPG | 8 |
| Electricity | 337 |
| **Sum** | **4,125** |

- **The charge is mixed:** 321 kg of used cans, 235 kg of rolling-mill scrap, 209 kg of other scrap and 275 kg of primary
  and secondary ingot. Ingot and mill scrap need no decoating, so cans alone may need more heat.
- **Screening value:** applied to 876 kg of tapped metal, this gives 3.6 GJ per tonne of bales (*calculated*). Using it for
  cans is **ASSUMED**.
- **Fuel CO₂:** about 207 kg per tonne of ingot (*calculated* for methane at 802.6 kJ/mol, lower heating value **ASSUMED**).
- **Dross treatment energy: OPEN** and not included. #841 has data for a similar furnace.
- **Heat from the coatings** can replace some fuel. How much is **OPEN**.

## Residues, emissions and hazards

| Stream | Amount per t of bales | Destination |
| --- | ---: | --- |
| Dross | 89 kg | Dross treatment, inside the boundary |
| Non-metallic residue | 40 kg | Cement and similar uses are reported [1, p. 32]. Local acceptance **OPEN** |
| Filter dust | 3 kg, without lime or salt | Disposal or recovery **OPEN** |
| Steel | 1 kg | Steel scrap |
| Off-gas | 53 kg CO₂ from coatings, plus fuel CO₂ | Afterburner, then dust filter |

- **Acid gases:** the mixed-charge average is 0.032 kg of HCl and 0.006 kg of HF per tonne of ingot [2, Table 3-1]. PVC
  labels in the bales would add chlorine.
- **Dioxins, metals in dust and VOC limits: OPEN.** The US rule for delacquering kilns could not be read (see below).
- **Water in the melt** can cause an explosion, so scrap is dried first [4, p. 5757].
- **Dirty scrap and residues** can release hydrogen, methane, phosphine and hydrogen sulfide [6, p. 71]. Keep dross dry.
- **Rejects at the gate:** aerosol cans, closed containers, batteries and ammunition [7, p. 3].

## Before opening a folder

**Keep P3.** The composition and recovery support a concept balance, but both come from one modelling study with 2002 data.

| Needed | Why |
| --- | --- |
| Weighed campaign on cans alone: bales, tapped metal, dross and dust | Replaces the back-calculated 1.13% oxidation |
| Gas and power of the decoater and the melter, metered separately | Gives energy for cans alone |
| Bale assay: moisture, coatings, plastics, steel and dirt | Replaces the **ASSUMED** split of the 5.2% |
| Magnesium loss, primary metal and alloying additions | Magnesium oxidises first, so the tapped metal may miss the can-sheet specification |
| Permit of a can recycling plant | Limits and measured emissions |
| Choice of on-site or off-site dross treatment | Decides between a recovery of 93.2% and 98.5% at the gate |

## Source register

All were read in part on 2026-12-31, at the places cited. Facts are restated in our own form. No table or figure is copied.

1. U. M. J. Boin and M. Bertram, *Melting Standardized Aluminum Scrap: A Mass Balance Model for Europe*, JOM, August 2005,
   pp. 26–33, [copy at the International Aluminium Institute](https://alustory.international-aluminium.org//wp-content/uploads/2022/03/aluminium_scrap_recy_1192024928.pdf).
   No open licence found, so single facts only. Main source of the balance.
2. Sphera for The Aluminum Association, [*Life Cycle Assessment of North American Aluminum Cans*](https://sphera.com/wp-content/uploads/2024/06/2021-Alumium-Can-Full-LCA-Report.pdf),
   v1.0, 19 May 2021. All rights reserved, single facts only. Only surveyed plant flows are used, no impact results.
3. The Aluminum Association, [*2024 Aluminum Can KPI Report*](https://www.aluminum.org/sites/default/files/2024-12/2024_Aluminum-Can-KPI-Report_Final.pdf).
   The US Geological Survey reports less: about 501,000 t of can scrap consumed in 2021
   ([Minerals Yearbook, table 4](https://pubs.usgs.gov/myb/vol1/2021/myb1-2021-aluminum.pdf)), against about 725,000 t here for that year. The cause is **OPEN**.
4. S. Bao, S. Eggen, M. Syvertsen and A. Kvithyld, *Collection, Thermal Treatment, and Remelting End-of-Life Al Packaging in
   Norway*, JOM 75 (2023), [doi:10.1007/s11837-023-06195-6](https://doi.org/10.1007/s11837-023-06195-6). CC BY 4.0.
5. Novelis, [press release on Latchford](https://investors.novelis.com/news-events/press-releases/detail/1353/novelis-doubles-capacity-to-recycle-used-beverage-cans-in-uk),
   17 July 2024. A plan, with commissioning due to start in December 2026.
6. A. Vallejo-Olivares et al., *Effects of Compaction and Thermal Pre-treatments on Generation of Dross and Off-Gases in
   Aluminium Recycling*, Journal of Sustainable Metallurgy 10 (2024) 69–82,
   [doi:10.1007/s40831-023-00773-3](https://doi.org/10.1007/s40831-023-00773-3). CC BY 4.0. Tests on painted roofing sheet, not cans.
7. Novelis, [*North America UBC Product Quality Specification*](https://b2b.mps.novelis.com/_assets/content/NovelisUBCProductQualitySpecificationsRev6-092619.pdf),
   revision 6, September 2019.
8. The Aluminum Association, [*Four Keys to Circular Recycling*](https://www.aluminum.org/sites/default/files/2021-10/AA_ContainerDesignGuide.pdf).
   It cites a review for the 94%, so it may not be independent of [1].

**Not reached, so OPEN:** the EU reference document for non-ferrous metals (site unavailable), 40 CFR 63 subpart RRR on eCFR
(captcha), and the review by Capuzzi and Timelli, *Metals* 8 (2018) 249 (refused by the publisher and the university archive).

**Encyclopedia records:** [Kirk-Othmer](https://doi.org/10.1002/0471238961), Metals Recycling and Recycling, Metals. Titles only,
as listed in the issue. No values were taken from them.
