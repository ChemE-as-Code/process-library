---
stage: design-brief/v1
issue: 1115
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
  target: absent
acceptance:
  brief:
    document: 1115-recycled-fibre-pulping-deinking.md
    issue: 1115
    author: claude
  sha256: 42ccdf68e13c4087c983e6a8e8d8263373fea7c88294a98696a850fcb5e8ce3d
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets 1,000 kg of air-dry pulp at 90% solids. Evidence of commercial scale proposes
          110,000 t/a over 8,400 h, or 13.1 t/h.
      feeds:
        state: present
        evidence: Product names sorted office paper, EN 643 grades 2.05 and 2.06. The balance gives 1,556
          kg per tonne at 10% moisture, and Chemicals gives dose ranges and midpoints.
      product_grade_state:
        state: present
        evidence: Bleached deinked pulp in bales, washed to low ash, with 5% ash assumed. Brightness,
          dirt and stickies limits are open.
      route:
        state: present
        evidence: Route choice selects three flotation loops with washing for market pulp. Integrated
          tissue, newsprint and undeinked lines are variants or rejected.
      boundary:
        state: present
        evidence: Boundary and steps covers pulper to bale with water clarification, sludge dewatering
          and effluent treatment. Collection, sludge use, landfill operation and the paper machine are
          outside.
      assumptions:
        state: present
        evidence: 'Marked through the text: 90% pulp dryness, 10% paper moisture, 60% reject dryness,
          5% pulp ash, 50% solids to the dryer and the position of fine screening.'
      comparison:
        state: present
        evidence: The check table sets a 35.7% loss and 33.0% sludge against reference-document ranges
          of 32-40% and 28-41%, and against the same mill in 2023.
      target:
        state: absent
        evidence: Header agrees. Open points lists six data gaps and keeps P3. A purchase record is mentioned
          only as a test of the feed figure; no next diagram, balance or model is named.
    consistency:
      confirmed: true
      evidence: Recomputed sludge (802.4 kg) and rejects (63.9 kg) per tonne, the 1,556.2 kg feed, the
        mineral and organic split, water and effluent (4,740 kg), the 2023 check, heat load and every
        sensitivity row. All reproduce. The dry balance closes by construction, as the brief says. Product,
        feed, route and boundary agree.
    sources:
      confirmed: false
      evidence: 'No external source with a claim could be read. [1]: the publication page gives only a
        summary and the archived link returned the archive''s frame without the document. [2]: host not
        reachable. [3] to [6] and [8] to [11], and the legal notice: the Géorisques site answered with
        a notice of a planned holiday closure. [7] atomic masses were not checked against the page. In
        our own files, the open deinked pulp activity does assume an 80% yield, as the brief says, and
        the named process folders exist.'
    open:
    - 'No scope-defining source was readable: [1] (summary page and empty archive frame) carries the loss
      ranges, chemical doses, energy and step conditions; [2] (host not reachable) the mill''s steps,
      paper grades and sludge dryness of 57.6%; [4] and [5] (site closed for the holidays until after
      4 January 2027) the 2021 pulp output, water, sludge and rejects on which the balance rests; [3],
      [6], [8], [9], [10] and [11] (same closure) the permit limits, 2023 sludge, chemicals, combustion
      capacity and fire. Needed: a reading of the cited pages once the site reopens, first [1], [2], [4]
      and [5].'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - The mill's own paper purchases, chemical doses, steam, gas and power.
    - Fine-screen set-up, ink removal and loss per loop.
    - Trace contaminants in sludge, and peroxide, hydrogen sulfide and fire hazards.
---
# Recycled-fibre pulping and deinking: market deinked pulp from office paper

[Issue #1115](https://github.com/ChemE-as-Code/process-library/issues/1115) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Proposed, unreviewed · P3** · no process ID reserved · calculation maturity *not assessed*

**Recommendation: model market deinked pulp from sorted office paper, by three-loop flotation deinking with washing.**
One mill, WEPA Greenfield in France, gives public tonnages of pulp, sludge, rejects and water for the same year (2021).
From these, one tonne of air-dry pulp takes about **1,560 kg of recovered paper** (*calculated*) and leaves 802 kg of wet
sludge and 64 kg of wet rejects. The implied loss of 36% of the dry paper lies inside the 32–40% that the EU BREF gives for
this product. The mill's own paper input, its chemical doses and its metered energy are the main gaps.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* our
arithmetic, and **OPEN** what we could not source. "BREF" is the EU reference document for pulp, paper and board [1].

## Product

| Choice | Selected |
| --- | --- |
| Product | Bleached deinked pulp (DIP), washed to low ash, sold in bales to tissue mills |
| **Functional unit** | **1,000 kg of air-dry pulp at 90% dry solids**, so 900 kg dry, baled at the mill gate |
| Feed | Office paper from selective collection and archive destruction: EN 643 grades 2.05 and 2.06, as the mill names them [2, p. 3] |
| Ash | 5% of dry pulp (ASSUMED) |
| Brightness, dirt and stickies | **OPEN**. The mill only claims levels equal to virgin pulp [2, p. 3] |

**Why bales, not slush.** Most recycled-fibre mills in Europe are integrated and pump the pulp to their own paper machine.
Market pulp has a clear product gate, which a library process needs. It costs an extra drying step, shown separately below, so
the slush case can be read off by leaving that step out.

**Why 90%.** The BREF counts market pulp at this dryness [1, section 2.2.2.1.4, p. 49]. The mill reports saleable pulp without a
dryness, so 90% is ASSUMED for its tonnages.

## Route choice

Losses are percentages of the recovered paper fed [1, Table 6.13, p. 590]. Electricity is for stock preparation only
[1, Table 6.1, p. 563]. The double-loop tissue row uses one example line instead [1, Table 6.4, p. 571].

| Route | Losses | Electricity, kWh/t | Decision |
| --- | ---: | ---: | --- |
| **Office paper, flotation plus washing, market DIP** | 32–40% | 400–500 | **Selected.** Commercial, with public data from a named mill |
| Integrated tissue mill, single flotation between two washers | 28–40% | 400–500 | Variant: slush pulp without a dryer, and water loops shared with the tissue machine |
| Integrated tissue mill, **double-loop flotation** plus two washers | 40–45% | 230–380 | Variant, not selected: see [below](#double-loop-flotation-for-tissue) |
| Newsprint from newspapers and magazines, two-loop flotation without washing | 15–20% | 300–420 | Variant for graphic paper. Keeps more filler, so it is a different product |
| Wash deinking alone | **OPEN** | **OPEN** | Rejected as the only ink step. Flotation suits particles of 10–250 µm; washing takes the smaller ones, with filler and fines [1, section 6.1.2, p. 553] |
| Mixed paper and board without deinking (testliner, fluting) | 3–9% | 150–250 | Rejected: brown packaging grades, with mechanical cleaning only. Needs its own entry |

### Double-loop flotation for tissue

This is a different line from two-loop newsprint. Both float the pulp twice, before and after dispersion. The tissue line
also washes twice, to remove filler and fines that newsprint keeps.

| Example line [1, Table 6.4, p. 571] | Tissue | Newsprint |
| --- | ---: | ---: |
| Size | 200 t/d | 1,000 t/d (the table prints "1 000/d") |
| Feed | Old magazines and mixed office waste | Old newsprint and magazines |
| Yield | 55–60% | 80% |
| Flotation I / II | 18 / 5 kWh/t | 33 / 19 kWh/t |
| Washer I / II | 8 / 10 kWh/t | None |
| Total power | 230 kWh/t without pumps and agitators; another mill reported 380 | 300 kWh/t, with most pumps |

- **Demonstrated status:** the BREF presents it as an existing line, with equipment of 1998 [1, section 6.2.2.4, p. 570]. It names no
  mill, so a named site is **OPEN**.
- **A second flotation is not standard for tissue.** The BREF's typical tissue plant has two water loops but one flotation stage, after
  dispersion [1, Figure 6.4, p. 560]. Its dose table shows no soap for a second flotation either [1, Table 6.1, p. 563].
- **Benefit:** the second flotation can take out ink, specks and stickies that dispersion has freed. The BREF describes this for
  post-dispersion flotation [1, p. 560]. The gain in brightness over the single-flotation tissue line is **OPEN**.
- **Cost:** 5 kWh/t for the second flotation, without pumping. Its own fibre loss is **OPEN**. The low yield cannot be blamed on it,
  because washing and a different feed also differ between the lines.
- **Yield conflict:** 55–60% here, 53–58% in the BREF's text for grades 2.05 and 2.06 [1, section 6.1.3.4, p. 559], but 60–72% from its
  loss table (*calculated* from 28–40%). The dryness basis of the first two is not stated.

**Decision: not selected.** Its product is slush pulp for the mill's own tissue machine, and no named mill or matched balance was
found. The selected line also serves tissue, floats three times and has public tonnages. A tissue variant should start from
that line, leave out the dryer, and test two flotation loops against three.

## Evidence of commercial scale

**WEPA Greenfield, Château-Thierry (France).** On this site since July 1997 [2, p. 1]. Designed for 150,000 t/a [2, p. 3], which
is also the reference output in its permit [3, article 1]. The BREF names it as a market DIP producer [1, section 6.2.1, p. 563].

| Year | Saleable pulp, t [4, p. 10] | Fresh water, m³/t [4, p. 10] |
| --- | ---: | ---: |
| 2014 | 127,520 | 8.23 |
| 2018 | 113,757 | 6.58 |
| 2020 | 103,641 | 6.28 |
| **2021** | **109,734** | **5.84** |
| 2022 | 103,857 | 6.12 |

Deployment can be recorded as **verified, commercial**. **Proposed size:** 110,000 t/a at 8,400 h/a, or 13.1 t/h (both ASSUMED,
near the 2021 output).

## Boundary and steps

- **In:** recovered paper, fresh water, caustic soda, sodium silicate, hydrogen peroxide, soap or surfactant, flocculant,
  steam and electricity. Reductive bleach is optional.
- **Out:** baled pulp, deinking sludge, rejects, treated effluent, dryer vapour.
- **Inside:** everything from the pulper to the bale, with loop-water clarification, sludge dewatering and effluent treatment.
- **Outside:** first life of the paper, sludge spreading, brickmaking or incineration, landfill operation, and the paper machine.
- **Collection and sorting** also stay outside the plant model. Under the library's [cut-off](../system-model.md) the paper
  arrives without the burden of its first life. An inventory must still add collection, sorting and transport as a supply.
- **Waste** follows [ADR 0054](../adr/0054-wastes-link-by-their-route-to-treatment-or-recovery.md): sludge to recovery leaves
  burden-free, rejects to landfill carry their treatment.

| Step | Reference condition | Source |
| --- | --- | --- |
| 1. Pulping | High consistency, 15–20% solids, with recycled loop water. Temperature **OPEN** | [1, section 6.1.2, p. 551] |
| 2. Coarse screening, high-density cleaning | 3–4% consistency. Removes staples and plastics | [1, p. 551; 2, p. 3] |
| 3. **Fine screening** | Pressurised slotted screens after coarse screening and before the first flotation, at about 1% consistency. Position and duty are ASSUMED; the mill's configuration is **OPEN** | Not named in the mill sources read. Basis: [1, Table 6.4, p. 571; section 6.1.2, p. 551] |
| 4. Three deinking loops | Each with flotation cells and cleaners; the mill also lists a washer drum and a disperser | [4, p. 9] |
| 5. Washing and pressing between loops | Keeps dirty water out of the next loop | [4, p. 9] |
| 6. Dispersion | 25–30% solids | [1, p. 553] |
| 7. Bleaching | Peroxide, dosed at the disperser, then a tower. Placing it here is ASSUMED for this mill | [1, p. 554] |
| 8. Drying, cutting, baling | From 50% (ASSUMED) to 90% solids | Step [2, p. 3] |
| 9. Loop water | Dissolved-air flotation. Fresh water enters at the last press and flows against the pulp to loop 1, then to effluent treatment | [4, p. 9–10] |

**Fine screening.** The BREF's tissue example lists it between cleaning and the first flotation, at 17 kWh/t [1, Table 6.4, p. 571].
The 1% consistency is its figure for fine screens ahead of a paper machine [1, section 6.1.2, p. 551], so using it here is an
analogy. The mill's published step list names cleaners only [2, p. 3], and the inspection names flotation cells, cleaners, a washer
drum and a disperser [4, p. 9]. This does not show that the mill has no fine screens. **OPEN:** slot width, number of stages, whether
screens sit in one loop or several, and the reject rate. Fine-screen rejects are counted in the 38.4 kg of dry rejects below
(ASSUMED); any that the mill sends to sludge are already in the sludge figure. The power is taken as part of the stock-preparation total.

## Dry-solids balance

**Method.** The mill does not publish its paper input. We add up what leaves and take the feed as the sum.

| 2021 figure | Amount | Per tonne of pulp |
| --- | ---: | ---: |
| Saleable pulp [4, p. 10] | 109,734 t | 1,000 kg |
| Sludge spread on fields [5, p. 28] | 76,179.47 t | |
| Sludge to brickworks [5, p. 28] | 11,871 t | |
| **Sludge, wet** | **88,050 t** | **802.4 kg** |
| Rejects to landfill, wet [5, p. 28] | 7,016.52 t | 63.9 kg |

- **Sludge dryness:** 57.6%, mean of 122 samples from January 2019 to March 2022 [2, p. 11].
- **Reject dryness:** 60%, ASSUMED. The BREF gives 60–70% for coarse and 50–60% for fine rejects [1, section 6.2.2.6, p. 589].
- **Paper moisture:** 10%, ASSUMED.

| Per 1,000 kg of pulp | As is, kg | Dry, kg | Share of dry feed |
| --- | ---: | ---: | ---: |
| **Recovered paper in** | **1,556.2** | **1,400.6** | 100% |
| Deinked pulp | 1,000.0 | 900.0 | 64.3% |
| Sludge, deinking and biological together | 802.4 | 462.2 | 33.0% |
| Rejects | 63.9 | 38.4 | 2.7% |
| **Dry solids out** | | **1,400.6** | |

**The balance closes by construction, so closure proves nothing.** The independent checks are:

| Check | Result |
| --- | --- |
| BREF losses for market DIP, 32–40% of input [1, Table 6.13] | Ours is 35.7%: inside |
| BREF sludge, 28–41% (*calculated* sum of deinking, water clarification and effluent sludge) [1, Table 6.13] | Ours is 33.0%: inside |
| BREF rejects, about 4–6% (coarse plus fine) [1, Table 6.13] | Ours is 2.7%: **below**. Clean office paper may explain it, but that is not shown |
| BREF solid waste, 500–600 kg dry per tonne of paper [1, Table 6.1] | Ours is 501 kg per tonne of pulp: at the lower edge |
| Same mill, 2023: 69,397 t of sludge produced [6, p. 15] and 577,431 m³ of water at 6.07 m³/t [4, p. 10] | About 95,100 t of pulp and 420 kg of dry sludge per tonne: 9% below 2021 |
| BREF paper demand, "around 2,000 kg" for tissue and market DIP [1, section 6.2.2.1, p. 564] | **Does not fit.** At 10% moisture that means a 50% yield. The BREF's own loss table gives 1,470–1,670 kg. We follow the loss table |

**Not in the balance:** organics dissolved into the effluent, and chemicals that end up in the sludge. They push the feed in
opposite directions. The BREF's raw effluent load of 26–45 kg COD/t [1, Table 6.1] equals 22–38 kg of cellulose
(*calculated*, 1.184 kg COD/kg), but part of it returns as biological sludge. The sensitivity table tests 30 kg.

### What the losses are

The sludge holds 201 kg of organic matter and 175.6 kg of CaO per tonne as delivered, at 576 kg dry [2, p. 11].

| Dry, kg per tonne of pulp | Paper in | Pulp | Sludge | Rejects |
| --- | ---: | ---: | ---: | ---: |
| Fibre and other organics | 1,054.7 | 855.0 | 161.3 | 38.4 |
| Filler and other minerals | 345.9 | 45.0 | 300.9 | 0 |

- **About 60% of the loss is filler, not fibre.** The paper would hold 24.7% minerals, and 81% of its organic part reaches the pulp.
- **Calcium carbonate** makes up 54% of the dry sludge if all CaO is carbonate (ASSUMED; molar masses from [7]). The mill also
  names kaolin and talc [2, p. 4].
- **ASSUMED:** 5% ash in the pulp, and no minerals in the rejects. Staples and sand break the second one.
- **Ink** is 1–2% of the sludge minerals in the mill's scheme [2, p. 6]. It is counted with the minerals here.

## Chemicals

Doses per tonne of deinked stock [1, Table 6.3, p. 569]. The second column is the BREF's percentage range for tissue and
market pulp [1, Table 6.1, p. 563], read as kg/t of stock. That reading is ASSUMED: the table does not name its basis.

| Chemical | Range, kg/t | Table 6.1, kg/t | Midpoint used, kg/t | Seen at the mill? |
| --- | ---: | ---: | ---: | --- |
| Sodium hydroxide | 2–10 | 5–14 | 6 | Yes [8, p. 8] |
| Sodium silicate, commercial solution | 12–25 | 10–18 | 18.5 | Yes [8, p. 8] |
| Hydrogen peroxide | 5–25 | 10–30 | 15 | Yes [8, p. 8] |
| Soap or surfactant | 3–8 | 3–6 | 5.5 | Yes, a surfactant [8, p. 5] |
| Flocculation aids | Not listed | 1.8–2.8 | 2.3 | Not seen |
| Sodium dithionite, optional | 6–10 | 4–10 | 0 | Not seen |

Taking caustic and peroxide as 100% active, and silicate as solution, follows the note to Table 6.1. For Table 6.3 it is ASSUMED.
Office paper may need no caustic in the pulper [1, p. 553]. **The mill's own yearly doses are OPEN.** Table 6.3 also lists
sulfuric acid, talc, chelants and bentonite; none is in the reference case.

## Water

| Per tonne of pulp | kg |
| --- | ---: |
| Fresh water in, 641,929 m³ in 2021 [4, p. 10] | 5,850 |
| Moisture in the recovered paper | 156 |
| **Total in** | **6,006** |
| In pulp / sludge / rejects | 100 / 340 / 26 |
| Evaporated in the pulp dryer, 50% to 90% solids | 800 |
| **Effluent, by difference** | **4,740** |

- Water in the chemical solutions and cooling-tower losses are left out. The unit m³ is taken as 1,000 kg.
- **Permit limits:** 7.3 m³/t of intake [9, p. 5] and 15 m³/t of effluent [9, p. 7]. Treated effluent may carry
  3 kg COD, 0.3 kg suspended solids, 0.1 kg nitrogen and 0.01 kg phosphorus per tonne, as yearly means [9, p. 8]. These are limits, not measured
  emissions.
- **Circulation is far larger than intake.** At 1% consistency (ASSUMED), one flotation pass moves about 136 m³ of suspension per tonne
  of pulp, or 23 times the fresh water. The full loop flow is **OPEN**.

## Energy

| Per tonne of pulp | Steam heat, MJ | Electricity, kWh | Source |
| --- | ---: | ---: | --- |
| Stock preparation, tissue and market pulp | 650–1,100, midpoint 875 | 400–500, midpoint 450 | [1, Table 6.1, p. 563] |
| Pulp drying | 2,800–3,000, midpoint 2,900 | 100 | [1, Table 4.7, p. 394] |
| **Screening total** | **3,775** | **550** | *Calculated* |

- **The drying figures come from sulphite pulp mills.** Using them for deinked pulp is ASSUMED. They equal 3.6 MJ per kg of the
  800 kg evaporated above.
- **Drying takes 77% of the heat.** An integrated mill avoids it here, but dries the paper later.
- **Plausibility:** at 13.1 t/h the total is 13.7 MW of steam heat. The permit lists 28 MW of combustion plant
  [10, p. 3]. Installed capacity is an upper limit, not a consumption.
- **OPEN:** metered steam, gas and power at the mill, boiler efficiency, and power for effluent treatment and sludge presses. The
  stock-preparation figures do not clearly include the last two.

## Sensitivity

Each row changes one ASSUMED or averaged input and repeats the whole balance.

| Case | Recovered paper, kg as is | Loss, % of dry feed | Effluent, kg |
| --- | ---: | ---: | ---: |
| **Reference** | **1,556** | **35.7** | **4,740** |
| Paper moisture 8% | 1,522 | 35.7 | 4,706 |
| Paper moisture 12% | 1,592 | 35.7 | 4,775 |
| Sludge dryness 55% | 1,533 | 34.8 | 4,717 |
| Sludge dryness 60% | 1,578 | 36.6 | 4,761 |
| Reject dryness 50% | 1,549 | 35.4 | 4,733 |
| Pulp dryness 88%, not 90% | 1,534 | 36.3 | 4,757 |
| 30 kg of organics lost to effluent | 1,589 | 37.1 | 4,743 |
| Pulp enters the dryer at 45% | 1,556 | 35.7 | 4,540 |

Pulp ash does not change the feed. At 2% or 10% ash, the paper would hold 22.8% or 27.9% minerals.

**The paper demand is robust: about 1,520–1,590 kg in all cases.** A purchase record from the mill would test it directly.

## Waste and hazards

- **Sludge** is the largest by-product. In 2021, 87% went to farmland and 13% to brickworks (*calculated* from [5, p. 28]).
  Biogas from the sludge was planned [5, p. 29]; whether it was built is **OPEN**.
- **Trace contaminants** in sludge spread on land need their own check. The mill reports metals and PCBs below its permit limits
  [2, p. 13–14]. Other substances are **not assessed** here.
- **Hazards: not assessed.** The site is a lower-tier Seveso site [4, p. 1]. A fire on the pulper feed conveyor on 3 March 2025
  [11, p. 4] shows that stored paper is a real fire load. Peroxide storage and hydrogen sulfide in closed water loops also need study.

## Library links

Checked on 30 December 2026.

| Entry | Relation |
| --- | --- |
| `kraft-pulp-1` | **No overlap.** It starts from wood chips and recovers cooking liquor. This process starts from paper and has no cooking. The products are separate too |
| `chlor-alkali-1`, `hydrogen-peroxide-1` | Supply caustic soda and peroxide. `potassium-hydroxide-1` is not needed |
| [Sodium silicate, #1046](1046-inorganic-polymers.md) | Brief only, **no process**: a gap. `lci/open` has a solid water glass estimate, not the solution |
| [Soap, #1688](1688-soap.md), [polymer flocculants, #999](999-polymer-flocculants.md) | Briefs only: gaps |
| `utility-wwtp`, `anaerobic-wastewater-pretreatment-1` | Can treat the effluent. Load and calcium scaling need checking |
| `waste-incineration-1` | A variant for rejects or sludge. It burns mixed municipal waste, so this high-ash sludge would need its own feed case |
| [Dissolving wood pulp, #898](898-dissolving-wood-pulp.md) | No overlap |
| `markets/wood-pulp.yaml` | Counts wood pulp only. Deinked pulp would need its own market |
| [#1821](https://github.com/ChemE-as-Code/process-library/issues/1821) | Lists gaps for mechanical, semi-chemical, unbleached kraft, sulphite and dissolving pulp. Deinked pulp is not on that list, and this brief takes on none of them |

**For a maintainer:** the open activity `pulp-recycled-recovered-paper` in `lci/open/pulp-paper.yaml` assumes an 80% yield, or 1.25 kg of
paper per kg. That fits newsprint DIP. For washed market DIP this brief finds 1.56 kg. The activity also has no
drying heat. It is not changed here.

## Open points

1. Recovered paper bought by the mill in a year with known output. Two older reports on Géorisques seem to give this
   for 2008, but both links returned a server error, so no value was used.
2. Yearly use of each chemical, steam, gas and power.
3. Pulp dryness, ash and brightness as sold, and the split between tissue and printing grades.
4. Dryness and make-up of the rejects.
5. Fine-screen configuration, and yield and ink removal per loop, consistencies, temperatures and residence times. Without them only a black-box model is possible.
6. Measured effluent flow and load after treatment, matched with the pulp output.

**Keep P3.** The route is commercial and the solids balance rests on plant tonnages, which is good for this priority. Points
1 and 2 decide whether a process folder can go beyond concept level.

## Source register

Read on 30 December 2026, in the parts cited. Only facts were taken, restated in our own words. No text, table or figure is
copied. Page numbers are printed numbers for [1] and [2], and PDF pages for all others.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Suhr et al., *Best Available Techniques (BAT) Reference Document for the Production of Pulp, Paper and Board*, JRC, EUR 27235 EN (2015), [doi:10.2791/370629](https://doi.org/10.2791/370629) ([archived PDF](https://web.archive.org/web/20210104062804/https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/PP_revised_BREF_2015.pdf)). Table 6.1 rests on supplier data of 1998 with operator comments of 2010 | Losses, doses, energy, steps | Free re-use with acknowledgement, Commission Decision 2011/833/EU, except third-party parts |
| 2 | SEDE for WEPA Greenfield, [preliminary study for spreading "Calcifield" sludge](https://www.aisne.gouv.fr/contenu/telechargement/36573/233582/file/1_Etudeprealable22.docx.pdf), April 2022, published by the Aisne prefecture | Mill, feed grades, steps, sludge analysis | Site content is under Licence Ouverte 2.0 unless marked otherwise. Written by a consultant: confirm before reusing more than facts |
| 3 | Aisne prefecture, [supplementary order of 12 February 2008](https://www.georisques.gouv.fr/webappReport/ws/installations/document/63cb0554cdd746ceb9a09c4a2a5624fd) | Permitted output | Licence Ouverte 2.0 (Géorisques) |
| 4 | DREAL Hauts-de-France, [inspection of 14 December 2023](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/dbi1vrmpa3lWDmF8W5IeN5d5rnSJAOEN), report of 19 March 2024 | Pulp output, water, loops | Licence Ouverte 2.0 (Géorisques) |
| 5 | DREAL, [inspection of 16 December 2022](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/2XSCBBSKpwsY1n9lu3aM6ZkkFgd1iFxy), report of 21 February 2023 | Waste declared for 2021 | Licence Ouverte 2.0 (Géorisques) |
| 6 | DREAL, [inspection of 15 November 2024](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/v0kb8eM0p08IX7UoI5gEhjSxsHAZS7oy), report of 3 February 2025 | Sludge produced in 2023 | Licence Ouverte 2.0 (Géorisques) |
| 7 | Bell et al., `chemicals` 1.5.2, `elements.periodic_table` ([documentation](https://chemicals.readthedocs.io/chemicals.elements.html)) | Atomic masses | MIT |
| 8 | DREAL, [inspection of 28 October 2024](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/pMpK2t75n636tM4xH1unbKJa1wEmgsqo), report of 2 December 2024 | Chemicals in store | Licence Ouverte 2.0 (Géorisques) |
| 9 | DREAL, [inspection of 16 December 2025](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/EZQN97y4Bn6zXNXLANjjk0EKwNKLwErA), report of 24 July 2026 | Water and effluent limits | Licence Ouverte 2.0 (Géorisques) |
| 10 | Aisne prefecture, [supplementary order of 29 May 2017](https://www.georisques.gouv.fr/webappReport/ws/installations/document/8abb00ab5c535c3a015c53aacf6b001b) | Combustion capacity | Licence Ouverte 2.0 (Géorisques) |
| 11 | DREAL, [inspection of 11 March 2025](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/bOCivI3V5CZK4jkIJNwTzXkFpyA4Khlr) | Conveyor fire | Licence Ouverte 2.0 (Géorisques) |

The licence of sources 3–6 and 8–11 is stated in the [Géorisques legal notice](https://www.georisques.gouv.fr/mentions-legales).

**Not used:** the ProBas, BAFU and LC-Inventories.ch entries named on the issue are discovery leads. None was opened. EN 643 was
not read; its grade numbers are cited as the mill quotes them.
