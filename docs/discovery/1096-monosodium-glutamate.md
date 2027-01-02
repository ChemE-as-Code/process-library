---
stage: design-brief/v1
issue: 1096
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
    document: 1096-monosodium-glutamate.md
    issue: 1096
    author: claude
  sha256: 096ff83df171819a088de4bee757fc811e9e164309f7454bfaa6a2c5bc62fc1e
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Functional unit is 1,000 kg of dried crystals and the reference capacity is 100,000
          t/a (ASSUMED), placed inside the Union producer's 61,600-100,320 t/a band and far below the
          1.33 Mt/a of the largest Chinese group; fermenter volume per tonne is OPEN.
      feeds:
        state: present
        evidence: 'Per tonne of product: 1,318 kg dry glucose (plus 879 kg of syrup water at an ASSUMED
          60 wt%), 220.9 kg ammonia, 329 kg sulfuric acid, 239.5 kg caustic soda, 4,201 kg process water,
          342.3 kg oxygen, 5,357 kg steam and 432 kWh, each traced to a row of the surveyed plant''s inventory.'
      product_grade_state:
        state: present
        evidence: 'Crystalline monosodium L-glutamate monohydrate to E 621: assay 99.0-101.0 % anhydrous,
          loss on drying at most 0.5 %, pH 6.7-7.2, chloride and pyrrolidone carboxylic acid at most 0.2
          % each, specific rotation +24.8 to +25.3 degrees, which excludes a racemic synthetic product;
          crystal size and bulk density are OPEN.'
      route:
        state: present
        evidence: Six routes are screened and submerged aerobic fermentation with isoelectric recovery
          is selected, with variant A (concentrate then continuous isoelectric crystallisation at pH 3.22,
          88-90 % extraction) chosen over variant B (plus ion exchange, 94-95 % but 120 kg ammonia and
          850 kg acid per tonne of acid) for reagent and effluent load.
      boundary:
        state: present
        evidence: In/Inside/Leaving separately/Outside paragraph names three separate outlets as the issue
          requires (MSG crystals, ammonium sulfate, tail liquid, plus the refining purge) and puts the
          tail-liquid fertiliser line deliberately outside, with its 2.27 t, 0.512 t steam, 0.219 t coal
          and 95 kWh quoted so a later allocation has the numbers.
      assumptions:
        state: present
        evidence: 'ASSUMED and labelled as load-bearing: cell mass 113 kg dry on the CH1.8O0.5N0.2 formula,
          from which carbon dioxide, oxygen, residual ammonium and the acid excess all follow; 60 wt%
          syrup; 95 % refining yield; the ammonium sulfate dry, glutamate-free and fully recovered; broth
          density 1.05 kg/L.'
      comparison:
        state: present
        evidence: The plant's 0.704 g/g sugar conversion is compared with the 0.8167 g/g maximum (86.2
          %) and with an independent CC BY paper's 69-71 g/100 g industrial range (84-87 % of theory);
          the derived refining yield, the sodium and sulfur checks and the l-lysine-1 entry are each set
          against a named reference quantity.
      target:
        state: present
        evidence: 'Next deliverable is named: a block flow diagram with this balance split per unit, carrying
          water, glutamate, sodium, nitrogen and sulfur, with the mother-liquor loop and purge drawn,
          conditional on open points 1, 3 and 4.'
    consistency:
      confirmed: true
      evidence: 'Recomputed the chain and it closes: 147.129/187.126 = 786.3 kg of glutamic acid per tonne
        of product; x0.928 converts every fermentation row (glucose 1,318, ammonia 220.9, caustic 20.5
        kg, 191 kWh, 1,745 kg steam). The fermentation balance closes on C, H and O independently at the
        assumed 113 kg of cells (C 43.888 kmol in and out, H 126.7, O 65.3), giving CO2 342.0, oxygen
        342.3 and water 400.3 kg, and the nitrogen account leaves 5.745 kmol of ammonium, i.e. 379.5 kg
        of ammonium sulfate against a 443 kg ceiling from the acid. 786.3/928 = 84.7 %, which with 88-90
        % extraction gives the stated 94-96 % refining yield; the reference 95 % splits the loss into
        100.4 kg to the tail liquid and 41.4 kg to the purge (52.6 kg as monohydrate, 126 kg of liquor
        at 41.7 wt%). The overall account sums to 7,529.0 kg in and 4,311.2 kg out, leaving the published
        3,217.8 kg open residual; the crystalliser cases (1,505 and 2,383 kg evaporated, 3.40 and 5.38
        GJ) and the 19.3 % single-pass yield from 47 to 41.7 wt% all reproduce, as does the 1,145 Nm3
        of air that refutes the inventory''s air line. Two things to name: the brief''s own sodium check,
        where neutralising all 827.6 kg of glutamic acid entering refining needs 225.0 kg of caustic against
        the inventory''s 219 kg, so 0.15 kmol of sodium in the purge has no source (2.7 %, flagged OPEN
        by the brief); and the cell formula CH1.8O0.5N0.2 is attributed to l-lysine-1 D-002, which actually
        covers capacity, boundary and the 60 wt% syrup - the formula sits in that file''s SRC-2 row. Neither
        changes an item, so the eight agree.'
    sources:
      confirmed: false
      evidence: 'Source 2 confirmed line by line: every Table 1 row used (glucose 1.42 t, water, 206 kWh,
        1.88 t steam, 238 kg ammonia, 22.1 kg caustic, broth 0.928 t, 2.54 t water, 146 kWh, 3.10 t steam,
        329 kg acid, 219 kg caustic, tail liquid 2.27 t with its steam, coal, electricity, CO2 and VOC),
        the route variants with 78-80%, 94-95%, 88-90%, 120 kg ammonia, 850 kg acid, pH 3.22 and 500-600
        C, the 2019 survey basis, the preprint status and CC BY 4.0. Sources 5, 10, 13 and 14 confirmed.
        Unreachable: source 1 (only metadata returned) for every E 621 limit, source 3 (no content) for
        the capacities, source 4 (403) for the named plant and fermenter ratings, and sources 6, 7, 8,
        9 and 12 (host rate limit) for the crystal habits, the 41.7 wt% solubility and the 45-50% working
        range.'
    open:
    - The product definition rests entirely on a specification text that returned no content, and the
      refining crystalliser and its purge rest on patents that could not be read, so the E 621 limits,
      the 41.7 wt% saturation and the 47 wt% feed are unverified; readable copies of the specification
      and of one crystallisation source are needed.
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - The unit-by-unit split of steam and electricity is the brief's own first open point and is the gap
      that keeps the entry at P2; it is measurement work for a later phase.
    - Aeration, oxygen transfer, agitator power and fermenter cooling have no plant-scale source and belong
      to a later energy balance, as with l-lysine-1 D-009.
    - A measured cell yield and the ammonium and free acidity of the acidified broth would replace the
      assumed 113 kg of cells on which CO2, oxygen, ammonium sulfate and the acid excess all depend.
---
# Monosodium glutamate (crystalline E 621 monohydrate from a carbohydrate ferment)

**Unreviewed discovery brief for [#1096](https://github.com/ChemE-as-Code/process-library/issues/1096) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P2. No process ID is reserved. Calculation maturity: **not assessed**. Review status: unreviewed.

**Recommendation: model crystalline monosodium L-glutamate monohydrate meeting E 621 [1], made by submerged aerobic fermentation of a purchased glucose syrup, concentration of the broth, continuous isoelectric crystallisation of glutamic acid with sulfuric acid, neutralisation with caustic soda, carbon decolourisation, evaporative crystallisation of the monohydrate with a mother-liquor loop and purge, centrifugation and drying.** The functional unit is **1,000 kg of dried crystals**. The refining mother-liquor purge, the desalted spent broth ("tail liquid") and the recovered ammonium sulfate leave as three separate streams, as the issue requires.

**Main results** (per 1,000 kg of product; plant figures from one surveyed Chinese producer [2, Table 1, Scenario 1], our arithmetic marked *calculated*):

- **Glucose: 1,318 kg** (dry basis), i.e. 0.704 g of glutamic acid per g of glucose, **86.2 %** of the carbon maximum (*calculated*).
- **Glutamic acid made in the fermenter: 928 kg**, against 786.3 kg in the crystal: **84.7 %** of fermented acid reaches the product (*calculated*). With the route's stated extraction yield of 88–90 % [2, §2.2] that implies a **refining yield of 94–96 %** (*calculated*) — a figure no source states directly.
- **Sulfuric acid 329 kg, caustic soda 239 kg, ammonia 221 kg** [2, Table 1]. The 219 kg of caustic used in extraction and refining is **2.5 % above** the sodium the product needs, but 2.7 % short once the refining purge is counted. The acid is **about 17 % more** than the ammonium left in the broth would take up, a surplus in the direction that acidifying to pH 3.22 requires. These are *calculated* checks below; the acid surplus rests on an **ASSUMED** cell mass.
- **Ammonium sulfate: 379 kg** *calculated* from the ammonium available after fermentation, as a stream of its own. It is recovered before the 2,270 kg of tail liquid [2, §2.3 and Table 1] and is not part of that mass. **443 kg is the upper bound** if all the sulfuric acid became ammonium sulfate; there is not enough ammonium for that.
- **Glutamic acid not in the product: 142 kg, counted once** (*calculated*): 100 kg lost in extraction, booked to the tail liquid, and 41 kg in the refining purge, at the 95 % refining yield of the reference case. The parts add to 141 kg only because of rounding.
- **Steam 5.36 t, electricity 432 kWh, water intake 4.20 t** per tonne of product [2, Table 1, *calculated* chaining]. The steam and electricity include 0.51 t and 95 kWh for the tail-liquid line, which is outside the boundary.
- **Evaporation is the biggest unknown.** The inventory leaves **3.22 t** per tonne unaccounted (*calculated* by difference), nearly all water. That covers the 1.5–2.4 t illustrated below for the refining crystalliser, but no source splits it between that crystalliser, the broth and tail-liquid concentrators and the dryer.

Numbers in brackets point to the [source register](#source-register), which states each source's reuse terms. **ASSUMED** marks our own choice, *calculated* our arithmetic on cited values, **OPEN** a missing number. Tonnes are metric. US patents are cited by printed column and line.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Identity | Monosodium L-glutamate monohydrate, C5H8NNaO4·H2O, molecular weight 187,13 | [1, E 621] |
| Assay | 99,0–101,0 % on the anhydrous basis | [1, E 621] |
| Loss on drying | Not more than 0,5 % (98 °C, 5 h) | [1, E 621] |
| pH | 6,7–7,2 in a 5 % solution | [1, E 621] |
| Chloride, pyrrolidone carboxylic acid | Each not more than 0,2 % | [1, E 621] |
| Lead | Not more than 1 mg/kg | [1, E 621] |
| Specific rotation | [α]D20 between +24,8° and +25,3° | [1, E 621]. It excludes a racemic synthetic product |
| Design assay | 100 % of the monohydrate, free moisture ignored | **ASSUMED**, inside the band |
| Crystal size and bulk density | **OPEN** | The specification sets none |

**Glutamate basis.** 1,000 kg of the monohydrate carries **786.3 kg of glutamic acid** (*calculated*: 147,129/187,126, molar masses from [11]). The mass of saleable glutamate and the mass of product are therefore interchangeable through that one factor, and every yield below is stated on glutamic acid so that the recovery losses are visible.

**Neighbouring grades not modelled:** monopotassium glutamate (E 622) and glutamic acid itself (E 620), both specified in the same annex [1]; feed- or technical-grade glutamate, whose existence and refining depth are **OPEN**.

## Routes and demonstrated scale

| Route | Open evidence and scale | Decision |
| --- | --- | --- |
| **Aerobic fermentation of a sugar, isoelectric recovery, neutralisation to the sodium salt** | Commercial worldwide. World output 4.7 Mt in 2018, China about 76 % of capacity [2, §1]. One Chinese producer's capacity rose to 1,330,000 t/a in 2019 at 80 % utilisation [3, recital 149]; Indonesian capacity about 240 kt/a against about 200 kt produced in July 2018–June 2019 [3, recital 158]; the single Union producer sat in a capacity band of 61,600–100,320 t/a [3, Table 7]. The Eddyville (Iowa) plant of Ajinomoto Health and Nutrition North America runs three seed and three main fermenters, the main ones rated **230,000 L** each, with a soda-ash silo, a sodium carbonate slurry tank, an activated-carbon tank and silo, MSG separators, dryers, coolers and a fluidised-bed dryer [4, equipment list pp. 4–5 and emission units pp. 18, 22, 47] | **Selected** |
| Variant A — concentrate the broth, then **continuous isoelectric crystallisation** | The route of the surveyed plant: multi-effect evaporation, sulfuric acid to pH 3,22, continuous crystallisation, centrifugation, then a crystal-conversion wash that costs 3–4 % of the acid; total extraction 88–90 % [2, §2.2] | **Selected as the base case.** It uses no liquid ammonia in extraction, 53 % less sulfuric acid than variant B and gives 90 % less high-ammonium waste water [2, §2.2] |
| Variant B — isoelectric crystallisation **plus ion exchange** | Isoelectric step alone recovers 78–80 %, the resin raises the total to 94–95 %, at 120 kg of liquid ammonia and 850 kg of sulfuric acid per tonne of glutamic acid [2, §2.2] | Documented alternative; better yield, much heavier reagent and effluent load |
| Protein hydrolysis (wheat gluten, soya) | The producer's own account: the first product was made by hydrolysing wheat gluten, then soya protein from the 1930s, with fermentation taking over in the 1960s [5] | Not selected: historical, different feed and boundary |
| Chemical synthesis | No open quantitative source read | Not selected: it gives the racemate, which the optical rotation limit of E 621 excludes [1] |
| Direct recovery of the sodium salt by anion exchange from broth | A patent chain ending in crystallised MSG, with a bleed of mother liquor required to remove impurities [6, col. 4 l. 25–45] | Not selected; patent scale only |

**Carbohydrate feed.** The producer describes fermentation of sugar cane, sugar beet, cassava or maize [5]; the surveyed plant uses maize starch hydrolysed to glucose [2, §2]. **Glucose syrup from starch is the selected feed** and its manufacture stays outside the boundary (brief [729](729-glucose-syrup-dextrose.md)).

**Reference capacity: 100,000 t/a, ASSUMED.** It is inside the Union producer's band [3, Table 7] and far below the 1.33 Mt/a of the largest Chinese group [3, recital 149]. Fermenter volume per tonne is **OPEN** here; the three 230 m3 main fermenters of the US plant [4, p. 18] are the only sourced vessel size.

**Deployment evidence** is therefore a named plant with a public equipment list [4] and published capacities of three producing regions [3]. Neither source gives an output tonnage for a single named plant: that stays **OPEN**.

## Boundary

**In:** glucose syrup, ammonia, sulfuric acid, caustic soda (soda ash is used at the US plant instead [4, p. 4]), nutrients and corn steep liquor, antifoam, activated carbon, flocculant, hydrochloric acid, process water, steam, electricity, air.
**Inside:** medium make-up and sterilisation, seed train, aerobic fermentation, broth concentration, isoelectric crystallisation and the crystal-conversion wash, centrifugation, neutralisation, carbon decolourisation and filtration, evaporative crystallisation of the monohydrate with its mother-liquor loop and purge, centrifugation, drying, cooling and screening; cell recovery, and the concentration and desalting of the spent broth that separate the ammonium sulfate from the tail liquid [2, §2.2]. The energy of this last step is **ASSUMED** to be in the inventory's extraction and refining rows, because the tail-liquid stage starts from the liquid after it.
**Leaving, separately:** MSG crystals; **ammonium sulfate**; **tail liquid** (the mother liquor of the glutamic acid step with its washes, after cells and ammonium sulfate are taken out); **refining purge** (mother liquor bled from the MSG crystalliser); dried cell mass; fermenter off-gas; evaporator condensate; waste water; spent carbon.
**Outside:** maize growing, wet milling and saccharification; manufacture of ammonia, caustic, acid and carbon; utility generation; spray granulation of the tail liquid into fertiliser; waste-water treatment; blending and packaging.

**The tail-liquid fertiliser line is deliberately outside.** In the plant inventory it takes in 2.27 t of tail liquid, 0.512 t of steam, 0.219 t of coal and 95 kWh, and emits 0.409 t of CO2 and 45.7 kg of VOC per tonne of MSG [2, Table 1]. Modelling it inside would make this entry a fertiliser process as much as a seasoning one. It is named here so that a later allocation decision under [`docs/system-model.md`](../system-model.md) has the numbers.

## Process chain and the conditions each step is sourced at

| Step | What happens | Sourced conditions |
| --- | --- | --- |
| 1 Fermentation | Aerobic, ammonia as nitrogen source and pH control | Temperature-sensitive strains raised the titre from 120 to 210 g/L and the sugar conversion from 55 to 69 % against biotin-suboptimal strains [2, §2.1]. An industrial glutamate strain reached 172.7 g/L in a 5 L fed-batch run in 30 h, pH 7.0 on ammonia, 32 °C rising to 38.5 °C, dissolved oxygen 20–50 % [10, §2.6 and §3]. Industrial yield is 69–71 g of glutamic acid per 100 g of glucose, against a theoretical 81.7 g per 100 g [10, §1]. Both are mass yields on glucose, so industry reaches 84–87 % of the theoretical yield (*calculated*); the source does not state the basis, but 81.7 % is the mass yield of the reaction in the [checks](#checks-against-the-sources). The 55 and 69 % of [2] are read on the same basis, **ASSUMED** |
| 2 Concentration | Multi-effect evaporation before acidification | [2, §2.2]. A patent concentrates broth to 70 g/L and states that above 60 g/L is needed for good recovery [7, col. 2 l. 59–60; col. 3 l. 5–6] |
| 3 Isoelectric crystallisation | Sulfuric acid to the isoelectric pH, continuous | pH 3,22 [2, §2.2]. A patent route holds pH 4,5 at ambient until seed appears, heats to about 50 °C, drops to pH 3,2 and cools to 20 °C [7, col. 3 l. 2–16] |
| 4 Crystal conversion and wash | Releases colour and impurities trapped in the crystal | Costs 3–4 % of the glutamic acid [2, §2.2] |
| 5 Neutralisation | Caustic soda (or soda ash) to the monosodium salt | pH 6,7–7,2 is the product limit [1]; the US plant has a soda-ash silo and a sodium carbonate slurry tank [4, p. 4] |
| 6 Decolourisation | Activated carbon, then filtration | Carbon tank and silo at the US plant [4, pp. 4–5]; quantity **OPEN** (the inventory gives no carbon line [2, Table 1]) |
| 7 Crystallisation of the monohydrate | Evaporative, with mother liquor recycled and bled | A saturated solution holds 41,7 g of MSG per 100 g of solution at 20 °C [8, p. 3 left column, the comparison table printed between line markers 15 and 25]; 45–50 %, preferably about 47 %, is used for isothermal crystallisation at room temperature, and more at higher temperature [9, col. 3 l. 12–17]. A bleed of mother liquor is required to remove impurities [6, col. 4 l. 25–45] |
| 8 Centrifuge, dry, cool, screen | Separators, dryers and coolers | [4, pp. 4–5]. Dryer type, air flow and temperature **OPEN** |

**Crystal form matters twice.** Glutamic acid crystallises in two habits, and the flat β plates that industrial processing commonly gives pack on the filter, break in the centrifuge and trap impurities [7, col. 1 l. 55 – col. 2 l. 10]. Any model of step 3 that assumes a clean solid–liquid split is assuming the crystal habit as well.

## Material balance per 1,000 kg of product

### Inputs taken from the plant inventory

[2, Table 1, Scenario 1] reports each stage per tonne of that stage's own product and states 0,928 t of "fermentation broth" per tonne of MSG; read as glutamic acid leaving the fermenter, the chain is self-consistent (the glucose row then reproduces the conversion claimed in the text, see the checks). Fermentation-stage rows are converted to the product basis by ×0,928 (*calculated*).

| Line | Source value | Per 1,000 kg of MSG |
| --- | --- | ---: |
| Glutamic acid from the fermenter | 0,928 t/t MSG [2, Table 1] | 928 kg |
| Glucose | 1,42 t/t glutamic acid [2, Table 1] | 1,318 kg |
| Ammonia | 238 kg/t glutamic acid [2, Table 1] | 220,9 kg |
| Caustic soda, fermentation | 22,1 kg/t glutamic acid [2, Table 1] | 20,5 kg |
| Caustic soda, extraction and refining | 219 kg/t MSG [2, Table 1] | 219 kg |
| Sulfuric acid | 329 kg/t MSG [2, Table 1] | 329 kg |
| Water intake | 1,79 t/t glutamic acid + 2,54 t/t MSG [2, Table 1] | 4,201 kg |
| Steam | 1,88 t/t glutamic acid + 3,10 t/t MSG + 0,512 t/t for the tail liquid [2, Table 1] | 5,357 kg |
| Electricity | 206 kWh/t glutamic acid + 146 kWh/t MSG + 95 kWh/t MSG for the tail liquid [2, Table 1] | 191 + 146 + 95 = 432 kWh |
| Tail liquid to the fertiliser line, after ammonium sulfate and cells are extracted [2, §2.3] | 2.27 t/t MSG [2, Table 1] | 2,270 kg |
| Waste water | 0,087 m3/t glutamic acid; the extraction and refining row is 0 [2, Table 1] | 81 kg |
| Polyethylene, hydrochloric acid, flocculant | 11,7 / 1,28 / 0,709 kg/t MSG [2, Table 1] | as stated |

### Fermentation, closed on the elements

**ASSUMED:** cell composition CH1.8O0.5N0.2 (the formula `l-lysine-1` uses, D-002); glutamate and ammonia counted as neutral species in the broth; nutrients other than glucose and ammonia ignored; no stripping of ammonia.

**The cell mass, 113 kg dry, is ASSUMED.** No source read here measures it. At 11,4 wt% N it holds 0,916 kmol of nitrogen. All nitrogen below is counted **at the fermenter outlet**, where 6,307 kmol of glutamate leaves, not on the 5,344 kmol that reaches the product:

| Nitrogen at the fermenter outlet (*calculated*) | kmol N |
| --- | ---: |
| Ammonia fed | 12.968 |
| Glutamic acid, 928 kg | −6.307 |
| Cells, 112.8 kg (**ASSUMED**) | −0.916 |
| **Ammonium left in the broth, by difference** | **5.745** |

**The acid cannot fix the cell mass.** Requiring it to neutralise the ammonium exactly (6,709 kmol) would leave −0,05 kmol for the cells, i.e. no cells at all. **The charge balance supports the assumption:** at the fermentation pH of about 7 each glutamate carries one net negative charge, and 5,745 kmol of ammonium plus 0,513 kmol of sodium from the fermentation caustic is 6,258 kmol of positive charge against 6,307 kmol of glutamate, within 1 %. Closing it exactly would give 107 kg of cells (*calculated*). Phosphate, chloride, by-product acids and dissolved CO2 are ignored in it, so it is a plausibility check, not a measurement.

**The carbon dioxide, oxygen, water of reaction and residual ammonium below all follow from the assumed cell mass** and are no better known than it is. Each 10 kg less of cells raises carbon dioxide by about 18 kg, oxygen by about 14 kg and water by about 4 kg (*calculated*); at 107 kg of cells they are 353, 351 and 403 kg. At 113 kg the carbon dioxide is 23 % above the 278 kg of the ideal reaction, the direction a growing, respiring culture must show, but that is a consequence of the assumption and does not test it.

| kg per 1,000 kg of product | In | Out |
| --- | ---: | ---: |
| Glucose | 1,317.8 | |
| Ammonia | 220.9 | |
| Oxygen (by difference, follows from the cell mass) | 342.3 | |
| Glutamic acid | | 928.0 |
| Cell mass, dry (**ASSUMED**) | | 112.8 |
| Carbon dioxide (follows from the cell mass) | | 342.0 |
| Ammonia left as ammonium in the broth (by difference) | | 97.8 |
| Water of reaction (follows from the cell mass) | | 400.3 |
| **Total** | **1,880.9** | **1,880.9** |

**It closes by construction:** the cells are assumed, and carbon dioxide, ammonium, water and oxygen are each solved from one element, so the residual is zero by arithmetic. The oxygen it gives, 342 kg, is 1,13 times the 303 kg the ideal reaction needs (*calculated*) — a consequence of the assumed cell mass, not a measurement. Oxygen *transfer*, agitator power and fermenter cooling are **OPEN**: the inventory's "compressed air, 1,51 m3 per tonne of glutamic acid" [2, Table 1] cannot be an aeration rate: 342 kg of oxygen is about 1,100 Nm3 of air even at complete utilisation (*calculated*, dry air at 20,95 mol% oxygen), three orders of magnitude above that line, and real aeration is several times the stoichiometric figure again. It is not used here.

### Broth strength, and the water the inventory does not show

Water in (process water 1,661 kg + water of reaction 400 kg) with the glucose and ammonia gives a broth of about 3,200 kg carrying 928 kg of acid, i.e. 290 g/kg — well above the 210 g/L the route claims [2, §2.1]. **The gap is the syrup water**, which the inventory's glucose line (dry) does not carry:

| Syrup strength (**ASSUMED**) | Water it brings, kg | Broth, kg | Titre, g/kg | at ρ = 1,05 kg/L, g/L |
| --- | ---: | ---: | ---: | ---: |
| 55 wt% | 1,078 | 4,278 | 217 | 228 |
| **60 wt% (reference)** | **879** | **4,078** | **228** | **239** |
| 70 wt% | 565 | 3,765 | 246 | 259 |

At 60 wt% — the strength `l-lysine-1` assumes for the same organism — the implied titre is within 14 % of the 210 g/L claimed [2, §2.1], which is as close as an inventory without a syrup line can get. The density is **ASSUMED**; a measured broth density would settle it.

### Where the glutamic acid goes: three separate outlets

The source gives the order: the acid crystals are centrifuged off, the remaining liquid is concentrated and desalted [2, §2.2], and what is sprayed into fertiliser is the liquid left **after** glutamic acid, ammonium sulfate and bacterial protein have been extracted [2, §2.3]. The 2,270 kg of the tail-liquid row [2, Table 1] is therefore read as free of the recovered salt and the cells. The inventory gives neither its composition nor a refining purge.

The reference case takes one refining yield, **95 %** (**ASSUMED**, the middle of the derived 94–96 %). It fixes the extraction yield, so each kilogram lost has one place (*calculated*):

| Glutamic acid, kg per 1,000 kg of product | Extraction 88 % | **Reference: refining 95 %** | Extraction 90 % |
| --- | ---: | ---: | ---: |
| Extraction yield, including the crystal-conversion loss | 88.0 % | **89.2 %** | 90.0 % |
| Refining yield | 96.3 % | **95.0 %** | 94.1 % |
| From the fermenter | 928.0 | **928.0** | 928.0 |
| Lost in extraction → **tail liquid** | 111.4 | **100.4** | 92.8 |
| Lost in refining → **refining purge** | 30.4 | **41.4** | 48.9 |
| In the crystals | 786.3 | **786.3** | 786.3 |
| Carried by the **ammonium sulfate** | 0 | **0** | 0 |
| The refining loss as MSG monohydrate | 38.6 | **52.6** | 62.2 |
| Purge liquor at 41.7 wt% [8] | 92.7 | **126.2** | 149.3 |

**ASSUMED:** the ammonium sulfate is dry, free of glutamate and completely recovered; the crystal-conversion loss of 3–4 % is already inside the 88–90 % total [2, §2.2] and joins the tail liquid; all refining loss is in the purge as unchanged glutamate. Salt left in the tail liquid would lower the ammonium sulfate stream by the same amount. If the plant returns the purge to the spent broth, its 126 kg may already be inside the 2,270 kg and must not be added again; the total glutamate loss stays 142 kg.

### Overall account, with the evaporated water by difference

| kg per 1,000 kg of product | In | Out |
| --- | ---: | ---: |
| Glucose, dry | 1,317.8 | |
| Water in the syrup (60 wt%, **ASSUMED**) | 878.5 | |
| Process water | 4,201.1 | |
| Ammonia | 220.9 | |
| Oxygen from air (follows from the **ASSUMED** cell mass) | 342.3 | |
| Sulfuric acid | 329.0 | |
| Caustic soda | 239.5 | |
| MSG crystals | | 1,000.0 |
| Cell mass, dry (**ASSUMED**) | | 112.8 |
| Carbon dioxide (follows from the cell mass) | | 342.0 |
| **Ammonium sulfate**, recovered, dry | | 379.5 |
| **Tail liquid**: glutamic acid lost in extraction | | 100.4 |
| Tail liquid: sodium sulfate, from the fermentation caustic | | 36.4 |
| Tail liquid: free acidity, as H2SO4 | | 22.2 |
| Tail liquid: water and other organics, by difference to 2,270 kg | | 2,111.0 |
| **Refining purge**: MSG monohydrate (41.4 kg as glutamic acid) | | 52.6 |
| Refining purge: water, impurities not counted | | 73.6 |
| Process waste water | | 80.7 |
| **Totals** | **7,529.0** | **4,311.2** |
| **Residual: evaporated water, condensate, off-gas moisture and washes** | | **3,217.8** |

The residual is **published as an open residual**, not distributed: no source read here splits the evaporation between the broth concentrator, the tail-liquid concentrator, the crystalliser and the dryer. Nitrogen in the air, the nutrients, the flocculant and the carbon are not in the table.

**Nitrogen across the whole plant** (*calculated*): 12.968 kmol enters as ammonia; 5.344 leaves in the product, 0.682 in the tail liquid as glutamic acid, 0.281 in the refining purge, 0.916 in the cells and 5.745 in the ammonium sulfate. The ammonium is the by-difference line, so this closes by construction. The lost glutamic acid is counted as unchanged; the crystal-conversion losses may leave in another form.

### Checks against the sources

- **Sugar conversion.** 928 kg of acid from 1,318 kg of glucose is 0.704 g/g, **86.2 % of the 0.8167 g/g maximum** (*calculated* from C6H12O6 + NH3 + 1.5 O2 → C5H9NO4 + CO2 + 3 H2O). Compared as mass yields on glucose, the inventory's 70.4 % is 1.4 percentage points above the 69 % conversion the route claims [2, §2.1] and inside the 69–71 % that an independent CC BY paper gives for industry [10, §1]. The 86.2 % is a different quantity, a fraction of the theoretical yield, and compares with 84–87 % for that industrial range.
- **Sodium.** The product needs 213.7 kg of caustic soda (*calculated*, 5.344 kmol of Na). The plant uses 219 kg in extraction and refining, **2.5 % more** [2, Table 1]. **That leaves too little for the purge.** Neutralising all 827.6 kg of glutamic acid that enters refining in the reference case takes 225.0 kg, 6.0 kg (2.7 %) more than the row; the shortfall is 1.4 % at 88 % extraction and 3.5 % at 90 % (*calculated*). The overall account books the purge as the full sodium salt, so 0.15 kmol of sodium there has no source. Rounding, a purge that is not fully neutralised, or refining losses returned to extraction could each explain it: **OPEN**.
- **Acid against ammonium.** 329 kg of sulfuric acid is 3,354 kmol, able to neutralise 6,709 kmol of ammonium. The broth holds 5,745 kmol, so the acid is **about 17 % in excess** (0,964 kmol of acidity, *calculated*). An excess is what the step needs: the acid must turn the glutamate anion into the free acid and take the broth down to pH 3,22, not just pair with the ammonium. Sodium from the fermentation caustic takes up 0,513 kmol of the surplus and about 0,45 kmol is left as acidity. How the broth's buffers share that is **OPEN**. **Sensitivity:** if the cells hold *less* nitrogen than assumed, more ammonium stays in the broth and the excess shrinks, to about 1 % with no cells at all; if they hold *more*, it grows. In neither direction does the acid fall short of the ammonium.
- **Glutamic acid in the extraction mother liquor.** At pH 3.2 and 25 °C glutamic acid dissolves to 0.864 g per 100 g of water in clean solution but to **1.5–3.0 g per 100 g of mother liquor** in an acidified broth [12, col. 1 l. 33–38]. Of the 100 kg lost in extraction, 28–37 kg is the crystal-conversion loss (3–4 % of 928 kg), which leaves 63–73 kg dissolved in **2.1–4.8 t of mother liquor** (*calculated*). The 2.27 t of tail liquid [2, Table 1] lies in that range but is measured after concentration and desalting, so this shows only that the split is possible; it does not test it.
- **Sulfur.** 107.6 kg of sulfur enters as acid and leaves in two streams: 92.1 kg in the 379 kg of ammonium sulfate and 15.5 kg in the tail liquid, as sodium sulfate and free acidity (*calculated*). The sulfur bound to ammonium would be the whole 107.6 kg only at the 443 kg upper bound. The small sulfur content of the cells and nutrients is not counted. The sampled residue of an MSG plant analysed only 190–210 mg/L of sulfate [13, Methods]. Another paper says ammonium sulfate is removed before such a stream leaves [14, Materials and methods], which supports counting the salt as a separate product. It does not explain the whole difference: the 15.5 kg of sulfur left here is still about 20 g of sulfate per kg of tail liquid (*calculated*), some hundred times the sample. The sample is therefore not taken as the composition of this tail liquid, which stays **OPEN**.

### The refining crystalliser and its loop

A solution saturated at 41,7 wt% at 20 °C [8] cannot give much per pass: from the 47 wt% feed the patent recommends [9, col. 3 l. 12–17], a single isothermal pass yields **19,3 %** of the dissolved salt (*calculated*). Industrial crystallisation therefore evaporates while it crystallises and recycles the mother liquor, with a bleed for impurities [6, col. 4 l. 25–45]. Taking the 95 % refining yield of the reference case as the loop's overall recovery, which gives the same purge as the glutamate table above:

| Case | MSG entering the loop, kg | Purge liquor at 41,7 wt%, kg | Water evaporated, kg | Illustrative heat, GJ |
| --- | ---: | ---: | ---: | ---: |
| Feed 30 wt% (**ASSUMED**), refining 95 % | 1,053 | 126 | 2,383 | 5.38 |
| **Feed 40 wt% (ASSUMED), refining 95 %** | **1,053** | **126** | **1,505** | **3.40** |

The heat column is **illustrative only**: it is the evaporation enthalpy at 101,325 kPa, 2 256,5 kJ/kg (*calculated* with `chemicals` 1.5.2, IAPWS-95 [11]), with no feed heating, no boiling-point rise, no multiple effect and no losses, and it is not a minimum duty. **Both cases fit inside the 3,218 kg the overall account leaves unaccounted**, so the account does not choose between them: 40 wt% leaves about 1.7 t for concentrating the broth and the tail liquid, drying and other losses, 30 wt% about 0.8 t (*calculated*). The inventory reports no waste water from extraction and refining [2, Table 1] and does not say where the condensate goes. The feed concentration to the crystalliser stays **OPEN**.

## Energy

| Demand | Per 1,000 kg of product | Basis |
| --- | --- | --- |
| Steam, fermentation stage | 1,745 kg | 1,88 t/t glutamic acid [2, Table 1] |
| Steam, extraction and refining | 3,100 kg | [2, Table 1] |
| Steam, tail-liquid line (outside the boundary) | 512 kg | [2, Table 1] |
| Electricity, fermentation stage | 191 kWh | 206 kWh/t glutamic acid × 0,928 [2, Table 1] |
| Electricity, extraction and refining | 146 kWh | [2, Table 1] |
| Electricity, tail-liquid line (outside the boundary) | 95 kWh | [2, Table 1]. The three rows sum to 432 kWh |
| Coal, tail-liquid line (outside) | 219 kg | [2, Table 1] |
| Aeration and agitation power | **OPEN** | The inventory gives no credible air figure; the US permit gives no ratings [4] |
| Fermenter cooling duty | **OPEN** | No source read gives it |
| Dryer heat and air flow | **OPEN** | |
| Steam pressure, condition and boiler-feed temperature | **OPEN** | Without them these tonnes cannot be converted to boiler heat (see [`docs/system-model.md`](../system-model.md)) |

**The steam is not split by unit**, so the evaporation duties derived above cannot be checked against it. That split is the single most useful number a next source could add.

## Residues, by-products and hazards

| Stream | Per 1,000 kg of product | What is known |
| --- | --- | --- |
| Tail liquid (spent broth after glutamic acid, cells and ammonium sulfate are removed) | 2,270 kg [2, Table 1], with 100 kg of glutamic acid (*calculated*, reference case) | Sprayed and granulated into compound fertiliser with hot gas at 500–600 °C [2, §2.3], the only stage with a VOC emission in the inventory [2, Table 1] |
| Ammonium sulfate, a separate stream | 379 kg dry, not part of the 2,270 kg (*calculated* from the available ammonium; upper bound 443 kg from the acid) | Recovered as a by-product when the spent broth is concentrated and desalted [2, §2.2]; its removal before the residue leaves is confirmed at another plant [14, Materials and methods]. Purity and moisture **OPEN** |
| Cell mass | 113 kg dry (**ASSUMED**) | Recovered as protein on this route [2, §2.2]; destination **OPEN** |
| Refining purge (MSG mother liquor) | 126 kg at 41.7 wt% MSG, with 41 kg of glutamic acid (*calculated*, reference case) | Not part of the 100 kg in the tail liquid. A bleed is required to hold impurities out of the loop [6, col. 4 l. 25–45]; its destination is **OPEN** |
| Process waste water | 81 kg, from fermentation only [2, Table 1] | A residue sampled at a Chinese MSG plant analysed 18–22 g/L COD, 10–11 g/L BOD5, 62–71 g/L total nitrogen, 657–686 mg/L total phosphorus, pH 3,8–4,3 [13, Methods]. A later paper describes the plant's waste water as about 200 g/L COD, about 50 g/L ammonia and pH about 3 [14, Introduction], citing earlier work; the two differ by an order of magnitude and are **not reconciled** — they are samples of different streams of the same plant |
| Fermenter off-gas | 342 kg of CO2 plus spent air (*calculated* from the **ASSUMED** cell mass) | Composition, moisture and volume **OPEN** |
| Spent activated carbon | **OPEN** | No carbon consumption in the inventory |

**Hazards: not assessed.** What the sources do show is that the plant handles concentrated sulfuric acid, caustic soda and ammonia, that the tail-gas line runs at 500–600 °C with a heavy VOC load [2, §2.3], and that fermenters, dryers, separators and conveyors at the US plant are permitted emission points with their own control requirements [4, pp. 18–53]. Dust, ammonia release and hot caustic are the obvious candidates for a later assessment; none of them is evaluated here.

## Links to the library

| Demand or neighbour | Library entry | Fit |
| --- | --- | --- |
| Glucose syrup | [729](729-glucose-syrup-dextrose.md); `glucose-corn-wet-milling` in `lci/open/chemicals-feeds-c1.yaml` today | Boundary feed. The brief's reference syrup is 71 % dry substance; our 60 wt% case would have to be reconciled with it |
| Ammonia | `ammonia-1` | Direct |
| Caustic soda | `chlor-alkali-1` | Direct |
| Soda ash, the alternative base | `soda-ash-1` | The US plant uses it [4, p. 4]; the inventory used here is for caustic |
| Sulfuric acid | `sulfuric-acid-1` | Direct |
| Ammonium sulfate | `ammonium-sulfate-1` | As a by-product, not a feed; allocation **OPEN** |
| Activated carbon | `activated-carbon-1` | Quantity **OPEN** |
| Steam, cooling, waste water | `utility-steam-ng-boiler`, `utility-cooling-tower`, `utility-wwtp`, `anaerobic-wastewater-pretreatment-1` | The high-strength liquors need the anaerobic entry; fit **OPEN** |
| Same organism, same feed | `l-lysine-1` ([#1442](https://github.com/ChemE-as-Code/process-library/issues/1442)) | Shares the fermenter and the cell formula; its recovery train (acidify, evaporate, granulate) has no crystallisation at all, so nothing downstream is shared |
| Class-level brief | [845](845-amino-acids-glutamate.md) | That brief proposed this product as the amino-acid reference case and hands the process to this issue. It works from Chinese government survey and standard documents; this brief works from a published CC BY inventory and from patents, and the two agree on the recovery chain |

## Open points

1. **The split of steam and electricity by unit** — sterilisation, broth concentration, the two crystallisers, the dryer. Everything about the energy of this process hangs on it.
2. **Aeration, oxygen transfer, agitator power and fermenter cooling.** No open source read here gives any of them at plant scale; the same gap is recorded against `l-lysine-1` (D-009).
3. **Concentration of the broth before acidification** and of the solution fed to the MSG crystalliser.
4. **Mother-liquor recycle ratio, purge rate and purge destination** in refining, its sodium (the caustic row is 2.7 % short of the reference case), and the crystallisation yield per pass at plant scale.
5. **Activated carbon consumption and regeneration**, and the decolourisation it must achieve.
6. **Refining yield as a measured figure.** 94–96 % is derived here from two other numbers of the same inventory, not stated anywhere.
7. **A measured cell yield, and the ammonium and free acidity of the acidified broth.** The cell mass is assumed; carbon dioxide, oxygen, ammonium sulfate and the acid excess all move with it.
8. **The two waste-water analyses that differ by an order of magnitude** [13], [14].
9. **An output tonnage for one named plant**, and installed fermenter volume per tonne per year.
10. **Crystal size distribution and dryer conditions**, which no source read here gives.

**Next deliverable: a block flow diagram with the balance above split per unit**, carrying water, glutamate, sodium, nitrogen and sulfur, with the mother-liquor loop and its purge drawn. Points 1, 3 and 4 have to be settled first; without them the evaporation duty — the largest energy item — stays an illustration.

## Priority recommendation

**Keep P2.** The route is commercial, the product has a published specification, and an inventory from a working plant can be chained to an element balance that closes around one assumed cell mass, with sugar-conversion and sodium checks that agree to within a few percent — this is unusually well-sourced ground for a fermentation entry. What blocks a process folder is not the chemistry but the unit-by-unit energy split, which is the same gap that keeps `l-lysine-1` without an LCI. Raise it to P1 only if that split is found.

## Source register

Read on 30 December 2026. Only facts were taken and restated in our own words and units. No text, table or figure from any source is reproduced.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Commission Regulation (EU) No 231/2012 laying down specifications for food additives, Annex, entry **E 621**, consolidated text [02012R0231-20260509](http://publications.europa.eu/resource/celex/02012R0231-20260509) | Identity and every product limit | EUR-Lex, reuse under Decision 2011/833/EU with the source acknowledged |
| 2 | Yu, F., Guan, D., Zhang, Z., Zhao, L., Zang, L. (2021) **Assessment of Life Cycle Environmental Benefits in Monosodium Glutamate Production in China**, Research Square preprint, [doi:10.21203/rs.3.rs-312595/v1](https://doi.org/10.21203/rs.3.rs-312595/v1). Read at §1 (world output), §2.1–2.3 (the three cleaner-production measures and their performance), §3.1–3.2 (functional unit, boundary, data origin) and Table 1 (the full inventory, Scenario 1) | Every plant input and output figure in this brief | **CC BY 4.0** (stated on the cover page). **Not peer reviewed**, and its inventory is one surveyed producer in 2019. Its *impact* results rest on licensed databases (CLCD, ecoinvent) and **no impact result is used here** — only the inventory and the process description |
| 3 | Commission Implementing Regulation (EU) 2021/633 of 14 April 2021, expiry review of the anti-dumping measures on monosodium glutamate from China and Indonesia, [CELEX 32021R0633](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32021R0633). Read at recitals 147–149, 158 and Table 7 | Capacities in China, Indonesia and the Union | As source 1 |
| 4 | Iowa Department of Natural Resources, **Title V operating permit 23-TV-001-M001**, Ajinomoto Health and Nutrition North America, Inc. — AFI, Eddyville, Iowa, issued 15 May 2024, [Iowa DNR](https://www.iowadnr.gov/media/2922/download). Read at the equipment list (pp. 4–5) and the emission-unit pages for the fermenter ratings (pp. 18, 22, 47) and the downstream units (pp. 31–53) | Named plant, vessel ratings, equipment list | US state public record |
| 5 | Ajinomoto Co., **What is AJI-NO-MOTO and how is it made?**, [ajinomoto.com](https://www.ajinomoto.com/msg/what-is-aji-no-moto-and-how-is-it-made), the page linked in the issue | Feedstocks named by the producer and the historical route change | All rights reserved. Qualitative statements only; no number is taken from it |
| 6 | **US 5,907,059 A**, Process for the preparation of monosodium glutamate, 1999. [Google Patents](https://patents.google.com/patent/US5907059A/en), printed patent read | The mother-liquor bleed and its handling (col. 4 l. 25–45) | US patent text, typically free of copyright under USPTO terms; facts and locators only |
| 7 | **US 3,957,864 A**, Process for recovery of l-glutamic acid, 1976. [Google Patents](https://patents.google.com/patent/US3957864A/en), printed patent read | Crystal habits and their filtration behaviour (col. 1 l. 55 – col. 2 l. 10); minimum broth strength (col. 2 l. 59–60); the worked recovery sequence (col. 3 l. 2–16) | As source 6 |
| 8 | **US 2,306,646 A**, Preparation of monosodium glutamate, 1942. [Google Patents](https://patents.google.com/patent/US2306646A/en), printed patent read | Solubility of monosodium glutamate, 41,7 g per 100 g of solution at 20 °C (p. 3, left column, comparison table printed between line markers 15 and 25). The table carries no line markers of its own, so the locator is the printed block, not a line. Whether the figure is on the monohydrate or the anhydrous salt is not stated: **ASSUMED** to be the crystalline salt as weighed | As source 6 |
| 9 | **US 2,834,805 A**, Process for producing monosodium glutamate crystals, 1958. [Google Patents](https://patents.google.com/patent/US2834805A/en), printed patent read | Working concentration for isothermal crystallisation, 45–50 % and preferably about 47 % (col. 3 l. 12–17) | As source 6 |
| 10 | Wei, Y. et al. (2026) **RuBisCO-based CO2 fixation improves glutamate production in *Corynebacterium glutamicum***, *Frontiers in Bioengineering and Biotechnology* **14**, 1783749, [doi:10.3389/fbioe.2026.1783749](https://doi.org/10.3389/fbioe.2026.1783749) (PMC12982323). Read at §1 (industrial mass yield on glucose 69–71 % against 81.7 % theoretical, titres above 200 g/L), §2.6 and §3 (fed-batch conditions and the 172,7 g/L control run) | Independent corroboration of titre and yield; fermenter conditions | **CC BY 4.0** |
| 11 | `chemicals` 1.5.2 (Caleb Bell, MIT licence, [pypi.org/project/chemicals](https://pypi.org/project/chemicals/)): `elements.periodic_table` for every atomic mass, `iapws.iapws95_properties` for the evaporation enthalpy at 101,325 kPa (2 256,5 kJ/kg). The underlying IAPWS R6-95(2018) release and Wagner and Pruß (2002) were not read | Molar masses and the illustrative latent heat | MIT |
| 12 | **US 3,387,028 A**, Recovery of glutamic acid from a fermentation broth containing the same, 1968. [Google Patents](https://patents.google.com/patent/US3387028A/en), printed patent read | Solubility of glutamic acid at pH 3,2 and 25 °C, in clean solution and in an acidified broth (col. 1 l. 33–38) | As source 6 |
| 13 | Jiang, L. et al. (2019) **Filamentous cyanobacteria triples oil production in seawater-based medium supplemented with industrial waste: monosodium glutamate residue**, *Biotechnology for Biofuels* **12**, 53, [doi:10.1186/s13068-019-1391-1](https://doi.org/10.1186/s13068-019-1391-1) (PMC6417114). Read at Materials and methods for the analysis of the residue, which the paper states is what remains after glutamate extraction and cell removal at a named Chinese MSG plant | Composition of one real residue stream | **CC BY 4.0** |
| 14 | Zhou, Y. et al. (2025) **Cultivation strategy optimization and pilot-scale production of *Spirulina subsalsa* grown in seawater and monosodium glutamate wastewater**, *Bioresources and Bioprocessing* **12**, [doi:10.1186/s40643-025-00926-0](https://doi.org/10.1186/s40643-025-00926-0) (PMC12314176). Read at Materials and methods (how the waste water arises, including the removal of ammonium sulfate) and Introduction (the strength figures, which it attributes to earlier work) | The place of the ammonium-sulfate removal in the flowsheet; a second, much stronger waste-water analysis | **CC BY 4.0** |

**Read but not used for any number.** GB 2 095 232 A (recovery of purified monosodium glutamate, with per-pass crystallisation yields and mother-liquor analyses) and JP 4 126 842 B2 (crystallisation of the monohydrate, with a saturation concentration at 336 K): no open licence is established for UK or Japanese patent text, so their figures are left out rather than restated. The Ullmann cross-references recorded on the issue, and the Chinese government survey and standard documents used by brief [845](845-amino-acids-glutamate.md), were used as pointers only; no value from them appears here.

**Library records.** This file. Data under CC BY 4.0.
