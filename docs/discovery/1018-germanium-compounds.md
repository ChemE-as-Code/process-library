---
stage: design-brief/v1
issue: 1018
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
    document: 1018-germanium-compounds.md
    issue: 1018
    author: claude
  sha256: 82f839fce19ca2ac12b8c3bd60c9965b01f2e5f58c8c99d311d7b534294dd831
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: The opening text uses 1 kg Ge in GeO2 (1.4406 kg oxide) as functional unit. Product
          adds an assumed 20 t/a of contained germanium.
      feeds:
        state: present
        evidence: Feed assay takes a dried precipitate with 45% GeO2, so 3.45 kg per kg Ge. The reagent
          table adds 9.9 kg of bought hydrogen chloride, 0.95 kg chlorine and 19.3 L pure water.
      product_grade_state:
        state: present
        evidence: Product sets dried, packed GeO2 powder of at least 99.999% purity. Single impurity limits
          and particle size are open.
      route:
        state: present
        evidence: Refining options selects hydrochloric acid distillation, vapour scrubbing with 6.1 N
          acid and chlorine, then hydrolysis in pure water.
      boundary:
        state: present
        evidence: 'Boundary starts at dried concentrate delivered from #790 and ends at packed GeO2. Hydrogen
          reduction and off-site waste treatment are out.'
      assumptions:
        state: present
        evidence: Germanium balance labels dissolving at 99%, scrubbing at 99% and drying at 99.5% as
          assumed. The reagent table assumes 20 L of still liquor per kg Ge.
      comparison:
        state: present
        evidence: 'Check against plant wastewater sets the balance beside EPA plant streams: about 0.2%
          germanium loss in still liquor against 2.4% here, and 63 against 20 L/kg.'
      target:
        state: present
        evidence: Open points names a block flow diagram and stream list from concentrate to packed GeO2,
          tracking Ge, Cl, As, Sb and water at two liquor volumes.
    consistency:
      confirmed: true
      evidence: 'Recomputed the 92.9% chain yield, every step loss, five sensitivity yields, the EPA loss
        products, acid, chlorine and GeCl4 flows and the chain yield with #790; all agree. The 1.0628
        kg at the #790 gate matches that brief.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] chain and 760 °C; [2] 2025 price and 99.999 % basis; [3] Chihong and Lincang
        output; [4] feed grade, plant counts, the three water flows and the 470, 950 and 454 mg/L analyses;
        [5] 45 % GeO₂ residue; [7] 97 % distillation at 100 °C and 7.15 N, 99.1 % dissolution, 200 °C
        drying; [8] four washes; [9] filter-cake route; [10] 6.1 N acid, flows and nearly 3 L/h; [15]
        weights. Text recognition damaged the acid rate in [10], so 200 mL/min is unchecked. For [12]
        only the abstract and for [13] only the project page were read. Not read: [6] (HTTP 403), [11]
        and [14] (robots.txt). Checked in our files: the gate figures of #790 and the 170 kg CO₂e background
        record.'
    open:
    - 'The brief forbids opening a process folder until the concentrate has a full analysis (point 1)
      and still liquor strength, volume and acid recovery (point 3) have a source or measurement. Needed:
      those data, or a recorded decision to proceed on assumptions.'
    - 'The gate with #790 is not agreed. That brief still includes distillation and hydrolysis, ends at
      GeO2 and says to settle the gate first. Needed: one boundary adopted in both briefs.'
    - 'Unread sources: [11] (excluded by robots.txt) carries the 5.5 and 8 mol/L acid limits that size
      the still acid and rule out returning the filtrate; [6] (HTTP 403), the full text of [12] (abstract
      only), [13] (project page only) and [14] (excluded by robots.txt) carry side figures. Needed: a
      person reads [11, §4.1] and the acid rate on the page scan of [10].'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Steam, electricity and refrigeration per kg Ge.
    - Germanium recovery from hydrolysis filtrate and spent column acid.
    - Single impurity limits, and GeCl4 as a second product.
---
# Germanium compounds: high-purity germanium dioxide from concentrate

**Unreviewed discovery brief for [#1018](https://github.com/ChemE-as-Code/process-library/issues/1018) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Maturity is **not assessed**.

**Recommendation: model 99.999 % germanium dioxide (GeO₂), made from a purchased germanium concentrate through germanium tetrachloride (GeCl₄).** The steps are chlorination in hydrochloric acid, distillation, acid scrubbing of the vapour, hydrolysis and drying.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our own arithmetic, and **OPEN** marks missing data. The functional unit is **1 kg of germanium contained in GeO₂**, which is 1.4406 kg GeO₂. "Per kg Ge" below means per functional unit unless another basis is named.

**Main results** (*calculated* for the reference case):

- **Feed: 1.076 kg Ge, or 3.45 kg of concentrate at 45 % GeO₂.** The refining yield is 92.9 %.
- **Hydrogen chloride: about 9.9 kg bought per kg Ge if nothing is recovered.** The reaction binds only 2.1 kg, and hydrolysis releases almost all of that again.
- **The hydrolysis filtrate carries about 1.8 % of the germanium** and is too dilute to go straight back to the still.
- **Energy per kg Ge is OPEN.** No source read gives it.

## Product

| Item | Reference case | Basis |
|---|---|---|
| Product | GeO₂ powder, dried and packed | First solid product of the chain; metal is made from it [1, p. 6] |
| Purity | At least 99.999 % | Grade of the published price quotation [2, p. 1, note 4] |
| Limits for single impurities, particle size, crystal form | **OPEN** | No buyer or producer specification read |
| Germanium content | 69.4 % | *Calculated*, 72.630 / 104.628 |
| Price | 2,500 USD/kg in 2025, estimated; 1,281 in 2024 | [2, p. 1] |
| Capacity | 20 t/a of contained Ge | **ASSUMED**, below the scale of the companies listed next |

**Conversions.** Atomic weights are the CIAAW abridged standard values [15]: Ge 72.630, O 15.999, Cl 35.45, H 1.0080 and As 74.922. The [#790 brief](790-germanium-recovery.md) uses the same source for Ge and O. This gives M(GeO₂) = 104.628, M(GeCl₄) = 214.43 and M(HCl) = 36.458 kg/kmol.

### Product forms

| Form | Use | Decision |
|---|---|---|
| **GeO₂** | Optical glass, polyester catalyst, feed for metal [3, p. 30.1] | **Selected.** It has a quoted price and grade, and the plant water data below end here |
| GeCl₄ | Optical fibre [3, p. 30.1] | Same chain without hydrolysis. A second outlet, for [#985](985-optical-fibre.md). Fibre-grade limits **OPEN** |
| Metal, zone-refined | Infrared optics, wafers [3, p. 30.1] | Later add-on: reduction, casting, acid wash, zone refining |
| Catalyst solution | Polyester; sold by the Trail plant [3, p. 30.1] | Not selected, composition **OPEN** |

## Demonstrated scale

| Company or site | What is documented | Source |
|---|---|---|
| Yunnan Chihong, China | Capacity 60 t/a Ge in products; 55.9 t made in 2022 | [3, p. 30.3] |
| Yunnan Lincang Xinyuan, China | Capacity 47.6 t/a of germanium ingot; 31.2 t of germanium products made in 2022. Also sells GeCl₄ | [3, p. 30.3] |
| Trail, Canada | GeO₂, GeCl₄ and catalyst solution from zinc residues. Tonnage **OPEN** | [3, p. 30.1] |
| Quapaw, USA | GeCl₄ and wafers from imported and recycled germanium. Tonnage **OPEN** | [2, p. 1; 3, p. 30.1] |
| United States in the 1980s | Three germanium or gallium plants with chlorination, three with hydrolysis. Tonnage **OPEN** | [4, p. 5261] |

These are company figures for all germanium products, not the output of one refining line. USGS describes one refining chain whatever the origin of the concentrate: chlorination, distillation, hydrolysis and, for metal, reduction with hydrogen [3, p. 30.1]. That supports the route at the scale of tens of tonnes a year. It does not prove the conditions used at any one site.

## Boundary and gate to #790

| | Limit |
|---|---|
| Start | Dried germanium concentrate, delivered to the refinery |
| Inside | Chlorination, distillation, arsenic removal, hydrolysis, filtration, washing, drying, packing, vent scrubbing |
| End | Packed GeO₂ |
| Leaving | Still residue, spent acid, scrubber liquor, hydrolysis filtrate, dust |
| Outside | Everything up to the concentrate, off-site waste treatment, hydrogen reduction, optical fibre |

**The gate is the dried concentrate that leaves the "Germanate precipitation" step of [#790](790-germanium-recovery.md).** That step belongs to #790. Chlorination, distillation, hydrolysis, washing and drying belong here. The refinery buys the concentrate at that gate, even when both plants share a site.

*Calculated* effect on #790: 1.0628 / 1.9660 = 54.1 % of the germanium in the zinc concentrate, or 1.0628 / 1.6809 = 63.2 % of that in the fume, reaches the gate. With the yield found here the full chain gives 50.2 % and 58.7 %. #790 has 50.9 % and 59.5 % with its own two refining rows.

**Follow-up needed in the #790 brief** (not edited here):

1. Move its functional unit to 1 kg Ge in concentrate at this gate.
2. Remove its "Chlorination and distillation" and "Hydrolysis, washing, drying" rows and the related acid and water flows, or mark them as covered by #1018.
3. Point its open question on hydrolysis water to the plant figure below: 18.87 L/kg Ge, against its assumed 11 L.
4. State the form, moisture and impurities of the concentrate it delivers.

### Feed assay

| Material | Germanium | Use here |
|---|---:|---|
| **Precipitate from an alkaline strip liquor**, washed and dried | 45 % GeO₂ = 31.2 % Ge (*calculated*) | **Reference.** Example in a patent for smelter fume leach liquor [5, col. 3, lines 49–64]. Same kind of material as at the #790 gate, but another extractant |
| Concentrates treated by US plants | 0.3–7 % | Low-grade case [4, p. 5255] |
| Fume from germanium-rich lignite | 0.53 % | Not used. In the laboratory 94.43 % of its germanium was leached in hydrochloric acid [6, abstract and Table 2] |

The other 55 % of the reference concentrate is **OPEN**, including arsenic, antimony, silica, sodium and moisture. Dry matter is ASSUMED.

## Refining options

| Step | Option | Evidence | Decision |
|---|---|---|---|
| Chlorination | **Hydrochloric acid and distillation** | Standard for concentrates [1, p. 6; 4, p. 5256]. Laboratory distillation yield 97 % [7, col. 8, lines 15–17] | **Reference** |
| | Chlorine gas on metal scrap | One-pound batch; the metal burns in chlorine [8, col. 3, lines 2–13] | For scrap. Plant scale of this step **OPEN** |
| | Hydrogen chloride gas on wet filter cake | Described for optical fibre waste [9, abstract]. Adds no water. Yield and plant scale **OPEN** | Variant to test, since it would cut spent acid |
| Arsenic removal | **Scrubbing GeCl₄ vapour with 6.1 N acid and chlorine** | Steady run at nearly 3 L/h GeCl₄, more than 1,000 L treated [10, col. 7, lines 1–37] | **Reference** |
| | Repeated washing of liquid GeCl₄ with 12 N acid and chlorine | Four washes at laboratory scale matched column distillation [8, col. 3, lines 13–33] | Alternative; needs stronger acid |
| | Repeated fractional distillation with chlorine | Described as large-scale practice in a patent filed in 1952 [8, col. 1] | Alternative; no flow data found |
| Hydrolysis | **Pure water, then filtration** | Plant water use reported [4, p. 5277] | **Reference** |

The scrubbing column of the reference would handle about 1.9 kg Ge/h, or 17 t/a if it ran all year (*calculated*, 3.0 L/h × 0.637 kg Ge/L × 8,760 h). So one small glass line comes close to the assumed capacity.

The reference is **assembled from several sources and is not one plant**.

**Conditions.**

- **Still.** A review gives 5.5 mol/L HCl as the level below which conversion to GeCl₄ is hindered, and 8 mol/L as the level above which its hydrolysis is suppressed [11, §4.1]. The patent distils at 100 °C for 1 h from 7.15 N acid [7, col. 8, lines 3–10].
- **Arsenic.** GeCl₄ boils at 83.1 °C and AsCl₃ at 130.2 °C. An oxidant such as sodium chlorate is added before distillation, so that arsenic stays behind as arsenic acid [11, §4.1].
- **Scrubbing column.** 83–90 °C, with glycol-cooled condensers at about −40 °C [10, col. 7, lines 21–26].
- **Hydrolysis.** Water cleaned by ion exchange and activated charcoal [7, col. 7, lines 19–23]. The review gives 0 °C [11, §4.1].
- **Drying.** 200 °C [7, col. 7, lines 24–25].

## Reactions

| Step | Reaction |
|---|---|
| Chlorination | GeO₂ + 4 HCl → GeCl₄ + 2 H₂O |
| Arsenic oxidation in the still | 3 H₃AsO₃ + NaClO₃ → 3 H₃AsO₄ + NaCl |
| Arsenic oxidation in the column | H₃AsO₃ + Cl₂ + H₂O → H₃AsO₄ + 2 HCl |
| Hydrolysis | GeCl₄ + 2 H₂O → GeO₂ + 4 HCl |
| Metal add-on | GeO₂ + 2 H₂ → Ge + 2 H₂O |
| Scrap variant | Ge + 2 Cl₂ → GeCl₄ |

## Germanium balance

Basis: 1 kg Ge in packed GeO₂, once through, no internal recycle. Values are *calculated* in kg Ge.

| Step | Yield and basis | In | Out | Loss | Loss leaves with |
|---|---|---:|---:|---:|---|
| Dissolving the concentrate | 99 %, **ASSUMED** | 1.0764 | 1.0657 | 0.0108 | Undissolved still residue |
| Distillation of GeCl₄ | 97 %, laboratory [7, col. 8, lines 15–17] | 1.0657 | 1.0337 | 0.0320 | 0.0067 to scrubber liquor (see below), 0.0253 to still liquor by difference |
| Scrubbing column | 99 %, **ASSUMED** | 1.0337 | 1.0234 | 0.0103 | Spent column acid |
| Hydrolysis and filtration | 98.21 %, *calculated* from plant water data [4, pp. 5277 and 5281] | 1.0234 | 1.0050 | 0.0183 | Hydrolysis filtrate |
| Drying and packing | 99.5 %, **ASSUMED** | 1.0050 | 1.0000 | 0.0050 | Dust and handling losses |
| **Total** | **92.9 %** | **1.0764** | **1.0000** | **0.0764** | |

**Closure.** Product 1.0000 + losses 0.0764 = feed 1.0764. This closes *by construction*, because each step's loss is its input minus its output. It is not an independent test.

**Dissolving.** The nearest measured value is 99.1 % for chlorine leaching of a metallic residue [7, col. 7, lines 66–68]. That is a different feed, so 99 % remains an assumption.

### Check against plant wastewater

An EPA study gives water flows per tonne of germanium and one analysis of each stream. Multiplying them gives the germanium leaving in water (*calculated*):

| Stream | Flow, L per kg Ge treated | Ge, mg/L [4, p. 5281] | Ge lost |
|---|---:|---:|---:|
| Still liquor | 63 [4, p. 5275] | 31 | 0.20 % |
| Chlorinator scrubber | 13.17 [4, p. 5276] | 470 | 0.62 % |
| Hydrolysis filtrate | 18.87 [4, p. 5277] | 950 | 1.79 % |

- **How far this can be trusted.** The still liquor flow comes from one plant and the other two flows from another. The sampling table does not name its plant. The products are therefore estimates, not measured losses, and the 98.21 % in the balance shares this weakness.
- **The still.** The plant data suggest a loss to still liquor of about 0.2 %, far below the 2.4 % (0.0253 / 1.0657) in our balance. The laboratory yield may be too low for a plant. Losses with solids are not in the EPA figures.
- **A warning from the same tables.** The acid wash of metal bars has 155.72 L/kg [4, p. 5278] and 454 mg/L [4, p. 5281], a loss of 7.1 %. The EPA cost estimate uses 4,000 mg/L instead [4, p. 5302], which would mean 62 %. Pairing the wrong flow and concentration can give nonsense.

**Another figure points lower.** A detector project reports an average yield of about 70 % for industrial chemical reprocessing of germanium metal [12, §5 opening text and §5.3]. That covers a full cycle of scrap, not this feed. It is recorded as a caution and not used.

### Sensitivity

| Change (*calculated*; every changed yield is **ASSUMED** unless noted) | Feed, kg Ge | Yield |
|---|---:|---:|
| Reference | 1.076 | 92.9 % |
| Distillation at 99.2 %, from the two EPA still streams above | 1.053 | 95.0 % |
| Nine tenths of the filtrate germanium recovered and returned as concentrate | 1.059 | 94.4 % |
| Hydrolysis at 95 % | 1.113 | 89.9 % |
| Dissolving, or the column, at 95 % | 1.122 | 89.1 % |
| Distillation at 90 % | 1.160 | 86.2 % |

At the 2025 price the 0.0764 kg Ge lost equals about 275 USD of GeO₂ per kg Ge (*calculated*). Recovery from the residues is therefore worth designing for.

## Reagents, water and residues

Per kg Ge in product, *calculated* from the balance.

| Flow | Amount | Basis |
|---|---:|---|
| Concentrate, dry | 3.45 kg | 1.0764 / 0.3124. Holds 1.55 kg GeO₂ and 1.90 kg of other matter |
| Still liquor | 21.5 L | 20 L per kg Ge fed, **ASSUMED**. EPA plant: 63 L/kg, which gives 68 L |
| Hydrogen chloride bound in the still | 2.14 kg | Stoichiometric, 2.008 kg per kg Ge dissolved. Acid used by impurities is **OPEN** |
| Free hydrogen chloride left in the still | 6.28 kg | 21.5 L at 8 mol/L, **ASSUMED** from [11, §4.1] |
| Column acid, 6.1 N | 6.5 L, with 1.44 kg HCl | 200 mL/min of acid to 50 mL/min of GeCl₄ [10, col. 7, lines 1–14] |
| Chlorine to the two columns | 0.95 kg | 5 L/min to each at 14.7 psia and 70 °F [10, col. 7, lines 14–17] |
| GeCl₄ to the column | 3.05 kg, 1.62 L | Density 1.88 kg/L, from the molar volume in `chemicals` [13] |
| Pure water to hydrolysis | 19.3 L | 18.87 L per kg Ge hydrolysed [4, p. 5277]. The reaction uses 0.51 kg. Whether cake washing is included is **OPEN** |
| Hydrogen chloride released in hydrolysis | 2.05 kg | Stoichiometric |
| Scrubber water | 14.2 L | 13.17 L per kg Ge chlorinated [4, p. 5276] |
| Sodium chlorate | **OPEN** | 0.47 kg per kg As(III) by stoichiometry; arsenic in the feed is unknown |

**Consistency of the acid.** The still needs 2.14 + 6.28 = 8.42 kg HCl. The purchased acid is **ASSUMED** to be 33 wt% HCl, the product strength of the library's `hydrogen-chloride-1` ([D-001 and D-002](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrogen-chloride-1/DESIGN.md)); no germanium source read gives a purchase strength. That is 8.42 / 0.33 = 25.5 kg of acid, which brings 17.1 kg of water, and the reaction adds 0.5 kg. This fits 21.5 L of 8 mol/L acid at an **ASSUMED** density of 1.13 kg/L, which holds about 18 kg of water. So 20 L/kg is close to what fresh 33 wt% acid gives without extra water. The larger EPA flow means a leaner feed, more water, or both; the study does not say.

**Chloride account.** The 2.14 kg HCl bound in the still leaves as 2.05 kg from hydrolysis and 0.08 kg with the GeCl₄ lost in between (difference by rounding). Chlorination and hydrolysis together use no hydrogen chloride, so purchased acid only replaces what leaves in liquors.

### What the balance shows

1. **Acid recovery decides the reagent use.** Without recovery the plant buys 8.42 + 1.44 = 9.86 kg HCl. Neutralising all of it needs about 10 kg of Ca(OH)₂. At 63 L/kg of still liquor and the same acidity, also ASSUMED for that plant, the figures are about 23 and 24 kg. The patent recovers acid from both the still liquor and the hydrolysis liquor [7, col. 7, lines 29–32], but gives no yield.
2. **The filtrate cannot go straight back.** At 18.87 L/kg Ge it holds about 2.9 mol/L HCl, below the 5.5 mol/L at which GeCl₄ formation already suffers. It must first be strengthened, or its germanium precipitated.
3. **Spent column acid has an outlet.** The patent allows it to be used in chlorination [10, col. 6, lines 1–3]. It is weaker than the still needs, so it raises the liquor volume. The balance takes no credit for it.
4. **Chlorine is far in excess.** Two arsenic cases from the column patent, with all arsenic **ASSUMED** trivalent: 0.3 g As per litre of crude GeCl₄, the top of the range in its Example 1 and the feed of its Example 2 [10, col. 6, lines 43–45 and 56–58], needs about 0.5 g of chlorine per kg Ge. The 20 g/L upper limit of Example 3, the run that supplies our flows [10, col. 6, lines 70–71], needs about 31 g (*calculated*, 1.62 L × g As/L × 70.90 / 74.922). The feed is 0.95 kg. Neither case is an assay of our feed, whose arsenic is **OPEN**. Unless it is recirculated, the rest goes to the scrubber and needs about 1.1 kg of NaOH.
5. **Feed grade dominates the solids.** At 0.3–7 % Ge the feed rises to 359–15 kg per kg Ge, with the reference yield ASSUMED unchanged. A process model needs separate cases for rich and lean concentrate.

## Energy

**OPEN: steam, electricity, refrigeration and cooling per kg Ge.** Two partial figures only:

- **Heat floor by our arithmetic, not a plant figure.** Heating 21.5 L of still liquor by 80 K takes 5.8 MJ at an **ASSUMED** 3 kJ/(kg K) and the 1.13 kg/L assumed above. The 80 K runs from an **ASSUMED** 20 °C feed to the 100 °C distillation temperature of the patent [7, col. 8, lines 9–10]; the patent gives no feed temperature. Drying a cake with an **ASSUMED** 30 % moisture takes 1.6 MJ at an **ASSUMED** 2.6 MJ per kg of water. Evaporation of acid in the still, column reboil, acid recovery and losses are missing and may be larger.
- **Site size.** EPA puts one water treatment option at 7,496 kWh/a and about 3 % of a typical plant's electricity [4, p. 5302]. This implies about 250,000 kWh/a for such a plant (*calculated*). Its output is not given and may include gallium and metal, so no figure per kg can be derived.

## Metal add-on

Not in the balance. Reduction needs 0.056 kg H₂ per kg Ge by stoichiometry. USGS gives 760 °C [1, p. 6], the review 650–670 °C [11, §4.1]. Bars are then washed in hydrofluoric and nitric acid and zone-refined [4, p. 5257]. The wash water holds much fluoride (40,000 mg/L in one sample [4, p. 5281]) and needs its own treatment. Yields, hydrogen excess and the share of bar ends returned are **OPEN**.

## Residues, emissions and hazards

- **Still residue and liquor** carry the impurities of the concentrate. The EPA sample held 150 mg/L zinc, 2.0 mg/L nickel and 1.7 mg/L arsenic [4, p. 5281]. Values for the reference feed are **OPEN**.
- **Vents** carry hydrogen chloride and chlorine, and GeCl₄ if condensers fail. The EPA study says that all plants chlorinating germanium scrubbed them with water [4, p. 5273]. Emission after the scrubber is **OPEN**.
- **US discharge limits** exist per kg of germanium for arsenic, lead, zinc, fluoride and suspended solids, set separately for each stream [14].
- **GeCl₄ and water.** GeCl₄ forms hydrogen chloride with water. It must stay dry until hydrolysis.
- **Mixing chlorate and strong hydrochloric acid** releases chlorine and other toxic gases. Dosing and venting need a safety study.
- Toxicity, workplace limits, corrosion, hydrogen safety for the metal add-on and waste classification are **not assessed**.

## Library interfaces

| Item | Use |
|---|---|
| [Germanium recovery, #790](790-germanium-recovery.md) | Supplies the concentrate. Its allocation to zinc, lead and germanium is still open and carries over to the feed here |
| `hydrogen-chloride-1` | Hydrochloric acid, 33 wt%, for the still and column. Arsenic and metal limits to be checked |
| `demineralised-water-1` | Hydrolysis water; may need polishing for 99.999 % GeO₂ |
| `chlor-alkali-1` | Chlorine, and sodium hydroxide for the scrubber |
| `sodium-chlorate-1`, `hydrated-lime-1` | Arsenic oxidation, neutralisation |
| `hydrogen-1` | Metal add-on only |
| Open LCI entry `germanium` in `lci/open/metals-alloys.yaml` | 170 kg CO₂e/kg, cradle to gate. Compare with it; do not use it as the feed and then add refining |
| [Optical fibre, #985](985-optical-fibre.md) | Takes GeCl₄. Its germanium-bearing waste could return here |

The refinery makes one product in the reference case, so it needs no allocation of its own. If GeCl₄ and GeO₂ are sold together, divide the shared steps by contained germanium and charge hydrolysis and drying to GeO₂ only.

## Open points and next deliverable

1. Full analysis and moisture of a concentrate, with arsenic, antimony, silica and sodium.
2. Germanium balance of one refinery over one period, including still solids.
3. Acid strength and volume of the still liquor, and acid recovery yield.
4. Hydrolysis loss measured with its matching water flow and acidity.
5. Impurity limits for GeO₂, and for GeCl₄ as a second product.
6. Steam, electricity and refrigeration.
7. Treatment and germanium recovery for the hydrolysis filtrate and spent column acid.

**Next bounded deliverable:** a block flow diagram and stream list from concentrate to packed GeO₂, with Ge, Cl, As, Sb and water followed through every outlet. It should compare the liquor volumes of 20 and 63 L/kg with and without acid recovery. Do not open a process folder before points 1 and 3 have a source or a measured value.

## Source register

Facts and single values only, in our own words. No tables, figures or text are reproduced.

| No. | Source | Read | Reuse |
|---|---|---|---|
| 1 | Butterman and Jorgenson, *Germanium*, [USGS Open-File Report 2004-1218](https://pubs.usgs.gov/of/2004/1218/2004-1218.pdf) (2005). Printed page numbers | pp. 6–7 | US public domain, except its Figure 1, not used |
| 2 | USGS, *Mineral Commodity Summaries 2026*, [Germanium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-germanium.pdf) | In full | US public domain. Prices credited there to Argus |
| 3 | USGS, *2022 Minerals Yearbook*, [Germanium, advance release](https://pubs.usgs.gov/myb/vol1/2022/myb1-2022-germanium.pdf) (July 2025) | pp. 30.1–30.3 | US public domain for the most part, per its notice. Company figures credited there to company reports |
| 4 | US EPA, *Development Document for Effluent Limitations Guidelines and Standards for the Nonferrous Metals Manufacturing Point Source Category*, [Volume X](https://19january2021snapshot.epa.gov/sites/static/files/2015-10/documents/nfmm_dd_1989_vol_10.pdf) (May 1989), Primary and Secondary Germanium and Gallium. Printed page numbers | Sections III, V, VIII; flow basis in IX | US government publication. No copyright notice seen in the parts read |
| 5 | Krajewski and Hanusch (Preussag), [US 4,666,686](https://patents.google.com/patent/US4666686A/en) (1987) | Examples 1–8, on the page scan | US patent text. No copyright notice seen in the parts read |
| 6 | Xu et al., *Leaching kinetics and mechanisms in efficient chlorination leaching of germanium-rich fume dust*, RSC Advances 16, 32555 (2026), [10.1039/d6ra01890d](https://doi.org/10.1039/d6ra01890d) | Abstract, §§1–3.1 | CC BY 3.0 |
| 7 | Lebleu et al. (Penarroya), [US 4,090,871](https://patents.google.com/patent/US4090871A/en) (1978) | Description; cols. 7–8 on the page scan | As [5] |
| 8 | Theuerer (Bell Telephone Laboratories), [US 2,811,418](https://patents.google.com/patent/US2811418A/en) (1957) | In full; col. 3 on the page scan | As [5] |
| 9 | Bohrer et al. (Lucent), [US 6,337,057](https://patents.google.com/patent/US6337057B1/en) (2002) | Abstract and cols. 1–4 | As [5] |
| 10 | Ernst and Muro (American Metal Climax), [US 3,102,786](https://patents.google.com/patent/US3102786A/en) (1963) | Description; cols. 3–7 on the page scan | As [5] |
| 11 | Xu et al., *A Review of Germanium Recovery from Zinc Smelting Residues: From Enrichment to High-Purity Preparation*, Separations 13, 235 (2026), [10.3390/separations13080235](https://doi.org/10.3390/separations13080235) | §4.1 | CC BY 4.0 |
| 12 | Abgrall et al., *The Processing of Enriched Germanium for the Majorana Demonstrator*, [arXiv 1707.06255](https://arxiv.org/abs/1707.06255) (2017) | §§4–5 | No open licence (arXiv distribution licence). One figure cited as a caution, not used in the balance |
| 13 | Python package [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, table `rho_data_CRC_inorg_l_const`: 0.000114 m³/mol for GeCl₄, credited there to the CRC Handbook | One value | MIT licence for the package |
| 14 | [40 CFR Part 421, Subpart P](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-N/part-421/subpart-P), § 421.182 | Limits for the germanium streams | US government work |
| 15 | CIAAW, [abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm) | Ge, O, Cl, H, As | No open licence assumed. Facts only |

[Ullmann's, Germanium and Germanium Compounds](https://doi.org/10.1002/14356007.a12_351) and the Kirk-Othmer article of the same name are discovery pointers from the issue. Neither was opened and no value comes from them.
