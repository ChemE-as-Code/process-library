---
stage: design-brief/v1
issue: 1089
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
    document: 1089-metal-surface-finishing.md
    issue: 1089
    author: claude
  sha256: 6cb2a81809e47f38f8440b69849bcdbcf645853a1192110464556cfdf67834ba
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Summary sets 1 m² of finished surface at 20 µm as the functional unit, with balances
          per 1,000 m². No annual area is proposed because plant area is open.
      feeds:
        state: present
        evidence: Boundary treats the extruded profile as a pass-through carrier. Balance gives 172 kg
          H₂SO₄, 25 kg HNO₃, 12 kg NaOH and 40 m³ of rinse water per 1,000 m². The alloy is not fixed.
      product_grade_state:
        state: present
        evidence: Selection and Specification define matt-etched extrusions with a clear 20 µm oxide film
          sealed in hot water, which meets a cited 17.5 µm architectural class.
      route:
        state: present
        evidence: Selection picks sulfuric acid anodising, with caustic etching, acid retardation and
          etch crystallisation. Neither cited permit shows the etch crystalliser.
      boundary:
        state: present
        evidence: Boundary covers degreasing to sealing, rinses, both recovery units, effluent treatment
          and sludge dewatering. Alloy, extrusion, colouring and packing are outside.
      assumptions:
        state: present
        evidence: 'Labelled: 1.25 A/dm², 90% rectifier efficiency, half the aluminium removed and 10%
          acid lost per retardation pass, and once-through water.'
      comparison:
        state: present
        evidence: Solid and neutralisation tables compare the line with and without etch recovery (21.6
          against 81.6 kg Al to sludge). The reject share of 68% is set against a 35-70% reference range.
      target:
        state: present
        evidence: Priority recommendation names a small open activity per m² that adds to aluminium-extrusion
          as the first output, conditional on energy, film and area data.
    consistency:
      confirmed: true
      evidence: Recomputed film mass (43.1 kg), Faraday oxidation (35.0 kg), the 102 kg aluminium balance,
        sludge, 171.7 kg acid make-up, all four neutralisation cases, sulfate, water residual, hydrogen,
        2.98 kWh/m² and five sensitivity cases. All agree. Treated-water reuse is inside the boundary
        but zero in the reference balance, which the brief states and covers with cases. The library extrusion
        entry does exclude anodising.
    sources:
      confirmed: false
      evidence: 'Confirmed by reading: 4 (Architectural Class I is a film of 17.5 µm or more, advised
        for severe environments). The library extrusion entry does leave anodising out, as the brief says.
        Unreachable: 1 (the site returned a notice of temporary unavailability), 2 and 3 (robots rule),
        5, 6, 8 and 10 (host rate limit), 7, 11, 12 and 13 (robots rules) and 9 (host not reachable).
        The page linked for 14 holds no atomic masses. Bath conditions, etch loss, drag-out, film mass,
        charge, voltage and both permit descriptions therefore remain unverified.'
    open:
    - 'Sources not reached: 1 (BREF, site unavailable; carries bath, etch, rinse, sealing and recovery
      ranges), 2 and 3 (Malvé and Protec permits, robots rule; carry deployment, water reuse and neutralisation),
      5, 6, 8 and 10 (patents, rate limit; carry etch liquor, time, current and voltage, film mass and
      the high-charge case), 9 (host not reachable; carries sulfate in the film), 7 (robots rule; rinse
      analysis) and 11 to 13 (robots rules; US limits and waste rules). Needed: read 1, 5, 6 and 8 first,
      since the balance and the energy figure rest on them.'
    - The brief holds back the open activity until metered energy, film mass on the real alloy and surface
      area per tonne are known (open points 1 to 3). Supply these, or decide to start from the assumed
      reference case.
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Water recovery rate, retardation performance and etch stabiliser effects need plant data for the
      two recovery loops.
    - Hot bath heat loss, nitrogen and sulfate compliance, and ventilation belong to later design.
---
# Metal surface finishing — sulfuric acid anodised aluminium profiles, 20 µm

Discovery brief for [#1089](https://github.com/ChemE-as-Code/process-library/issues/1089), under
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P2.

**Unreviewed.** No process ID is reserved and calculation maturity is not assessed. Numbers in brackets refer to the
source register. *Calculated* means derived here from the cited inputs, **ASSUMED** means our choice without a source,
and **OPEN** means no usable source was found.

## Summary

- **Selection:** aluminium extrusions, etched matt, anodised in sulfuric acid to a clear 20 µm oxide film and sealed in hot water, for windows and façades.
- **Functional unit:** 1 m² of finished surface at 20 µm, which carries about 0.043 kg of film (*calculated*). Tables below use 1,000 m².
- **Deployment:** commercial. Two Belgian permits describe operating lines with acid recovery ([2], [3]).
- **Main finding:** 102 kg of aluminium is dissolved or oxidised per 1,000 m², and only 20 kg stays in the film. The caustic etch, not the anodising, is the largest loss.
  Crystallising the etch aluminium cuts the sludge by about 73 % (*calculated*).
- **The two recovery loops are coupled:** spent etch is alkaline and neutralises spent acid. Recovering the caustic removes that base. Whether the line then needs base depends on charge and acid losses: the
  calculated reference case is acidic, while Malvé's waste appears to be alkaline.
- **Water reuse:** both plants return some treated water to the rinses. Their overall recovery rates are **OPEN**, so the main water balance is once-through.
- **Electricity:** about 3.0 kWh/m² for rectifier and chiller, *calculated* from charge and voltage. It is not metered data.
- **Main gaps:** metered energy, heat for the hot baths, water recovery rate, and film mass on the alloy actually used.

## Selection

| Option | Decision |
| --- | --- |
| Sulfuric acid anodising of aluminium | **Selected.** `aluminium-extrusion` in `lci/open/metals-alloys.yaml` states that anodising is not modelled. The line includes all three topics of the issue |
| Zinc electroplating of steel | Not selected. It has its own issue, [#1335](https://github.com/ChemE-as-Code/process-library/issues/1335) |
| Hot-dip galvanising | Not selected. `steel-galvanised-sheet` in `lci/open/steel-routes.yaml` already gives a screening estimate for strip. Batch galvanising of parts stays uncovered |
| Other coatings | [#1246](https://github.com/ChemE-as-Code/process-library/issues/1246) (steel surfaces), [#1306](https://github.com/ChemE-as-Code/process-library/issues/1306) (powder coating), [#1307](https://github.com/ChemE-as-Code/process-library/issues/1307) (spraying) |

**Specification.** The US guide specification for aluminium windows asks for a clear Architectural Class I film of 17.5 µm or more, for example in severe environments ([4], § 2.2.8.1).
20 µm meets that thickness. The European product standards were not read, so their thickness classes are **OPEN**.

**Scale**

- About 90 % of anodising uses sulfuric acid ([1], p. 62).
- Europe anodised roughly 1 m² of aluminium per person per year when the BREF was written ([1], p. 7).
- Malvé at Meer, Belgium, has 620 m³ of treatment baths without the rinses ([2], pp. 1–2). The permit gives 12,000 t/a of profiles in one place (p. 12) and a capacity of 10,000 t/a in another (p. 5).
- Protec at Overpelt, Belgium, runs an anodising line, G8, with three anodising baths of 21 m³ each ([3], p. 9). A second line, G10, was being built (pp. 9–10).
  The permitted 523 m³ covers all treatment baths of the site (pp. 4 and 7). The site also powder-coats, so this is not its anodising capacity.
- The area anodised per year at either site is **OPEN**.

## Boundary

**Inside:** degreasing, etching, desmutting, anodising, sealing, all rinses, both recovery units, effluent treatment, reuse of treated water and sludge dewatering.

**Outside:** alloy, extrusion, colouring, bright finishing, packing, and outlets for sludge and crystals.

The profile passes through. It is not a consumed feed, except for the metal that is dissolved or turned into film.

```text
profile → degrease → etch → desmut → anodise → seal → anodised profile
             |         |        |         |        |
          (each step is followed by its rinses, which run to effluent treatment)
                       |                  |
                  crystalliser      acid retardation
                   |       |          |         |
             Al(OH)₃   caustic      acid     Al₂(SO₄)₃ + lost acid
             crystals  to etch      to bath   to effluent treatment → sludge + treated water
                                                                    |
                                               part reused in rinses, rest discharged
```

## Pretreatment

| Step | Conditions | Aluminium dissolved | Source |
| --- | --- | --- | --- |
| Clean | 50 °C, 5–10 min | 2 g/m² | [1], Fig. 2.9, p. 63 |
| Caustic etch | 50 °C, 20–25 min | 60–70 g/m² | [1], Fig. 2.9, p. 63 |
| Desmut | Nitric acid, 100–150 g/L | **OPEN**, taken as zero | [1], Fig. 2.9, p. 63 |

- Alkaline etches in general use 4–10 % NaOH at 40–90 °C ([1], p. 76).
- Protec etches at 60 °C and above pH 13, then uses a dilute nitric acid bath ([3], p. 9).
- The etch depth is a product choice. In one patent example for matt extrusions, 16 L/min of etch liquor is regenerated per 100 m²/h, falling from 25 to 15 g/L Al ([5], detailed description).
  That is 16 × 60 × 10 / 100 = 96 g/m² (*calculated*), well above the BREF range.

**Etch recovery.** Seeded crystallisation reverses the etch reaction, as in the Bayer process: NaAlO₂ + 2 H₂O → NaOH + Al(OH)₃.

- The BREF credits it with over 80 % less solid waste and over 70 % lower caustic cost ([1], p. 313).
- It counts as BAT if caustic use is high, no additive blocks precipitation, and the surface meets its specification ([1], p. 415).
- Many etches contain stabilisers that keep aluminium dissolved. These block the crystalliser ([1], p. 313).
- The process is hard to control ([1], p. 313).
- The Malvé permit says its hydroxide sludge cannot be reused inside the plant ([2], pp. 7–8). No etch crystalliser was found in either permit.

## Bath management

| Item | Value | Source |
| --- | --- | --- |
| Acid | 190 ± 40 g/L H₂SO₄ | [1], p. 64 |
| Temperature and voltage | 20 ± 5 °C, 17–22 V | [1], p. 64 |
| Time for 20 µm | 50 min | [6], col. 1, lines 18–20 |
| Current density | At most 1–1.5 A/dm², depending on alloy | [6], col. 1, lines 21–24 |
| Dissolved aluminium | Bath dumped at 15–20 g/L; 5–10 g/L in a bath treated by retardation | [1], pp. 310–311 |
| Hot sealing | Deionised water, at least 95–96 °C, 3 min per µm | [1], p. 68 |

At 3 min per µm, sealing takes 60 min, longer than anodising. Cold sealing saves heat but uses nickel salts ([1], § 2.5.15.2).

**Acid retardation.** A resin holds free acid and lets aluminium sulfate pass; water then releases the acid ([1], pp. 309–311).

- It recovers only free acid. Acid bound to aluminium is lost.
- About 35–70 % of the total acid used still goes to waste, and the unit makes much waste water ([1], pp. 310–311).
- Malvé returns the acid to the bath and sends the aluminium to effluent treatment ([2], p. 9). Protec also purifies and reuses its anodising bath ([3], p. 7).

## Rinsing and wastewater

- **Drag-out:** typically 0.1 L/m² for flat and 0.2 L/m² for contoured parts on racks ([1], p. 232). We use 0.2 L/m².
- **Rinse water:** 3–20 L/m² per rinse stage is the BAT range ([1], § 5.1.5.4, pp. 398–399). Five stages at 8 L/m² give 40 L/m², a French benchmark ([1], p. 149). Malvé reports about 11.8 L/m² per stage ([2], p. 9).
- **Cascades:** at a dilution of 5,000, two stages need 71 L of water per litre of drag-out and three need 17 L ([1], Table 4.7, p. 246). At 0.2 L/m² that is 14.2 or 3.4 L/m² per rinse position (*calculated*).
  This BAT limit has an exception where a reaction must be stopped quickly, including etching and sealing of aluminium ([1], p. 399).
- **Treatment:** Malvé neutralises, flocculates and separates the sludge in a decanter ([2], pp. 6 and 10). Protec sets the rinse water of line G8 to pH 7 by dosing acid or base, then uses polymer, a decanter and a filter press ([3], p. 10).
- **Rinse analysis:** at a Danish anodiser, the anodising rinse held 511 ppm Al and 3,570 ppm sulfate at pH 1.5 ([7], Table 1). The authors found nanofiltration more promising after neutralisation than on the alkaline rinse.
- **Sludge:** aluminium hydroxide sludge from anodising rarely exceeds 25 % solids ([1], p. 143). Malvé dries it with engine heat and sends it to the cement industry ([2], pp. 7–8).

### Wastewater recovery

| Plant | What the permit says | Page |
| --- | --- | --- |
| Malvé | 10 m³/h of treated wastewater is recirculated | [2], p. 10 |
| Malvé | Part of the wastewater is reused after reverse osmosis | [2], pp. 12, 17 and 21 |
| Malvé | Reverse osmosis replaces the demineralisation unit, which saves HCl and NaOH | [2], pp. 9–10 |
| Malvé | Rainwater is used for rinsing: 3 m³/h when available, 4,000 m³/a | [2], p. 4 |
| Protec | Rinse water is recycled by a system with activated carbon and anion and cation exchangers | [3], pp. 1, 2 and 6 |
| Protec | Rinse bath 4 on line G8, after anodising, takes 4 m³/h of recovered effluent and 4 m³/h of mains water | [3], p. 9 |

- **Malvé's reverse osmosis has two descriptions:** wastewater reuse and demineralised water supply. One unit may do both. Its feed, yield and concentrate outlet are **OPEN**, as is whether the 10 m³/h passes through it.
- **Recovery rate: OPEN for both plants.** At Malvé, 10 m³/h compares with a permitted discharge of at most 50 m³/h ([2], p. 10). That would be 10 / 60 = 17 % (*calculated*), but a flow in use and a limit do not form a matched pair.
  At Protec, half the feed of one rinse bath is recovered water. That is not a rate for the plant.
- **Ion exchange and BAT:** the BREF says a closed rinse-water cycle with ion exchange is *not* BAT for anodising, because regeneration needs about as many chemicals as it removes ([1], p. 415).
  Protec still uses ion exchange, but in a partly open loop: the system has its own discharge point, and mains water is added ([3], pp. 1 and 9). So the BREF statement does not rule out partial reuse. The regeneration chemicals at Protec are **OPEN**.
- **Salt limits reuse.** Neutralising and settling remove aluminium but leave most of the sulfate and sodium. The balance below shows the effect.

## Balance for 1,000 m²

### Basis

| Quantity | Calculation | Result |
| --- | --- | ---: |
| Film mass | 600 mg/ft² at 3 µm ([8], background section) = 2.153 g/m² per µm; × 20 µm | 43.1 kg |
| Aluminium in film | 15.5 % of the film as Al₂(SO₄)₃, midpoint of 13–18 % ([9], pp. 438–439); rest Al₂O₃; water ignored. Al fraction 0.4717 | 20.3 kg |
| Charge | 1.25 A/dm² (**ASSUMED**, midpoint of [6]) = 125 A/m²; × 50/60 h | 104.2 Ah/m² |
| Aluminium oxidised | 104.2 × 3,600 / (3 × 96,485) × 26.98 = 34.96 g/m² | 35.0 kg |
| Dissolved into the bath | 34.96 − 20.31 | 14.6 kg |

So 58 % of the oxidised aluminium stays in the film. The film mass is a general conversion from a patent, not a measurement on this alloy.

### Aluminium, with both recovery units

| Out | Calculation | kg Al |
| --- | --- | ---: |
| Film on product | See basis | 20.3 |
| Hydroxide crystals | Etch 65 (midpoint) − etch drag-out 5 | 60.0 |
| Sludge: cleaning | 2 g/m² | 2.0 |
| Sludge: etch drag-out | 0.2 L/m² × 25 g/L ([5]) | 5.0 |
| Sludge: anodising drag-out | 0.2 L/m² × 10 g/L ([1], p. 311, upper value) | 2.0 |
| Sludge: retardation reject | 14.65 − 2.0 | 12.6 |
| **Total removed from the profile** | 2 + 65 + 34.96 | **102.0** |

The balance closes **by construction**: crystals and reject are found by difference. All dissolved metal is assumed to precipitate. At the 6 mg/L limit
discussed for Malvé ([2], pp. 6–7), about 0.2 kg would stay in 40 m³ of effluent.

| Solid (*calculated*) | With etch recovery | Without |
| --- | ---: | ---: |
| Aluminium to sludge, kg | 21.6 | 81.6 |
| Al(OH)₃ in sludge, dry (× 2.891), kg | 62.6 | 236.0 |
| Sludge cake at 25 % solids, kg | 250 | 944 |
| Al(OH)₃ crystals, dry, kg | 173.5 | 0 |

Etching supplies 65 / 81.6 = 80 % of the aluminium in waste treatment. The BREF gives 80–90 % ([1], p. 313).

### Acid and caustic

| Stream (*calculated*) | Calculation | kg |
| --- | --- | ---: |
| H₂SO₄ in anodising drag-out | 0.2 L/m² × 190 g/L free, plus 2.0 kg Al × 5.452 bound | 48.9 |
| H₂SO₄ in retardation reject | 12.65 kg Al × 5.452 bound = 69.0, plus 48.1 free | 117.0 |
| H₂SO₄ in film | As sulfate | 5.7 |
| **H₂SO₄ make-up** | Sum of unrounded values | **171.7** |
| HNO₃ make-up, drag-out only | 0.2 L/m² × 125 g/L | 25.0 |
| NaOH make-up, etch drag-out only | 0.2 L/m² × 60 g/L total NaOH ([5]) | 12.0 |

- **Free acid lost in the reject:** the unit takes out half the aluminium per pass and loses 10 % of the free acid (both **ASSUMED**; the BREF gives a depletion rate of 40–60 % for retardation in general, [1], p. 309). That needs 12.65 / (10 × 0.5) = 2.53 m³ of bath, × 190 × 10 % = 48.1 kg.
- **Check:** the reject is 117.0 / 171.7 = 68 % of the acid used, inside the 35–70 % of the BREF. The BREF does not define its basis in detail. Bound acid alone is 69 kg and cannot be recovered this way.
- **Without retardation,** discharging the same 12.65 kg Al at 17.5 g/L takes 0.72 m³ of bath and 206 kg of acid. At 10 g/L it takes 309 kg.
- **Caustic without recovery:** at least 65 × 1.482 = 96 kg of NaOH, one mole per mole of aluminium.
- **Nitrate instead of caustic:** in the patent etch, about 0.2 g of sodium nitrate per g of aluminium is the basic make-up ([5]), here 13 kg. It frees caustic in the crystalliser and roughly balances the drag-out.
  So the 13 kg of nitrate and the 12 kg of NaOH are alternatives, not a sum.

### Neutralisation

The acid streams hold 165.9 kg H₂SO₄ and 25 kg HNO₃, or 3.78 kmol of acid equivalents. In the reference case the dragged caustic covers 0.30. The other 3.48 kmol needs 139 kg of NaOH, or 129 kg of Ca(OH)₂.

**Malvé points the other way.** It neutralises with CO₂, and earlier used HCl ([2], pp. 9, 10 and 16). Both are acids, so its mixed waste appears to be alkaline, although it has acid retardation.
No etch crystalliser was found in its permit. The table shows how far that explains the difference:

| Case (*calculated*, per 1,000 m²) | Acid, kmol | Base from etch, kmol | Net |
| --- | ---: | ---: | --- |
| Reference, with crystalliser | 3.78 | 0.30 | 3.48 acidic |
| No crystalliser, NaOH at the minimum of 1 mol per mol Al (96 kg) | 3.78 | 2.41 | 1.37 acidic |
| No crystalliser, NaOH at the ratio of the patent bath, 60 / 25 = 2.4 kg per kg Al ([5]) (156 kg) | 3.78 | 3.90 | 0.12 alkaline |
| As above, with 1.0 A/dm² (see Sensitivity) | 2.46 | 3.90 | 1.44 alkaline |

- **Partial explanation:** without a crystalliser, all etched aluminium leaves as aluminate, with free caustic. The waste turns alkaline above about 151 kg of NaOH per 1,000 m², or 2.3 kg per kg of etched aluminium.
- **Other possible causes:** the reference may overstate the acid lost in the reject or the nitric acid drag-out. It may understate etch drag-out, and it leaves out the alkaline degreaser. Malvé's own caustic and acid use per m² is **OPEN**, so the cause there is not proven.
- **Conclusion, qualified:** the need for 139 kg of NaOH holds only for the reference case with etch recovery. It is not a general result. Without etch recovery the line can be near neutral or alkaline.
- **Coupling:** etch recovery removes alkalinity that can neutralise acid. The BREF credits it with lower neutralisation cost ([1], p. 313), which fits a line with alkaline waste. In a line with acidic waste the effect reverses.
- **Sulfate:** if NaOH neutralises the acid, the effluent carries 162.5 kg of sulfate, about 4,100 mg/L in 39.7 m³. Malvé's permit allows 1,600 mg/L ([2], p. 24). Meeting it by water alone would take about 102 m³.
  This also suggests that Malvé loses less acid or uses more water per m² than the reference case.
- **Lime:** up to 291 kg of gypsum (CaSO₄·2H₂O) could form, before its solubility is counted. That is more than the hydroxide in the sludge.

### Water

**This balance is once-through:** no treated water is returned. The recovery rate is **OPEN**.

| Item (*calculated*) | kg |
| --- | ---: |
| **In:** rinse water, five stages × 8 L/m² | 40,000 |
| Formed by neutralisation | 68 |
| **Out:** bound in Al(OH)₃ from cleaning and etching | 134 |
| Used by oxide film (19) and dissolved anodic aluminium (29) | 48 |
| Water in sludge cake, 75 % | 188 |
| Water on crystals, 10 % moisture (**ASSUMED**) | 19 |
| **Residual: effluent plus evaporation** | **39,679** |

The residual is found by difference and is not a measured discharge. It includes evaporation from hot baths, which is **OPEN**. Bath make-up, retardation water and sealing water are also **OPEN** and not counted.
At Malvé's 11.8 L/m² per stage, five stages would use 59 m³.

**Reuse cases.** Returned water replaces fresh rinse water. The rinse demand of 40 m³ and the sulfate load of the reference case stay the same.

| Share of rinse water recovered | Fresh water, m³ | Residual, m³ | Sulfate in residual, mg/L |
| --- | ---: | ---: | ---: |
| 0 (reference) | 40.0 | 39.7 | 4,100 |
| 17 % (**ASSUMED**, from the Malvé flow and limit above) | 33.3 | 33.0 | 4,900 |
| 50 % (**ASSUMED**, share in Protec's rinse bath 4 applied to the whole line) | 20.0 | 19.7 | 8,300 |

Residual = fresh water − 0.32 m³ (the net losses in the table above). Regeneration chemicals and any separate concentrate outlet are not counted.
Reuse saves water but not sulfate. It raises the concentration, so a concentration limit can cap the recovery rate unless salt is removed.

### Hydrogen

Etching and cleaning release 7.5 kg and the anodising cathodes 3.9 kg, together 11.4 kg or about 127 Nm³ (*calculated*). Nitrate in the etch would lower the first figure.

## Energy

**Basis: Faraday charge and cell voltage. This is not plant data.**

| Item (*calculated*) | Calculation | kWh/m² |
| --- | --- | ---: |
| Direct current | 104.2 Ah/m² × 20 V ([6], example of a 20,000 A plant) | 2.08 |
| Rectifier input | Efficiency 90 % (**ASSUMED**) | 2.31 |
| Bath chiller | × 2,800 / 8,800, ratio of chiller to direct current in the same example | 0.66 |
| **Sum** | | **2.98** |

- Pumps, air, extraction, hoists, recovery units and effluent treatment are **OPEN**.
- Heat for degreasing, etching and sealing is **OPEN**. It may be large: the BREF gives surface losses of 41–46 kW per m² of open bath at 90 °C ([1], Table 3.1, p. 148). Protec therefore fits sliding covers to its 98 °C sealing baths ([3], pp. 9–10).
- Recovering heat from sealing baths is BAT ([1], p. 415).
- Malvé's stated total energy at maximum output is 0.083 PJ/a ([2], p. 8). Over 12,000 t/a that is 6.9 GJ per tonne of profile. Without the area per tonne it cannot check the figure above.

## Sensitivity

| Case (*calculated*, per 1,000 m²) | Al dissolved in bath, kg | Sludge Al, kg | H₂SO₄ make-up, kg | Rectifier and chiller, kWh |
| --- | ---: | ---: | ---: | ---: |
| Reference | 14.6 | 21.6 | 172 | 2,980 |
| 1.0 A/dm² and 17 V | 7.7 | 14.7 | 107 | 2,020 |
| 133 Ah/m² and 22 V | 24.4 | 31.4 | 262 | 4,190 |
| Film density 2.6 g/cm³ (**ASSUMED**) | 10.4 | 17.4 | 134 | 2,980 |
| Drag-out 0.1 L/m² | 14.6 | 19.1 | 157 | 2,980 |

The 133 Ah/m² case doubles a patent example: 40 min at 1 A/dm² gave 10 µm on an Al-Mg-Si extrusion, in weaker acid ([10], Example 3). These are cases, not limits.
Charge per µm drives acid, sludge and power, so it is the first number to measure.

## Links to the library

| Entry | Relation |
| --- | --- |
| `aluminium-extrusion` in `lci/open/metals-alloys.yaml` | The substrate. It has no surface area per kg, which is needed to link the two |
| [Pickling acid regeneration](1599-pickling-acid-regeneration.md) | Treats hydrochloric acid with iron from steel. It leaves bath control and rinsing to this issue. Only the retardation principle is shared; its plant does not fit this liquor |
| `steel-galvanised-sheet` in `lci/open/steel-routes.yaml` | Zinc on steel strip. No overlap with this finish |
| `sulfuric-acid-1`, `nitric-acid-1`, `chlor-alkali-1` | Acid and caustic supply |
| `demineralised-water-1`, `hydrated-lime-1` | Sealing water; alternative base |
| `alumina-1` | Same hydroxide crystallisation, at far larger scale |
| `aluminium-sulfate-1` | Possible user of the crystals. Quality is **OPEN** |
| [Thin-film PV modules](1660-thin-film-pv-modules.md) | Anodised frames would be a possible use |

No library file was changed.

## Hazards and regulated substances

**Not assessed.** What the sources show:

- **Corrosive baths and mist.** US workplace limits are 1 mg/m³ for sulfuric acid, 2 mg/m³ for sodium hydroxide and 2 ppm for nitric acid ([11]). Malvé scrubs the air extracted from its baths ([2], p. 8).
- **Hydrogen** forms at the etch and the cathodes. Protec extracts it at the anodising baths ([3], p. 13). Ventilation needs are **OPEN**.
- **Nickel** enters with cold sealing or some colouring baths. The selected route uses neither. The BREF flow scheme does list nickel salts at the sealing step ([1], p. 63), so the sealing additive must be checked.
- **PFOS** was a concern in mist suppressants; PFOS-free surfactants are BAT ([1], pp. 64 and 415).
- **Cyanide and hexavalent chromium** are not part of the selected route.
- **Waste status.** US hazardous waste code F006 excludes sludge from sulfuric acid anodising of aluminium ([12]). Other rules can still apply. The EU status is **OPEN**.
- **US discharge rules** name anodising as a core metal-finishing operation ([13]).

## Open points

1. Metered electricity and heat per m². The [first draft of the revised BREF](https://eippcb.jrc.ec.europa.eu/reference/surface-treatment-metals-and-plastics), February 2025, has plant charts of energy and water per m². The site was offline when this brief was written, so they were **not read**.
2. Film mass and charge at 20 µm on 6060 or 6063 alloy.
3. Surface area per tonne of profile, and area anodised per year at a named plant.
4. Evaporation and heat loss of the hot baths.
5. Water recovery rate at a named plant: flows, salt removal, regeneration chemicals and concentrate outlet.
6. Whether mixed waste is acidic or alkaline at a plant with etch recovery, and caustic and acid use per m² at Malvé.
7. Performance of a retardation unit on this bath: free acid lost, aluminium removed, water used.
8. Whether present-day matt etches allow crystallisation, and the purity of the crystals.
9. Metal lost in desmutting, and nitrogen in the effluent.
10. How a plant with etch recovery meets its sulfate limit.
11. European thickness classes and sealing tests.

## Priority recommendation

**Keep P2.** The route is commercial, fills a gap named in the open data, and joins electrochemistry, crystallisation, acid recovery and water reuse in one flowsheet.
Start with a small open activity per m² that adds to `aluminium-extrusion`, once points 1 to 3 are closed. A process folder is worthwhile if points 5 to 7 also get plant data,
because the coupled acid and caustic loops are the engineering question.

## Source register

Read on 2026-12-29 and 2026-12-30. All facts are restated in our own form.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | European Commission, [Reference Document on Best Available Techniques for the Surface Treatment of Metals and Plastics](https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/stm_bref_0806.pdf), August 2006 (printed page numbers) | Conditions, losses, water, recovery, BAT | Commission reuse policy, Decision 2011/833/EU, with acknowledgement |
| 2 | Provincie Antwerpen, [permit decision MLAV1/1000000194, NV Malve, Hoogstraten](https://gpbv.omgeving.vlaanderen.be/api/view/vergunningsbesluiten/bestand?uniekeSleutel=c447054f-fb1b-40b4-be1e-3e9e0b77b463), 30 September 2010 (in Dutch) | Deployment, water, reuse, energy, treatment | Official act of a public authority, no copyright under the Belgian Code of Economic Law, art. XI.172 § 2 |
| 3 | Provincie Limburg, [permit decision V2016N010696, PROTEC nv, Overpelt](https://gpbv.omgeving.vlaanderen.be/api/view/vergunningsbesluiten/bestand?uniekeSleutel=636138ca-ad2a-4b82-917c-0b568c3f12fc), 15 March 2017 (in Dutch) | Deployment, baths, treatment, reuse | As [2] |
| 4 | US Department of Defense, [UFGS 08 51 13, Aluminum Windows](https://www.wbdg.org/FFC/DOD/UFGS/UFGS%2008%2051%2013.pdf), May 2019 | Film specification | US government work |
| 5 | Hunter, R. F. and Hohn, P., [US 5,091,046](https://patents.google.com/patent/US5091046A/en), Caustic etching of aluminum with matte finish and low waste capability, Eco-Tec, 25 February 1992 | Etch bath, regeneration flow | US patent text, typically not under copyright (USPTO terms) |
| 6 | Lerner, M. M., [US 5,620,582](https://patents.google.com/patent/US5620582A/en), Energy-saving process for architectural anodizing, 15 April 1997 | Time, current density, voltage, chiller ratio | As [5] |
| 7 | Ali, A., Nymann, M. C., Christensen, M. L. and Quist-Jensen, C. A., Industrial Wastewater Treatment by Nanofiltration—A Case Study on the Anodizing Industry, Membranes 10 (2020) 85, [doi:10.3390/membranes10050085](https://doi.org/10.3390/membranes10050085) | Rinse analysis | CC BY 4.0 |
| 8 | Wong, C.-M. and Moji, Y., [US 4,894,127](https://patents.google.com/patent/US4894127A/en), Method for anodizing aluminum, Boeing, 16 January 1990 | Film mass per µm | As [5] |
| 9 | Le, H. G., Watcher, J. M. and Smith, C. A., McDonnell Douglas, [Comparison of sulfuric and oxalic acid anodizing for preparation of thermal control coatings for spacecraft](https://ntrs.nasa.gov/citations/19890003246), NASA NTRS 19890003246 | Sulfate in film | Contractor paper, public on NTRS. No open licence confirmed. One range used as a fact |
| 10 | Terai, S. et al., [US 3,935,084](https://patents.google.com/patent/US3935084A/en), Anodizing process, Sumitomo Light Metal Industries, 27 January 1976 | High-charge case | As [5] |
| 11 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1 | Exposure limits | US government work |
| 12 | [40 CFR 261.31](https://www.ecfr.gov/current/title-40/section-261.31), entry F006 | Waste listing | US government work |
| 13 | [40 CFR 433.10](https://www.ecfr.gov/current/title-40/section-433.10), paragraph (a) | Discharge rules | US government work |
| 14 | Bell, C. and contributors, [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), `elements.periodic_table` | Atomic masses | MIT |

Patent expiry does not decide freedom to operate, which was not checked. Locators for [5], [8] and [10] name the section or example, because the online text has no column numbers. No value was taken from Ullmann, Kirk-Othmer, a product standard or a licensed database.
