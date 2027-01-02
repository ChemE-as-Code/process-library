---
stage: design-brief/v1
issue: 1062
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
acceptance:
  brief:
    document: 1062-laundry-detergent.md
    issue: 1062
    author: claude
  sha256: e73db427dbebee18a5bb013fdb5c0b9e849537b96140530d0e43534f673c14ec
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Functional unit is 1,000 kg of net powder packed in cartons at the factory gate, equal
          to 11,765 washes at 85 g; plant capacity and site are explicitly OPEN, and the named site's
          500,000 t/a covers all its products.
      feeds:
        state: present
        evidence: 'Balance per tonne lists every feed: 741.7 kg of slurry (silicate 63.0, copolymer 23.7,
          phosphonate 4.5, carbonate 65.3, sulfate 318.2, magnesium sulfate 12.6, water 146.1, HLAS 84.6,
          50 % caustic 23.7) and 406.2 kg of dry-added ingredients, plus 58.8 kg of cardboard.'
      product_grade_state:
        state: present
        evidence: Heavy-duty laundry powder with percarbonate bleach, TAED activator and enzyme granules,
          no phosphate builder and no zeolite, 2.5 % moisture at 510 g/l out of the tower, packed in cartons;
          the finished recipe sums to 100.00 %.
      route:
        state: present
        evidence: Four forms are screened (spray-dried powder, liquid, agglomerated compact powder, tablet)
          and spray drying with in-line neutralisation and dry addition is selected as the only route
          with a named plant, a closed recipe and measured tower data together; the counter-argument (agglomeration
          needs less water, US towers halved) is stated.
      boundary:
        state: present
        evidence: 'Boundary table and step list: in-line neutralisation, slurry making, spray drying,
          cyclones, cooling, sieving, dry addition and packing inside, with the hot-air burner and slurry
          steam inside as fuel and steam demand; sulfonation, ingredient and carton manufacture, distribution,
          washing and wastewater treatment outside.'
      assumptions:
        state: present
        evidence: 'ASSUMED: HLAS as pure dodecylbenzenesulfonic acid, fines and oversize returning unwetted,
          net dust loss at the permit limit of 50 mg/m3, zero packing, reject and cleaning losses, a lossless
          burner, 1,500 kg/m3 slurry and 1.05 kJ/(kg K) air.'
      comparison:
        state: present
        evidence: An audited US plant is compared at 27 kWh and 0.56 GJ per tonne (recomputed from 292,327,620
          lb, 3,612,777 kWh and 70,154 MMBtu) with an explicit statement that it cannot fill the electricity
          gap; tower air temperature is set against the EPA's 315-400 C and the test tower's 270 C, and
          dust against the EPA factors of 7 and 0.54 kg/t.
      target:
        state: present
        evidence: 'Next deliverable is named: the annual energy and water reports the West Thurrock permit
          requires, or a similar plant record with powder tonnage, after which a process entry with slurry
          mixer, tower, cyclones and dry mixer is justified; sulfonation is to be its own entry.'
    consistency:
      confirmed: true
      evidence: 'Recomputed: 11.4 parts HLAS at 326.49 g/mol = 0.03492 mol against 1.6 parts NaOH = 0.0400
        mol, a 15 % excess giving 12.17 parts of sodium salt and 0.63 parts of water; total water 19.7+1.6+0.63
        = 21.93 parts leaves 78.07 parts of solids, i.e. 80.07 parts of 2.5 % powder, exactly as stated.
        Scaling: slurry 741.7 kg gives 593.9 kg of tower powder, +406.2 kg dry = 1,000.1 kg, evaporation
        147.8 kg, and both halves of the balance total 1,147.9 kg; the water sub-balance closes at 162.7/162.6
        kg. Energy: 147.8x2.282 = 337 MJ, /0.50 = 675 MJ (187 kWh), /0.51 and /0.43 = 661-784 MJ, 0.675x56.1
        = 38 kg CO2, slurry steam 22 MJ on 146.1 kg water plus 487.3 kg of pre-neutralisation solids,
        pump 4 MJ, air 2,600 kg and about 2,200 m3 carrying 0.11 kg of dust. Recycle case 147.8/0.875
        = 168.9 kg; EPA dust 4.2 and 0.3 kg/t on 593.8 kg of tower powder; 1,640 kg/h slurry gives 1.3
        t/h tower and 2.2 t/h finished powder; cardboard 58.8 kg/t; 11,765 washes; phosphorus 0.114 g
        per wash at 30.1 % P in HEDP, leaving less than 1.53 g of tripolyphosphate (1.8 % of the dose);
        protease 240 g/t; 84.6 kg HLAS needs 63.9 kg alkylbenzene. The eight items agree, and the independent
        composition check against the patent''s reported tower powder (silicate 10.6 against 10.0, carbonate
        11.0 against 11.9) is disclosed rather than hidden.'
    sources:
      confirmed: false
      evidence: 'Confirmed by reading: 1 (spray tower route, about 500,000 t/a, emission limits, yearly
        energy reports), 2 (slurry, tower powder and finished recipes, every quoted condition), 3 (efficiencies
        0.50, 0.51 and 0.43, 30–60% solids, 87.5% usable), 6 (2,800 kg/h, 750 g/l, 22.8% minors), 7 (air
        temperature, 7 and 0.54 kg dust factors, half the towers closed), 8 (bleach kept out of the tower),
        11 (output, electricity and gas), 12 (subtilisin limit), 13 (encapsulated enzymes, not powders),
        15 in the Spanish journal (0.5 g phosphorus) and 17 (nearly 45,000 t/a). Unreachable: 4, 5, 10
        and 14 (robots rules). Source 9 has no link, so the latent heat is unchecked.'
    open:
    - 'Sources not reached: 5 (JRC household goods report, robots rule; carries the 85 g dose, the packaging
      weight, the market split and the liquid recipes), 10 (EU 2018/2066, robots rule; carries 56.1 t
      CO2/TJ), 14 (EU 259/2012, robots rule; carries the phosphorus limit now in force) and 4 (Amiens
      presentation, robots rule; carries the liquid plant). Needed: read 5 first, because the number of
      washes and the cardboard demand rest on it. The mass balance does not depend on these sources.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Plant electricity per tonne, tower efficiency at 78 % solids and the preheat of the liquid feeds
      are the main inventory gaps and belong to a later phase.
    - Rejects, packing loss and cleaning water, and the delivered strengths of the silicate, polymer and
      phosphonate solutions, are later measurement work.
    - Dust explosion, self-heating in the tower, percarbonate decomposition and enzyme-dust containment
      are explicitly not assessed and belong to a later safety review.
---
# Laundry detergent: spray-dried heavy-duty powder

**Unreviewed discovery brief for [#1062](https://github.com/ChemE-as-Code/process-library/issues/1062) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

## Answer

- **Product:** a heavy-duty laundry powder with bleach and enzymes, sold in cartons. It has no phosphate builder and no zeolite.
- **Reference route:** mix a slurry, neutralise the surfactant acid in the slurry line, spray-dry, then add the heat-sensitive ingredients dry and pack.
- **Main result:** 1 t of powder needs **741.7 kg of slurry and 406.2 kg of dry-added ingredients**, and evaporates **147.8 kg of water** (*calculated*).
- **Dryer heat:** about **0.67 GJ/t** in the hot air (*calculated* from a tower efficiency measured on another recipe). Plant electricity is **OPEN**.
- **Deployment:** Procter & Gamble (P&G) runs this route at West Thurrock, United Kingdom, according to its 2020 permit. The site makes about 500,000 t/a of all its products (1, p. 2–3). The powder share is **OPEN**.
- **Recommendation:** keep **P3**. The mass balance is good enough to start a small process entry. A plant energy figure is still missing.

## Which laundry detergent

| Form | Open evidence found | Decision |
| --- | --- | --- |
| **Spray-dried powder** | Named plant (1), full recipe from slurry to finished powder (2), measured full-scale tower (3) | **Selected** |
| Liquid | Named plant (4). Two model recipes that do not state a sum: 70.22% and 61.69% water (5, table 52) | Second choice. It is blending and filling, with no dryer. Its burden sits in the surfactants |
| Compact powder by agglomeration | Patent example at 2,800 kg/h of feed (6). No named plant found | Variant. The finished recipe has 22.8% unspecified minor ingredients |
| Tablet | Named plant with a capacity for laundry and dishwasher tablets together (17), also in the [tablet brief](924-cleansing-agents.md). No laundry tablet recipe was looked for | Not selected. Pressing is covered there |

**Powder is the smaller market in the EU.** Apparent consumption in 2010 was 3.10 kg of laundry powder and 10.03 kg of laundry liquid per person (5, table 1). We chose powder because it has a real unit operation to model and the best open data, not because it leads the market.

## Boundary

| Decision | Reference case |
| --- | --- |
| Functional unit | **1,000 kg of net powder, packed in cartons, at the factory gate.** This is 11,765 washes at 85 g (*calculated*; dose from 5, table 7) |
| Feeds | Alkylbenzene sulfonic acid (HLAS), 50% caustic soda, builders, sodium sulfate, polymer, bleach, enzymes, water |
| Out | Packed powder, moist exhaust air with some dust, rejects, cleaning water |
| Capacity and site | **OPEN** |

| Step | Place |
| --- | --- |
| Sulfonation of alkylbenzene to HLAS | **Outside.** West Thurrock does it on site (1, p. 2), so it is an option for an integrated case |
| Neutralisation of HLAS with caustic soda | **Inside**, in the slurry line |
| Slurry making, pumping, spray drying, cyclones, cooling, sieving | **Inside** |
| Dry addition, nonionic surfactant spray-on, packing | **Inside** |
| Hot-air burner and steam for the slurry | **Inside** as fuel and steam demand |
| Making the ingredients, enzyme granules and cartons | Outside |
| Distribution, washing, wastewater treatment | Outside |

```text
 silicate, soda ash, sulfate,       HLAS, 50% caustic
 polymer, phosphonate, water               |
        |                                  v
        v                            [in-line neutralisation]
   [slurry mixer] ---> low-pressure line --+---> [high-pressure pump]
        ^                                               |
      steam                                             v
                    exhaust air <--- [cyclones] <--- [spray tower] <--- hot air
                                         |              |          (gas burner)
                                       fines            v
                                         |      [cooling and sieving] ---> oversize
                                         v              |
                               returned to process      v
  bleach, activator, enzymes, citric acid, -------> [dry mixer] ---> [packing]
  sulfate, perfume, nonionic surfactant                                  |
                                                                         v
                                                                 LAUNDRY POWDER
```

## Routes and demonstrated scale

| Route | Plant or test | Scale shown | Status |
| --- | --- | --- | --- |
| **Spray drying and dry addition** | P&G London Plant, West Thurrock (1, p. 2–3) | About 500,000 t/a, including dishwashing liquid and exported surfactant paste | Permitted operation, December 2020. Current output **OPEN** |
| Same | P&G full-scale tower used for tests (3, section 2.1) | Diameter and rate not published. The authors scaled them out | Published 2016 |
| Same | Patent example (2, col. 8 l. 56) | 1,640 kg/h slurry, so 1.3 t/h tower powder and 2.2 t/h finished powder (*calculated*) | Test. Site not named |
| **Liquid blending and filling** | P&G Amiens, France (4, slides 9–10) | Tonnage **OPEN** | Reported 2013. The site was moving its powders elsewhere and planned to take down part of the old tower |
| **Agglomeration in a mixer, then fluidised bed** | Patent example (6, col. 10 l. 58–67, col. 11 l. 1–17) | 2,800 kg/h fed to one commercial mixer. Agglomerates of 750 g/l | Test. Industrial use **OPEN** |
| **Tablet pressing** | Dalli-De Klok, Heerde, the Netherlands (17) | Nearly 45,000 t/a, **laundry and dishwasher tablets combined** | Nameplate capacity, on the company page archived 14 August 2024. The live page of 29 December 2026 still names tablets for dishwashers and washing machines, but gives no tonnage. Actual output and the laundry share are **OPEN** |

**Why spray drying:** it is the only route here with a named plant, a closed recipe and measured dryer data together. **Against it:** agglomeration needs less water, and the US lost half of its detergent towers between 1970 and about 1993 (7, section 6.8.1.2).

The full-scale test tower and the patent are both from P&G. No independent producer confirms the numbers. The Heerde plant shows that tablets are made at industrial scale. It does not show how much of that is laundry detergent: the page describes only dishwasher tablets and anti-lime tablets for washing machines in detail.

## Reported operation

From (2), Example 1, unless noted:

| Step | Reported value | Place |
| --- | --- | --- |
| Slurry before surfactant | 23.1% moisture, liquids preheated to 70 °C | col. 8 l. 43–46 |
| Heating | Steam at 6.0 × 10⁵ Pa injected, to 90 °C | col. 8 l. 46–48 |
| Neutralisation | 11.4 parts HLAS and 3.2 parts of 50% caustic soda, in the low-pressure line | col. 8 l. 49–52 |
| Spraying | 8.0 × 10⁶ Pa, 90 °C | col. 8 l. 55–57 |
| Drying air | Counter-current, 300 °C at the inlet | col. 8 l. 58–59 |
| Sieving | Above 1.8 mm removed. Below 0.15 mm leaves with the air and is collected | col. 8 l. 61–65 |
| Tower powder | 2.5% moisture, 510 g/l | col. 8 l. 65–66 |
| Finishing | Dry mixing in a batch mixer, liquid nonionic surfactant sprayed on | col. 9 l. 46–52 |

- **Other towers agree on the air temperature.** The US EPA gives 315–400 °C (7, section 6.8.2.2). The full-scale test tower ran at about 270 °C in and 82–90 °C out (3, table 2).
- **Bleach stays out of the tower.** A related patent adds percarbonate dry to keep it from the heat (8, col. 6 l. 17–23).

## Recipe

The patent's finished recipe sums to **100.00%** (2, col. 9 l. 22–43), so no correction is needed.

**The tower powder also checks out.** The slurry and in-line feeds add up to 100.0 parts. Neutralising them by stoichiometry and drying to 2.5% water gives 80.07 parts of powder. Compared with the composition the patent reports:

| Tower powder, % | Calculated from the feeds | Reported (2, col. 9 l. 7–18) |
| --- | ---: | ---: |
| Sodium silicate | 10.6 | 10.0 |
| Alkylbenzene sulfonate, sodium salt | 15.2 | 15.1 |
| Acrylate/maleate copolymer | 4.0 | 4.0 |
| Phosphonate | 0.7 | 0.7 |
| Sodium carbonate | 11.0 | 11.9 |
| Sodium sulfate | 53.6 | 53.7 |
| Magnesium sulfate, stabilisers | 2.1 | 2.1 |
| Caustic soda left over | 0.3 | not listed |
| Water | 2.5 | 2.5 |
| **Total** | **100.0** | **100.0** |

Silicate is 0.6 points higher than reported and carbonate 0.9 points lower. The patent does not explain this. We use the feed amounts.

**Neutralisation arithmetic.** HLAS is **ASSUMED** to be pure dodecylbenzenesulfonic acid (C₁₈H₃₀O₃S, 326.49 g/mol), as in the library's open estimate for this surfactant. Then 11.4 parts are 0.03492 mol and the 1.6 parts of NaOH are 0.04000 mol, an excess of 15%. The reaction gives 12.17 parts of sodium salt and 0.63 parts of water.

## Balance per tonne of net powder

**ASSUMED:**

- Water in the slurry line includes the injected steam and the water that comes with silicate, polymer and phosphonate solutions.
- Fines and oversize return without being wetted again.
- Net dust loss equals the permit limit of 50 mg/m³ for the West Thurrock tower (1, table S3.1), at the air flow calculated below.
- Packing loss, rejects and cleaning losses are zero. Their real value is **OPEN**.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Sodium silicate | 63.0 | Net powder | 1,000.0 |
| Acrylate/maleate copolymer | 23.7 | Water in exhaust air | 147.8 |
| Phosphonate (HEDP) | 4.5 | Dust to air | 0.1 |
| Sodium carbonate | 65.3 | | |
| Sodium sulfate | 318.2 | | |
| Magnesium sulfate, stabilisers | 12.6 | | |
| Water | 146.1 | | |
| HLAS | 84.6 | | |
| Caustic soda, 50% | 23.7 | | |
| *Slurry to the tower* | *741.7* | | |
| Sodium percarbonate | 147.0 | | |
| Sodium sulfate | 95.9 | | |
| Citric acid | 50.0 | | |
| TAED granules, 92% active | 43.5 | | |
| Nonionic surfactant (AE7) | 30.0 | | |
| Enzyme granules: lipase 7.0, protease 4.3, amylase 3.3 | 14.6 | | |
| Suds suppressor granules, 11.5% active | 8.7 | | |
| Perfume particles | 6.3 | | |
| Coloured carbonate speckles | 5.0 | | |
| Copolymer particles, 95.7% active | 2.9 | | |
| Alkylbenzene sulfonate flakes, 91.6% active | 2.2 | | |
| Photobleach particles | 0.1 | | |
| *Added after drying* | *406.2* | | |
| **Total** | **1,147.9** | **Total** | **1,147.9** |

All flows are *calculated* from (2). TAED is tetraacetylethylenediamine, a bleach activator. HEDP is a hydroxyethane phosphonic acid.

**Closure residual: 0.0 kg**, by construction, because evaporation is the difference between slurry and tower powder. The independent check is the composition table above.

| Water | kg | How |
| --- | ---: | --- |
| In the slurry line | 146.1 | 19.7 of 100 parts |
| With the caustic soda | 11.9 | half of 23.7 |
| Formed by neutralisation | 4.7 | 0.63 of 100 parts |
| **In** | **162.7** | |
| Evaporated | 147.8 | 741.7 − 593.9 |
| Left in the powder | 14.8 | 2.5% of 593.9 |
| **Out** | **162.6** | The 0.1 difference is rounding |

**Sodium sulfate is the largest ingredient:** 414.1 kg/t in total. It is a filler, so a recipe with less of it would change every number here.

### What could change the balance

| Case | Water evaporated, kg/t | Hot-air heat, MJ/t | Dust to air, kg/t |
| --- | ---: | ---: | ---: |
| Reference | 147.8 | 675 | 0.1 |
| Fines and oversize go back through the slurry, with fresh water | 168.9 | 771 | 0.1 |
| Dust by US EPA factor, cyclones only | 148.8 | 679 | 4.2 |
| Dust by US EPA factor, fabric filter | 147.9 | 675 | 0.3 |

- **Recycle case:** 4.0% of the tower output was fines and 8.5% oversize in one test, leaving 87.5% usable (3, table 2, S1). So 147.8 / 0.875 = 168.9 kg. The other two nozzle positions left 92.0% and 71.0%.
- **EPA factors:** 7 and 0.54 kg per tonne of product (7, table 6.8-1), applied to 593.8 kg of tower powder. EPA rates them E, its lowest grade. They are far above the UK permit limit.

### Packaging

A carton and its share of the outer case weigh 5 g per 85 g wash (5, table 7). That is **58.8 kg/t** of cardboard (*calculated*).

## Energy per tonne

| Item | Value | Status |
| --- | ---: | --- |
| Heat to evaporate 147.8 kg water at 90 °C | 337 MJ | *Calculated*: 147.8 × 2.282 MJ/kg (9) |
| **Hot air to the tower** | **675 MJ (187 kWh)** | *Calculated*: 337 / 0.50 |
| Range for the tower efficiencies measured, 0.51 to 0.43 | 661–784 MJ | *Calculated* |
| CO₂, if natural gas supplies this heat | 38 kg | *Calculated*: 0.675 GJ × 56.1 kg/GJ (10) |
| Steam to heat the slurry from 70 to 90 °C | 22 MJ | *Calculated*: 146.1 kg water × 4.19 + 487.3 kg solids × 1.0 kJ/(kg·K), both **ASSUMED** |
| High-pressure slurry pump, ideal | 4 MJ (1 kWh) | *Calculated*: 0.49 m³ × 8.0 MPa, density **ASSUMED** 1,500 kg/m³ |
| Fans, slurry mixer, conveying, dust collection, packing | **OPEN** | No source |
| Preheating liquids to 70 °C | **OPEN** | Delivery temperatures unknown |

- **Where 0.50 comes from.** It is the share of the inlet air's heat that reached the product in a full-scale tower: 0.50, 0.51 and 0.43 at three nozzle positions (3, table 3). Of the heat the air gave up, 31–41% was lost to the surroundings.
- **Main weakness.** That test used a slurry with 30–60% solids (3, section 2.1). Ours has 78%. The efficiency for our slurry is **OPEN**.
- **Powder heating is ignored.** In the test, powder left within 5 °C of the slurry temperature (3, table 2).
- **Fuel equals hot-air heat here.** The burner is **ASSUMED** to lose nothing, on a lower-heating-value basis. West Thurrock uses gas-fired hot air (1, p. 3).
- **Air flow:** 675 MJ over 247 K gives about 2,600 kg/t, or 2,200 m³/t at 0 °C with the water vapour. Inlet is 272 °C (3, table 2). Ambient 25 °C and 1.05 kJ/(kg·K) are **ASSUMED**. At 50 mg/m³ this carries 0.11 kg of dust.

**Comparison only.** One audited US plant lists laundry detergent among five product types (11, record WV0690). It used 27 kWh of electricity and 0.56 GJ of gas per tonne:

| Step | *Calculated* |
| --- | --- |
| Output | 292,327,620 lb × 0.45359237 kg/lb = 132,598 t |
| Electricity | 3,612,777 kWh / 132,598 t = 27 kWh/t |
| Gas | 70,154 MMBtu × 1.05506 GJ/MMBtu / 132,598 t = 0.56 GJ/t |

The record does not say whether the plant makes powder or liquid, so it does not fill the electricity gap, and no other number here uses it.

## Library overlap

Checked against `docs/discovery/`, `processes/`, `coverage.yaml`, `chemicals/chemicals.yaml` and `lci/` on 29 December 2026. No entry covers a laundry detergent.

| Ingredient | Library item | Gap |
| --- | --- | --- |
| Alkylbenzene for HLAS | [`linear-alkylbenzene-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/linear-alkylbenzene-1/DESIGN.md) | Sulfonation is missing as a process. `lci/open` has a rough estimate for the sodium salt. 84.6 kg of HLAS needs 63.9 kg of alkylbenzene (*calculated*, no losses) |
| Caustic soda | [`chlor-alkali-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/chlor-alkali-1/DESIGN.md) | None: it makes 50% solution |
| Soda ash | [`soda-ash-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/soda-ash-1/DESIGN.md) | None found |
| Percarbonate | [`sodium-percarbonate-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/sodium-percarbonate-1/DESIGN.md) | Design brief only |
| Nonionic surfactant | [`fatty-alcohol-ethoxylates-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/fatty-alcohol-ethoxylates-1/DESIGN.md) | Design brief only |
| Copolymer | [`polyacrylic-acid-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polyacrylic-acid-1/DESIGN.md) | Makes a homopolymer, not the acrylate/maleate copolymer |
| Sodium sulfate, sodium silicate, enzymes | Open estimates in `lci/` | No library process |
| Citric acid | [Brief #923](923-citric-acid.md) and an open estimate | No process |
| Phosphonate | [Brief #1657](1657-phosphonate-scale-inhibitors.md) | No process |
| TAED, suds suppressor, perfume, photobleach | None | Supply gap |
| Phosphate builder | [`sodium-tripolyphosphate-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/sodium-tripolyphosphate-1/DESIGN.md) | **Not in this recipe.** The EU limit on total phosphorus leaves room for a small amount only, see below |

**Scope against neighbouring briefs**

| Brief | It covers | This brief covers |
| --- | --- | --- |
| [#924 cleansing agents](924-cleansing-agents.md) | Pressed dishwasher tablets | Loose laundry powder. Laundry tablets belong to neither yet |
| [#759 synthetic zeolites](759-synthetic-zeolites.md) | Making zeolite A builder | A zeolite-free recipe. The agglomerated variant would buy zeolite |
| [#1688 soap](1688-soap.md) | Soap noodles from fats | No soap in the recipe |
| [#969 enzyme production](969-enzyme-production.md) | Liquid cellulase for biomass | Buys granulated detergent enzymes. Granulation is outside both |

## Safety and regulation

- **Enzyme dust can cause allergy of the airways.** The UK limit for subtilisins, a group of detergent proteases, is **0.00004 mg/m³** over 8 hours, and they are marked as sensitisers (12, table 1). The recipe brings in about 240 g of active protease per tonne (*calculated*: 4.3 kg × 56 mg/g). Industry guidance is to use coated enzyme granules, not powders, in dry products (13). Dosing and packing need enclosure and extraction. No design was made here.
- **Phosphorus limit.** EU law requires less than **0.5 g of total phosphorus per wash**, at the recommended dose, in consumer laundry detergents, since 30 June 2013 (14). Regulation (EU) 2026/405 keeps this limit and replaces the older law from 23 September 2029 (15, Annex III). The limit counts phosphorus from **all** ingredients. It does not ban tripolyphosphate or any other single ingredient.
- **This recipe is below the limit.** The phosphonate supplies **0.114 g of phosphorus per wash**: 4.45 kg/t × 85 g = 0.378 g of HEDP, at 30.1% phosphorus (*calculated*, taking HEDP as C₂H₈O₇P₂). The other ingredients are **ASSUMED** to hold no phosphorus.
- **Tripolyphosphate could be added only in a small amount.** The HEDP leaves 0.5 − 0.114 = 0.386 g of phosphorus. At 25.3% phosphorus (Na₅P₃O₁₀), that is less than **1.53 g of tripolyphosphate per wash, or 1.8% of the 85 g dose** (*calculated*). Without any HEDP it would be less than 1.98 g, or 2.3%. Whether so little helps as a builder was not assessed. US state rules were not checked.
- **Exhaust air.** The West Thurrock tower has limits of 50 mg/m³ for dust, 250 for volatile organics, 200 for nitrogen oxides and 50 for sulfur oxides (1, table S3.1).
- **Not assessed:** dust explosion, self-heating of powder deposits in the tower, percarbonate decomposition, HLAS and caustic burns. The whole West Thurrock site falls under major-accident rules (1, p. 3). The permit does not link this to the powder line.

## Open points

- **OPEN:** electricity per tonne of a powder plant. This is the largest gap.
- **OPEN:** tower efficiency for a slurry with 78% solids.
- **OPEN:** powder output of West Thurrock and any change since 2020.
- **OPEN:** rejects, packing loss and cleaning water.
- **OPEN:** strength of the silicate, polymer and phosphonate solutions as delivered. This sets how much fresh water is needed.
- **OPEN:** tonnage of any named liquid detergent or agglomeration plant.
- **OPEN:** actual output of the Heerde tablet plant and its share of laundry tablets.
- **OPEN:** operating hours, capacity and washing performance.

**Next deliverable:** the annual energy and water reports that the West Thurrock permit requires (1, table S4.3), or a similar plant record with powder tonnage. With one of these, a process entry with slurry mixer, tower, cyclones and dry mixer is justified. Sulfonation should be its own entry, because liquids and other cleaners need it too (#1252).

**Priority:** keep **P3**. No library process uses laundry detergent as a feed, and powder is the smaller part of the EU market.

## Source register

Facts are restated in our own words. Patents show what was described, not freedom to operate. Sources marked "context" supply no input to the balance.

1. Environment Agency, [permit EPR/BT8864IT/V005](https://assets.publishing.service.gov.uk/media/5ffc43308fa8f56400841f90/Variation_Notice_BT8864IT-V005.pdf), Procter & Gamble Product Supply (U.K.) Limited, London Plant, 24 December 2020. Introductory note (p. 2–3) and tables S3.1 and S4.3. **Open Government Licence v3.0**, as stated on its [GOV.UK page](https://www.gov.uk/government/publications/rm20-4al-procter-gamble-product-supply-uk-limited-environmental-permit-issued-eprbt8864itv005).
2. Tantawy et al., [US 7,842,657 B2, Spray-drying process](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7842657), Procter & Gamble, 30 November 2010. Example 1, columns 8–9, read from the page images. US patent text is typically free of copyright. No copyright notice was seen on the pages read. Basis of the balance.
3. Francia, Martín, Bayly and Simmons, [Agglomeration in counter-current spray drying towers. Part A](https://doi.org/10.1016/j.powtec.2016.05.011), *Powder Technology* 301 (2016) 1330–1343. **CC BY 4.0.** Section 2.1, tables 2 and 3. Read from the [White Rose copy](https://eprints.whiterose.ac.uk/102157/7/Agglomeration%20in%20counter-current%20spray%20drying%20towers.pdf).
4. Procter & Gamble Amiens, [review for the local information committee, 2011/2012](https://www.hauts-de-france.developpement-durable.gouv.fr/IMG/pdf/picardie_presentation_PROCTER.pdf), September 2013, in French. Slides 9–10. No open licence established. Context.
5. Castellani et al., [Consumer Footprint: Basket of Products indicator on Household goods](https://eplca.jrc.ec.europa.eu/uploads/Consumer_BoP_householdgoods.pdf), EUR 29710 EN, European Union, 2019. **CC BY 4.0.** Table 1 (p. 11), table 7 (p. 19), table 52 (p. 106). Its background dataset names and results were not used.
6. Capeci et al., [US 5,489,392](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5489392), Procter & Gamble, 6 February 1996. Example I, columns 10–12. Same terms as (2). Context.
7. US EPA, [AP-42, section 6.8, Soap and Detergents](https://www.epa.gov/sites/default/files/2020-10/documents/c06s08.pdf), July 1993, reformatted January 1995. Work of the US government, public domain in the US.
8. [US 8,377,862 B2, Spray-drying process](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8377862). Column 6. Same terms as (2). Context.
9. `chemicals` 1.5.2 (MIT), module `iapws`: latent heat of water at 90 °C from the IAPWS-95 saturation functions by the Clapeyron equation, 2.282 MJ/kg. Atomic masses from `elements.periodic_table`. The underlying work, Wagner and Pruß 2002, was not read.
10. [Implementing Regulation (EU) 2018/2066, Annex VI](https://www.legislation.gov.uk/eur/2018/2066/annex/VI), natural gas, 56.1 t CO₂/TJ. EU law, reusable under Decision 2011/833/EU.
11. US Department of Energy, Office of Energy Efficiency and Renewable Energy, *Industrial Assessment Centers Database* (creators J. Smegal and M. Muller), [record WV0690](https://itac.university/assessment/WV0690), fiscal year 2025, read in the [full download](https://itac.university/download) of 29 December 2026, sheet ASSESS. **CC BY 4.0**, as stated in the dataset's [OpenEI record](https://data.openei.org/submissions/281) and its [data.gov metadata](https://catalog.data.gov/harvest_record/79016560-87ea-48ca-8812-864ab8d62b3a/raw), both read 29 December 2026. That metadata names the live database download as part of the licensed dataset. The download page itself states no licence. Changes made: units converted and divided by output. Used for the comparison only.
12. Health and Safety Executive, [EH40/2005 Workplace exposure limits](https://www.hse.gov.uk/pubns/priced/eh40.pdf), 2020. Table 1 (p. 19). **Open Government Licence v3.0.**
13. [Managing the Risk of Occupational Allergy in the Enzyme Detergent Industry](https://pmc.ncbi.nlm.nih.gov/articles/PMC4806342/), 2015. Non-commercial licence, so no number is taken from it. Context.
14. [Regulation (EU) No 259/2012, annex](https://www.legislation.gov.uk/eur/2012/259/annex), entry 1. EU law, terms as (10).
15. [Regulation (EU) 2026/405](https://eur-lex.europa.eu/eli/reg/2026/405/oj/eng) of 11 February 2026. Read in the [Spanish Official Journal text](https://www.boe.es/doue/2026/405/L00001-00059.pdf), Annex III and the final provisions. EU law, terms as (10).
16. [Ullmann's Encyclopedia](https://doi.org/10.1002/14356007), Laundry Detergents, licensed discovery pointer only. Not read, and nothing taken from it.
17. Dalli Group, [Heerde site page](https://web.archive.org/web/20240814015302/https://www.dalli-group.com/en/locations/dalli-de-klok-b.v.-heerde-niederlande.html), archived 14 August 2024, and the [live page](https://www.dalli-group.com/en/locations/dalli-de-klok-b.v.-heerde-niederlande.html), in German. Both read 29 December 2026. The company's own statement. No open licence established. Context: the capacity enters no calculation.
