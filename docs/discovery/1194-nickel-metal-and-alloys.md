---
stage: design-brief/v1
issue: 1194
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: nonferrous metallurgy
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
# Refined nickel cathode from matte, and where alloys begin

[Issue #1194](https://github.com/ChemE-as-Code/process-library/issues/1194) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · P3.
Unreviewed brief. No process ID reserved; calculation maturity unassessed.

**Recommendation: model refined nickel cathode made from nickel-copper matte by chlorine leaching and chloride electrowinning. Leave alloy melting to a separate entry that buys this cathode.** The reference plant is the Nikkelverk refinery in Kristiansand, Norway. Its regulator publishes yearly electricity, metal output, acid, waste and emissions, and Falconbridge patents by inventors in the Kristiansand area give a plant-scale leach balance and cell data.

Three results shape the model:

- **The site used 6.06 MWh of electricity per tonne of nickel** over 2016–2023. That includes precious-metal refining, which this brief leaves outside its boundary. The nickel cells explain 2.78 MWh of it (*calculated*).
- **Chlorine can be recycled, but we cannot show that the loop closes.** The anodes release 1.21 t per tonne of nickel (*calculated* from stoichiometry), and the proposed flowsheet returns it to the leach. How much the plant recovers and how much it buys are **OPEN**.
- **Most of the site's CO₂ is not from its reported fuels.** We think it comes from carbonate reagent. That needs confirming.

**ASSUMED** marks our own choices, *calculated* marks results of the script on this page, and **OPEN** marks what we could not source. Numbers in brackets point to the [source register](#source-register).

## Refined nickel or alloy

| | Refined nickel (this brief) | Nickel alloy (separate entry) |
| --- | --- | --- |
| Feed | Matte: a sulfide of nickel, copper, cobalt and iron | Refined nickel, scrap and alloying metals |
| Main work | Separate nickel from other metals and sulfur | Melt to a composition, remove gas and carbon, cast |
| Product | Cathode, a commodity | A named grade in a stated form |
| Co-products | Copper, cobalt, precious metals, sulfuric acid | None expected; slag and scrap (our judgement) |
| Evidence read here | Regulator data, patents | None |

An alloy tonne holds other metals too, so a dataset "per tonne of nickel alloy" cannot replace nickel metal, or the reverse. No alloy recipe, melt loss or furnace energy was sourced. All of these are **OPEN**.

### Which route

| Feed | Route | Product | Where it belongs |
| --- | --- | --- | --- |
| **Matte with copper** | **Chlorine leach, chloride electrowinning** | **Cathode** | **This brief** |
| Matte | Sulfate leach, electrowinning | Cathode | Variant. Oxygen forms at the anode, so no chlorine loop. Not developed |
| Matte cast as anodes | Electrorefining; used for matte from Thompson, Canada, in the 2007 survey [6, Table IV] | Cathode | Variant. Not developed |
| Matte or mixed sulfide | Ammonia leach, hydrogen reduction | Powder, briquettes | Variant. Not developed |
| Metallic granules | Carbonyl refining | Pellets, powder | [Brief #1624](1624-nickel-carbonyl-refining.md) |
| Sulfide concentrate | Flash smelting | Matte | [Brief #786](786-primary-nickel.md), upstream |
| Laterite | Rotary kiln, electric furnace | Ferronickel | [Brief #1623](1623-ferronickel.md) |

**Why this one.** It fills the gap between #786 and the metal. It is also the only refined route for which we found open plant data for power and output together.

### Which issue keeps what

| Issue | Keeps |
| --- | --- |
| [#786](786-primary-nickel.md) | Concentrate to matte |
| **#1194** | Matte to cathode; the definition of the nickel purchased by alloy makers |
| [#1195](1195-nickel-compounds.md) | Nickel sulfate and other compounds. Its brief buys refined briquettes, a form this cathode route does not make |
| #1220 | Alloy powder, compaction and sintering |
| #1263 | Tungsten and its alloys |
| [#1159](1159-stainless-steel.md) | Stainless steel, including its nickel purchase |
| [#776](776-cobalt-refining.md) | Cobalt refining from hydroxide |
| Proposed new child | Nickel-base alloy melting. Choose one grade and form first |

## Product and basis

- **Product:** electrowon nickel cathode at the refinery gate, before packing. The specification target is at least **99.8% Ni**, the London Metal Exchange requirement reported by USGS [5, p. 3]. The plant's own assay is **OPEN**.
- **Functional unit:** 1 t of cathode. The register does not state a purity, so the balance treats its nickel tonnes as pure nickel (**ASSUMED**).
- **Per tonne contained:** at the 99.8% limit, 1 t of contained nickel is 1.002 t of cathode. The two bases differ by 0.2% at most.

### Boundary

The gate runs from matte received to cathode before packing. The register gives one electricity figure for the whole facility and no split [1a]. The electricity column is therefore our reading of which work on site it covers.

| Step or flow | Inside the proposed boundary? | In the site electricity (6.06 MWh/t Ni)? | In the site balance? |
| --- | --- | --- | --- |
| Matte grinding, leaching, copper cementation, solution purification | Yes | Yes | Metals and sulfur yes; reagents **OPEN** |
| Nickel electrowinning | Yes | Yes | Yes |
| Cobalt separation and electrowinning | Yes | Yes | Cobalt product yes; reagents **OPEN** |
| Residue roasting, copper leaching and electrowinning | Yes | Yes | Yes |
| Acid plant | Yes | Yes | Yes |
| Chlorine handling, hydrogen chloride burners | Yes | Yes | No. Circulation is listed under reagents; make-up is **OPEN** |
| Effluent treatment | Yes | Yes | Sulfate to sea only |
| **Precious-metal residue** | **Leaves as an outflow** at the boundary | Not applicable | **No. Mass and assay OPEN** |
| **Precious-metal refining** | **No, excluded** | **Yes, included.** The permit covers it on this site [1b, section 1 and Table 1]. Its share is **OPEN** | No |
| Sludge disposal | No. Sludge leaves as waste | **OPEN** | Dry iron hydroxide only |
| Mining, smelting, matte freight | No | No | No |

So the electricity figure is wider than the proposed boundary, and the balance is narrower. Do not subtract a guessed share for precious metals: the split must come from the operator.

## Flowsheet

1. **Grind** the matte.
2. **Chlorine leach** in spent nickel electrolyte. Nickel dissolves ahead of copper when the redox potential is held at 360–380 mV against a saturated calomel electrode, for about 3 h at 105–110 °C [2, col. 5, l. 23–37].
3. **Pressure leach** at 140–150 °C and 4 atm for 3 h to extract more nickel [2, col. 5, l. 60 to col. 6, l. 7].
4. **Cement copper** by adding fresh matte at 70 °C for 1.5 h [2, col. 6, l. 7–12]. Dissolved copper returns to the solids as sulfide.
5. **Filter.** Solution goes to nickel. Residue goes to copper and precious metals.
6. **Purify** the solution. Iron(II) is oxidised and drops out of a solution with more than 200 g/L Ni. Gypsum then drops out on cooling to 30 °C [7, pp. 3–4]. The permit also lists cobalt extraction with an organic diluent, and an electrolyte-purification section [1b, Table 5]. Reagents are **OPEN**.
7. **Electrowin nickel** in bagged-anode cells and return the recovered chlorine to step 2. This return is our design choice (**ASSUMED**). The cell patent says that chlorine stripped from the anolyte can be used to make fresh metal chloride [3, col. 10, l. 10–12].
8. **Roast** the residue, make acid from the gas, and recover copper by leaching and electrowinning.

The permit confirms the roaster with acid plant, a precious-metal slag furnace, a hydrogen sulfide generator and two hydrogen chloride burners [1b, Tables 1 and 5]. It does not describe how the streams connect. The place of cobalt extraction in step 6, and the order of steps 7 and 8, are **ASSUMED**.

```text
Leach        Ni3S2 + Cl2      -> 2 NiS + NiCl2          (one of several paths, ASSUMED)
Cementation  2 CuCl + S + Ni(matte) -> Cu2S + NiCl2     (simplified)
Cells        NiCl2            -> Ni + Cl2
Roast, acid  S + 1.5 O2 + H2O -> H2SO4                  (overall)
```

## Plant record

All values come from the regulator's register, which publishes what the operator reports [1a]. The per-tonne columns are *calculated*.

| Year | Electricity, MWh | Ni, t | Cu, t | Co, t | H₂SO₄, t | MWh/t Ni | MWh/t (Ni + Cu + Co) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2016 | 612,423 | 92,735 | 28,735 | 3,541 | 106,347 | 6.60 | 4.90 |
| 2017 | 555,782 | 86,495 | 22,695 | 3,473 | 91,604 | 6.43 | 4.93 |
| 2018 | 560,536 | 90,758 | 20,590 | 4,166 | 94,892 | 6.18 | 4.85 |
| 2019 | 550,356 | 92,132 | 21,962 | 4,354 | 97,302 | 5.97 | 4.65 |
| 2020 | 546,018 | 91,120 | 20,535 | 4,384 | 101,205 | 5.99 | 4.71 |
| 2021 | 548,624 | 91,246 | 20,125 | 3,982 | 94,870 | 6.01 | 4.76 |
| 2022 | 464,200 | 81,898 | 18,475 | 3,124 | 89,284 | 5.67 | 4.49 |
| 2023 | 533,066 | 95,013 | 20,086 | 3,464 | 99,534 | 5.61 | 4.50 |
| **All years** | 4,371,005 | 721,397 | 173,203 | 30,488 | 775,038 | **6.06** | **4.72** |

**Do not read 2022 as an efficiency gain.** Light fuel oil rose to 3,291 t that year, against 89–639 t in the others [1a]. At 42.7 MJ/kg (**ASSUMED**) that oil holds 0.48 MWh per tonne of nickel. Added to the electricity, it gives 6.15 MWh/t.

**Deployment** is thus proven at scale for this site. The permit allows 115,000 t of nickel, 43,000 t of copper, 6,000 t of cobalt and 135,000 t of sulfuric acid a year [1b, section 1]. The 2023 nickel output was 83% of that limit. That shows the products are made. That today's plant still follows the 1970s–1980s patents is **ASSUMED**. One sign supports it: the iron step now treats solution above 200 g/L Ni [7, p. 3], and the 1989 patent makes 232 g/L [2, Table 3].

## Balance per tonne of nickel

### Partial site balance

This is a partial balance: it leaves out the precious-metal residue and the other flows named below the table. It starts from outputs, because the register reports no feed. It uses the eight-year totals.

**ASSUMED:**

- 99% of each metal in the matte is recovered.
- Matte holds 2.25% Fe, the middle of the 2–2.5% in [6, Table IV]. The iron leaves as FeOOH.
- Acid is counted as 100% H₂SO₄.
- All sulfur in acid and in sulfate to sea comes from the matte. The register gives sulfate as a rounded 18,000 t in both 2018 and 2019, and no later year [1a].

| In | kg/t Ni | Out | kg/t Ni |
| --- | ---: | --- | ---: |
| Matte | 1,751.7 | **Nickel cathode** | 1,000.0 |
| Oxygen from air | 673.8 | Copper | 240.1 |
| Water into acid and hydroxide | 203.7 | Cobalt | 42.3 |
| | | Sulfuric acid | 1,074.4 |
| | | Sulfate to sea, as SO₄ | 196.8 |
| | | Iron hydroxide, dry | 62.7 |
| | | Unrecovered Ni, Cu and Co | 13.0 |
| | | **Precious-metal residue** | **OPEN**, not in total |
| **Total of listed values** | **2,629.2** | **Total of listed values** | **2,629.2** |

**Residual: 0.0 kg. This closes by construction** and proves only the arithmetic. The matte is what the listed outputs require. Minor elements, reagents and the cations that balance the sulfate are missing.

**The precious-metal residue is a real outflow that we cannot quantify.** The register gives no mass, assay or precious-metal output [1a]. The zero residual says nothing about it, and the matching precious metals are missing from the matte as well.

**Nickel alone:** 1,010.1 kg in, 1,000.0 kg as cathode and 10.1 kg unrecovered. Reported nickel losses are tiny: 4.4 g to air and 7.4 g to water per tonne in 2023 (*calculated* from [1a]). Nickel in sludge is **OPEN**, so the 99% is not checked.

| Recovery, all metals (**ASSUMED**) | Matte, kg/t Ni |
| --- | ---: |
| 97% | 1,779 |
| **99%** | **1,752** |
| 100% | 1,738 |

### Does the implied matte make sense?

This check is independent. The 2007 smelter survey assays the matte that Sudbury ships to this refinery [6, Table IV].

| Element | Implied by outputs, wt% | Survey matte, wt% | In survey matte per 1,010.1 kg Ni | Needed by outputs | Difference |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ni | 57.7 | 55.7 | 1,010 kg | 1,010 kg | basis |
| Cu | 13.8 | 18.0 | 326 kg | 243 kg | −26% |
| Co | 2.4 | 1.9 | 34 kg | 43 kg | +27% |
| S | 23.8 | 21.0 | 381 kg | 417 kg | +9% |

The nickel grade agrees within 2 points. Copper and cobalt do not. The refinery may now treat other feeds, or the matte may have changed since 2007. **A model needs a current feed assay.** Until then, use the implied assay, because it matches the reported products.

### Leach section

Example 3 of the 1989 patent gives flows and assays for a leach and cementation without the pressure step [2, cols. 9–10, Table 3]. Its scale is industrial: 10.5 t/h of matte. The matte is much richer in copper than today's (39% Ni, 33% Cu), so use it to test a leach model, not as the site feed.

| Element | In, kg/h | Out, kg/h | Difference |
| --- | ---: | ---: | ---: |
| **Nickel** | 5,861 | 5,859 | **0.0%** |
| Copper | 3,978 | 3,977 | 0.0% |
| Sulfur | 2,583 | 2,579 | −0.2% |
| Cobalt | 130 | 147 | +13% |
| Iron | 288 | 331 | +15% |

In = feed solution and matte; out = product solution and residue. All values are *calculated* from the table. Nickel, copper and sulfur close. Cobalt and iron do not, so take no cobalt extraction from it.

- **Extraction:** 70% of the matte nickel dissolves. The rest stays in a residue with 15% Ni.
- **With the pressure step,** the residue falls to 5.0% Ni at 54.1% Cu [2, Table 4]. If all matte copper stays in the residue, that is about 92% extraction.
- **Net rise in dissolved chloride:** 1.13 t per tonne of nickel dissolved. This is chloride in the product solution minus chloride in the feed solution. It is not a measurement of chlorine gas used.

## Chlorine, acid and alkali

| Reagent | Per t Ni | Status |
| --- | --- | --- |
| Chlorine released at the anodes | 1,208 kg | *Calculated* from NiCl₂ → Ni + Cl₂. This is the stoichiometric release at the anodes, not a measured flow |
| Chlorine make-up | – | **OPEN**. We found no figure for purchases, for chlorine recovered or for chloride lost with sludge and effluent. The reported 5 g/t emission to air (2023, *calculated* from [1a]) covers one loss only |
| Hydrochloric acid | – | **OPEN**. Two hydrogen chloride burners are on site [1b, Table 5]. This suggests acid made there from chlorine (**our inference**), which would draw on the same chlorine |
| Sulfuric acid | 1,074 kg made | Net of any own use: **OPEN** |
| Alkali | 395 kg as Na₂CO₃, or 373 kg as CaCO₃ (illustration) | **ASSUMED** from CO₂, see below |
| Boric acid, hydrogen sulfide, ammonia, extractant | – | **OPEN**. The older cell feed held 15 g/L H₃BO₃ [3, col. 10, l. 57–59] |
| Water, steam | – | **OPEN** |

**What the leach example does and does not show.** Its dissolved chloride rises by 1,130 kg per tonne of nickel dissolved (*calculated* from [2, Table 3]). That is close to the 1,208 kg released at the anodes, so recycling is plausible in size. It proves no more than that:

- The table gives no flow of chlorine gas. The rise is a difference between two solutions, so it cannot separate chlorine absorbed from any other chloride added.
- Gas that passes through unabsorbed, and chloride that leaves in the residue, do not appear in it.
- The feed solution carries dissolved copper, and the matte differs from the site's.

It is thus no independent check on chlorine use, on recovery or on loop closure, and **it is no evidence that the plant buys no chlorine**. A model must carry a make-up line until plant data settle it.

**A clue to the alkali.** The site reports 13–16 kt of CO₂ a year more than its light oil and propane can give (*calculated* from [1a], with 3.17 t CO₂ per tonne of oil **ASSUMED**). This stays steady while oil use varies 37-fold. Reported diesel and petroleum coke add below 0.4 kt. The likeliest source is a carbonate reagent that meets acid (**our inference**).

How the possible uses compare, per tonne of nickel (*calculated*):

| Basis | As Na₂CO₃ |
| --- | ---: |
| All unexplained CO₂ comes from carbonate | 395 kg |
| Neutralise the sulfate that goes to sea | 217 kg (or 164 kg NaOH) |
| Neutralise the acid from precipitating iron as FeOOH with oxygen | 75 kg |

These are illustrations, not bounds, and they must not be added. The gypsum sludge shows that calcium enters the nickel solution, so limestone or lime may be part of the answer. The register does not name the source of the CO₂, and seawater scrubbing may explain part of the sulfate.

## Electricity

### Nickel cells

The 1979 patent gives data for a cell with metal anodes: 19.1 kA, 3 V, 98.5% current efficiency and 20.6 kg/h of nickel [3, col. 11, Table 1]. Faraday's law with these inputs gives 20.6 kg/h as well, so the set is consistent.

Energy = 1,000 × 2 F × 3 V / (3,600 × 58.6934 × 0.985) = **2,782 kWh/t Ni**, as direct current.

Here F = 96,485 C/mol, 3,600 converts J to Wh, and 58.6934 g/mol is the atomic mass of nickel. Without the factor of 1,000 the result is 2.782 Wh/g, which equals 2.782 kWh/kg. The factor converts it to kWh/t.

| Change | kWh/t Ni |
| --- | ---: |
| Cell voltage 3.1 V (**ASSUMED**) | 2,874 |
| Current efficiency 95% (**ASSUMED**) | 2,884 |

### Where the site power goes

| Use | kWh/t Ni | Basis |
| --- | ---: | --- |
| Nickel cells | 2,782 | *Calculated*, [3] |
| Copper cells | 440 | 1,834 kWh/t Cu from [`copper-sx-ew-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/copper-sx-ew-1/DESIGN.md), a design value for another plant (**ASSUMED** to apply) |
| Cobalt cells | 132 | 3.2 V, 93% [3, Example 4] |
| **Not explained** | **2,705** | Rectifier losses, steam, roasting, pumps, extraction, precious metals. Split **OPEN** |
| **Site total** | **6,059** | Register, 2016–2023 |

**Do not assign all 6.06 MWh to nickel.** Copper, cobalt, acid and precious metals share it. Precious-metal refining lies outside the [proposed boundary](#boundary), but its power is inside this figure and inside the unexplained 2,705 kWh. No split is published. Equally, 2.78 MWh is too low for the refinery, because it leaves out every auxiliary.

### Operating hours

Hours do not change any kWh/t figure on this page. The site figure is annual energy over annual output, and the cell figure comes from Faraday's law. Hours only set equipment size:

| Hours per year | Nickel rate, t/h | Average site load, MW | Cells of 20.6 kg/h |
| --- | ---: | ---: | ---: |
| 8,000 (**ASSUMED**) | 11.9 | 66.6 | 577 |
| 8,760 | 10.8 | 60.9 | 527 |

Both rows use 2023 output and power. The plant's actual hours and cell count are **OPEN**.

## Allocation

1. **Subdivide first.** Nickel cells serve nickel only. Copper cells, cobalt cells and the acid plant serve their own products. Grinding, leaching and filtration are shared.
2. **Then apply the [system model](../system-model.md#2-multi-functionality).** It picks mass or economic allocation from the price ratio per kg. Acid is the largest co-product by mass and sells at a far lower price than nickel (our judgement), so economic allocation is likely. An acid price and the precious-metal value are needed to decide.
3. **Give no co-product credit** for chlorine returned to the leach. It is an internal flow. Purchased make-up carries its own burden.

Nickel averaged an estimated 15,000 USD/t in 2025 [4].

## Emissions, waste and hazards

Reported for 2023 [1a], divided by nickel output (*calculated*):

| Release | Per t Ni |
| --- | ---: |
| CO₂ | 163 kg |
| SO₂ to air | 63 g |
| Chlorine to air | 5.2 g |
| Nickel to air / to water | 4.4 g / 7.4 g |
| Ammonia to air | 8.4 g |
| Hazardous waste | 207 kg |

Hazardous waste ranged from 206 to 399 kg/t over 2016–2023. The balance explains only 76 kg of dry solids: iron hydroxide and unrecovered metal. Most of the sludge sent to the site's rock caverns, about 90%, is the wet iron sludge of step 6. Gypsum sludge makes up 6–8%, and an arsenic-bearing iron sludge 2–3% [7, pp. 3–5]. Its water content probably fills much of the gap (**OPEN**). The operator has applied to extend the caverns [8].

- **Chlorine.** The anodes release over a tonne per tonne of nickel (*calculated*). The patent draws suction on every anode hood and keeps electrolyte flowing into the anode bags, to hold chlorine out of the cell room [3, cols. 5–6]. The model needs an inventory, a scrubber and a case for loss of suction.
- **Nickel compounds.** The operator reports past excess of lung and nasal cancer among highly exposed workers at this plant [9, p. 1]. Enclose grinding and control mist over the cells.
- **Hydrogen sulfide, hydrogen chloride and hot pressurised acid** are also present [1b; 2]. **Not assessed** here.

## Library crosswalk

| Flow | Entry | Note |
| --- | --- | --- |
| Matte | None. [Brief #786](786-primary-nickel.md) proposes `nickel-matte` | Its Finnish matte has little copper. This route needs a nickel-copper grade |
| Nickel product | `nickel` in `chemicals/chemicals.yaml` | Fits cathode. In `lci/mappings.yaml` it points to a Class 1 market; the open value is a global mix. Do not use either as a benchmark for this plant |
| Copper, acid | `copper`, `sulfuric-acid` | `sulfuric-acid-1` burns sulfur, so roaster gas needs a variant |
| Copper cells | `copper-sx-ew-1` | Reuse the cell method. Different leach |
| Chlorine make-up | `chlor-alkali-1`, `chlorine` | Purchased make-up only, amount **OPEN**. Do not enter the 1.21 t released at the anodes as a purchase, and do not enter zero |
| Alkali | `sodium-carbonate`, `sodium-hydroxide` | After the reagent is confirmed |
| Cobalt metal | No registry entry found | Coordinate with #776 |
| Electricity | `power-generation-1` or a grid market | Norwegian grid for the reference site |

This brief adds no coverage entry, chemical or mapping.

## Open points

| Missing | Why it matters |
| --- | --- |
| Current matte assay and tonnage | Replaces the back-calculated feed and the assumed recovery |
| Alkali type and rate | Untracked reagent burden; tests the CO₂ inference |
| Chlorine fed to the leach, chlorine recovered, and purchases of chlorine and hydrochloric acid | Without them, loop closure is a design assumption |
| Split of the 2.7 MWh of other power, and steam | Needed before subdivision |
| Nickel in sludge | The only real test of recovery |
| Cathode assay | Confirms the grade |
| Precious-metal residue: mass and assay | Completes the partial balance |
| Electricity used by precious-metal refining | Brings the site figure back to the proposed boundary |
| Acid price and precious-metal output | Decide the allocation |
| Current cell voltage and anode type | The cell data date from the 1970s |
| One alloy grade with melt yield and energy | Starts the alloy entry |

**Next deliverable:** a block flow diagram with stream table for the implied matte. First, a person should confirm cathode as the product and ask the operator or regulator for the alkali use.

<details>
<summary>Script for the calculated values</summary>

```python
Ni, Cu, Co, Fe, S, O, H = 58.6934, 63.546, 58.9332, 55.845, 32.065, 15.9994, 1.00794
Cl, Na, C, F = 35.453, 22.98977, 12.0107, 96485.332
# Register [1a]: MWh; Ni, Cu, Co, H2SO4, light oil, propane in t; CO2 in kt; hazardous waste in t
R = {2016: (612423, 92735, 28735, 3541, 106347, 199.2, 58.0, 16.10, 37038.20),
     2017: (555782, 86495, 22695, 3473, 91604, 256.0, 73.9, 15.66, 23652.77),
     2018: (560536, 90758, 20590, 4166, 94892, 89.4, 74.9, 16.50, 26352.44),
     2019: (550356, 92132, 21962, 4354, 97302, 547.0, 105.4, 17.40, 30840.05),
     2020: (546018, 91120, 20535, 4384, 101205, 181.1, 123.8, 15.27, 20906.24),
     2021: (548624, 91246, 20125, 3982, 94870, 639.0, 127.5, 18.00, 20836.75),
     2022: (464200, 81898, 18475, 3124, 89284, 3291.0, 91.7, 23.75, 16860.92),
     2023: (533066, 95013, 20086, 3464, 99534, 281.0, 109.6, 15.44, 19700.22)}
CO2, soda = C + 2*O, 2*Na + C + 3*O
other = 0                                              # CO2 not explained by oil and propane, kt
for y, (e, n, c, k, a, oil, lpg, co2, hw) in R.items():
    x = co2 - (3.17*oil + 3*CO2/(3*C + 8*H)*lpg)/1000
    other += x
    print(y, round(e/n, 2), round(e/(n + c + k), 2), "other CO2", round(x, 1), "waste kg/t", round(1000*hw/n))
print("2022 oil MWh/t Ni", 3291*42.7/3600*1000/81898)
T = [sum(v[i] for v in R.values()) for i in range(5)]
print("totals", T, T[0]/T[1], T[0]/sum(T[1:4]))
kwh, (cu, co, acid) = 1000*T[0]/T[1], [1000*x/T[1] for x in T[2:]]

SO4, H2SO4, H2O = S + 4*O, 2*H + S + 4*O, 2*H + O
so4 = 1000*36000/(R[2018][1] + R[2019][1])
s_acid, s_sea = acid*S/H2SO4, so4*S/SO4
def matte(rec, fe=0.0225):
    m = [x/rec for x in (1000, cu, co)]
    return m, (sum(m) + s_acid + s_sea)/(1 - fe)
for rec in (0.97, 0.99, 1.0):
    m, M = matte(rec); print(rec, round(M), [round(100*x/M, 1) for x in m + [s_acid + s_sea]])
m, M = matte(0.99); iron = 0.0225*M
oxygen = s_acid*3*O/S + s_sea*4*O/S + iron*1.5*O/Fe
water = s_acid*H2O/S + iron*0.5*H2O/Fe
hydrox, lost = iron*(Fe + 2*O + H)/Fe, sum(m) - 1000 - cu - co
print("in", M, oxygen, water, M + oxygen + water)
print("out", 1000, cu, co, acid, so4, hydrox, lost, 1000 + cu + co + acid + so4 + hydrox + lost)
sn = 75.5/(1 + 1/3.1 + 1/30)                           # survey matte: NiCuCo, Ni/Cu, Ni/Co
print("survey", sn, [m[0]*x/sn for x in (sn/3.1, sn/30, 21)], "needed", m[1:], s_acid + s_sea)

# leach, [2] Table 3: feed 25 m3/h, product 20 m3/h, matte 6410 + 4130, residue 8125 kg/h
for el, a, b, c, d in (("Ni", 70, 232, 39, 15), ("Cu", 20, 0.2, 33, 48.9), ("Co", 1, 4.8, 1, 0.63),
                       ("Fe", 1, 9.8, 2.5, 1.66), ("S", 19*S/SO4, 26*S/SO4, 23, 29.6)):
    i, o = 25*a + 105.40*c, 20*b + 81.25*d; print(el, round(i), round(o), f"{100*(o - i)/i:+.1f}%")
nid = 20*232 - 25*70
print("dissolved", nid/4110.6, "net rise in dissolved chloride per Ni", (20*282 - 25*95)/nid, "with autoclave", 1 - (5.0/54.1)/(39/33))

ew = lambda V, ce, M: 1000*2*F/3600*V/ce/M             # kWh/t of a divalent metal
cells = [ew(3, 0.985, Ni), cu/1000*1834, co/1000*ew(3.2, 0.93, Co)]
print("cell kg/h", 19.1*3600/(2*F)*Ni*0.985, "kWh/t", kwh, cells, kwh - sum(cells))
print(ew(3.1, 0.985, Ni), ew(3, 0.95, Ni), "Cl2", 2000*Cl/Ni)
print("soda for FeOOH", iron/Fe*soda, "CaCO3 from CO2", 1e6*other/T[1]*(40.078 + C + 3*O)/CO2)
print("soda from CO2", 1e6*other/T[1]*soda/CO2, "soda, caustic for sulfate", so4*soda/SO4, so4*2*(Na + O + H)/SO4)
for h in (8000, 8760): print(h, 95013/h, 533066/h, 95013e3/20.6/h)
print("2023, g/t", [1e6*x/95013 for x in (15440, 6.0, 0.49, 0.417, 0.702, 0.80)], 95013/115000)
```

</details>

## Source register

Read on 2026-12-30. Facts are restated in our own words; no table, figure or text is copied.

| No. | Source | Used | Reuse |
| --- | --- | --- | --- |
| 1a | Norwegian Environment Agency, [Norske utslipp: Glencore Nikkelverk](https://www.norskeutslipp.no/no/Diverse/Virksomhet/?CompanyID=5652), in Norwegian | Tabs for energy (electric power, light fuel oil, propane, diesel, petroleum coke), production, waste (hazardous) and emissions; 2016–2023. This page reports nothing for 2024 and 2025, which the agency publishes elsewhere | The agency's [record for industrial emissions](https://geonorge.no/geonetworktest/srv/api/records/8f42b9c5-eaf2-4e6d-997f-5558cc4a5632) names the open [NLOD licence](https://data.norge.no/nlod/en/1.0). We found no separate terms for the energy and production tabs. Contains data under NLOD distributed by the Norwegian Environment Agency |
| 1b | Same agency, [Permit 2003.0271.T](https://www.norskeutslipp.no/WebHandlers/PDFDocumentHandler.ashx?documentID=957243&documentType=T&companyID=5652&aar=0&epslanguage=no), as amended 3 November 2026 | Section 1 (p. 5), Table 1 (p. 7), Table 5 (pp. 9–11) | Official decision; facts only |
| 2 | Thomassen, Kostol and Zachariansen, Falconbridge, [US 4,828,809](https://patents.google.com/patent/US4828809A/en) (1989) | Examples 3 and 4, Tables 3 and 4 | US patent text, typically not under copyright |
| 3 | Grontoft, Falconbridge, [US 4,155,821](https://patents.google.com/patent/US4155821A/en) (1979) | Examples 1, 2 and 4, Table 1; column 10 for reuse of chlorine from the anolyte | As [2] |
| 4 | USGS, [Mineral Commodity Summaries 2026, Nickel](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-nickel.pdf) | Estimated 2025 price | US public domain |
| 5 | USGS, [2021 Minerals Yearbook, Nickel](https://pubs.usgs.gov/myb/vol1/2021/myb1-2021-nickel.pdf) | PDF page 3: metal forms and exchange purity | US public domain |
| 6 | Warner et al. (2007), [JOM World Nonferrous Smelter Survey, Part IV: Nickel: Sulfide](https://www.pyrometallurgy.co.za/Mintek/Files/2007NickelSurvey.pdf), *JOM* 59(4), 58–72 | Table IV: Sudbury matte assay; Thompson matte route | No open licence found; facts only. Used for the 2.25% Fe, the assay check and one route row |
| 7 | Norwegian Geotechnical Institute for Glencore Nikkelverk, [Note 20230631-03-TN](https://hoering.miljodirektoratet.no/Hoering/LastNedVedlegg/36555) (28 October 2024), in Norwegian; attached to the consultation in [8] | Pages 3–5: origin and shares of the sludges, solution strength | No open licence found; facts only. No balance value depends on it |
| 8 | Norwegian Environment Agency, [consultation on the Duekniben cavern landfill](https://www.miljodirektoratet.no/hoeringer/2025/september-2025/soknad-om-endring-i-tillatelse-for-glencore-nikkelverk-as-duekniben/) (2025) | Sludge disposal | Official text; facts only |
| 9 | Glencore Nikkelverk, [Study of measures for nickel to air](https://www.miljodirektoratet.no/sharepoint/downloaditem?id=01FM3LD2X4PYSURY6F7RD3DGBRREX4ZBDB) (24 February 2017), in Norwegian | Page 1, health history; qualitative only | No open licence found; no numbers used |
| 10 | C. Bell and contributors, [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), `elements.periodic_table` | Atomic masses | MIT |

**Set aside.** A 2026 life cycle study ([doi:10.3390/su181910053](https://doi.org/10.3390/su181910053), CC BY) prints a refinery inventory in its Figure 2, with natural gas, coal and reagents. No value is used. The study mixes site data with a licensed background database, and the figure does not say which numbers come from where. The register reports no gas use at this plant in 2016–2023.

**Classification pointers only.** Ullmann, [Nickel](https://doi.org/10.1002/14356007.a17_157) and [Nickel Alloys](https://doi.org/10.1002/14356007.a17_221.pub2), and the Kirk-Othmer chapter "Nickel and Nickel Alloys", are licensed. They were not read here, and no value comes from them.
