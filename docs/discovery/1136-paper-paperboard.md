---
stage: design-brief/v1
issue: 1136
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
    document: 1136-paper-paperboard.md
    issue: 1136
    author: claude
  sha256: a55a4b6f2d785f00eee42d505e1142ac7bd3cd1fbba243f80faece50bb2fec70
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product table sets 1,000 kg of paper at 4.5% moisture in slit reels. Evidence of commercial
          scale proposes 25 t/h saleable, 200,000 t/a at 8,000 h/a, from 30 t/h at the reel.
      feeds:
        state: present
        evidence: Fibre and filler balance needs 765 kg of air-dry bleached kraft pulp (65% birch, 35%
          pine), 442 kg of carbonate slurry at 52% solids, 70 kg of starch and 5 kg of other additives.
      product_grade_state:
        state: present
        evidence: Uncoated woodfree printing paper of 80 g/m² with 21.5% precipitated calcium carbonate
          and 4.5% moisture. Brightness, opacity and stiffness are OPEN.
      route:
        state: present
        evidence: Route choice selects an uncoated woodfree machine separate from the pulp mill. Ten steps
          run from bale pulping through press, two dryers and film press to the slitter.
      boundary:
        state: present
        evidence: Boundary and steps keeps broke, water loops, starch cooking and effluent treatment inside.
          Pulping of wood, filler and starch making, steam, sheet cutting and packaging are outside.
      assumptions:
        state: present
        evidence: ASSUMED items include 15% broke, 15% solids off the wire, 12% size solution, 5 kg/t
          of other additives, sludge half fibre and half filler, and steam at 4 bar(a).
      comparison:
        state: present
        evidence: Independent checks set 765 kg of pulp beside 798 and 775 kg/t at Munkedals. Whole mill
          sets 1,280 kWh of heat and 600 kWh of power beside the European reference mill and Munkedals
          2024.
      target:
        state: present
        evidence: 'The opening recommends modelling one machine that makes uncoated office paper from
          bought kraft pulp. Thin: no diagram or stream table is named, and the closing section lists
          data gaps.'
    consistency:
      confirmed: true
      evidence: Ran the calculation in the brief. It returns the balance (993.3 kg dry solids fed), 1,581
        kg evaporated, 1,379 kWh of boiler heat, 5,100 kg of fresh water, 25.1 t/h saleable, the patent
        check at 206.8 kg of filler and all sensitivity rows. Pulp need is 46% of kraft-pulp-1's 41.7
        t/h. All agree. Broke at 15% and the 32% of the patent run are kept apart openly.
    sources:
      confirmed: false
      evidence: '[2] in its Swedish edition supports capacity, output, pulp, filler, starch, waste, water
        and effluent figures. [3] supports the energy table, mill example, step ranges, broke, rejects,
        effluent range and the woodfree definition. [8] documents the property functions. The screening
        activity in the library matches the comparison table. Not read: [1] and [7], US patents (rate
        limit); [4] product profile (404); [6] product profile (only the archive banner came back); [5]
        and [9] French inspections (site closed over the holidays).'
    open:
    - '[1] US 7,198,696 was not reachable (rate limit). It carries the reference sheet (80 g/m², 21.5%
      filler, 4.5% moisture), the 65/35 furnish, surface size, headbox solids, 30 t/h machine rate and
      white water filler. Product and size rest on it. Needed: a reading of columns 14 and 15.'
    - 'Other unreachable sources: [7] US 4,643,801 (rate limit) carries the 0.9% wet-end starch dose and
      retention; [6] Munken Print profile (archive banner only) the mill''s steam, power and dry waste;
      [4] Munken Design profile (404) a composition check; [5] and [9] inspections (site closed) the Clairefontaine
      capacity and tank failure. Needed: a reading of these values, with [7] first because it enters the
      balance.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Whether the 320 kg/t of filler at Munkedals is dry or slurry, which decides the strength of the
      main check.
    - First-pass retention, save-all performance, broke rate and starch loss on one named machine.
    - Inventories for hardwood kraft pulp and precipitated carbonate, and heat for starch cooking and
      hall heating.
---
# Paper and paperboard: uncoated woodfree printing paper, 80 g/m²

[Issue #1136](https://github.com/ChemE-as-Code/process-library/issues/1136) · P3 ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Recommendation: model one machine that makes uncoated woodfree office and printing paper from bought bleached kraft pulp.**
The reference grade is 80 g/m² paper with 21.5% calcium carbonate filler and 4.5% moisture. A patent describes a commercial
machine making exactly this sheet at about 30 t/h [1].

- **One tonne of paper** takes about 765 kg of air-dry pulp, 230 kg of filler (dry) and 70 kg of fresh starch (*calculated*).
- **A real mill reports similar pulp use:** 798 kg per tonne in 2025 [2]. It buys less starch, 58.7 kg. Its filler figure fits only if it means slurry, which is **OPEN**.
- **Drying dominates the heat.** The dryer evaporates 1.58 t of water and needs about 1,380 kWh of boiler heat (*calculated*).
- **Electricity:** 600 kWh/t, from an EU example mill of this type [3, Table 7.31].
- **Main obstacle:** the paper is mostly hardwood pulp, but `kraft-pulp-1` makes softwood pulp only.

This is a proposed, unreviewed brief, not a design. Maturity is **not assessed** and no process ID is reserved.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choice, **OPEN** a gap and *calculated*
a result of the [script](#calculation). "BREF" is the EU reference document for pulp, paper and board [3]. t is a metric tonne.

## Product

| Item | Reference grade | Basis |
| --- | --- | --- |
| **Functional unit** | **1,000 kg of paper at 4.5% moisture**, in slit reels at the mill gate, without packaging | Proposed |
| Basis weight | 80 g/m² | [1, col. 14, ll. 51–52] |
| Filler | 21.5%, precipitated calcium carbonate | [1, col. 14, ll. 28–30, 50–51]. Taken as a share of the moist paper (ASSUMED) |
| Moisture | 4.5% | [1, col. 14, l. 55] |
| Surface size | About 4 g/m², so 50 kg per tonne of paper *at the reel* | [1, col. 14, ll. 58–59]. Taken as dry starch, both sides together (ASSUMED) |
| Total starch in the sheet | 68.9 kg/t | *Calculated* [below](#starch-fresh-gross-and-recycled): size, wet-end starch and starch from broke |
| Ash | About 21.5%, if the carbonate does not decompose in the ash test (ASSUMED) | Follows from the filler |
| Fibre | 65% birch and 35% pine kraft pulp, both bleached | [1, col. 14, ll. 22–25] |
| Brightness, opacity, stiffness | **OPEN** | |

"Woodfree" means that at least 90% of the fibre is chemical pulp [3, glossary entry "Uncoated wood-free"].

**Filler varies between products.** The BREF gives 10–30% for this class [3, p. 671]. The Munkedals mill declares 19% pigment and filler,
5% binder, 7% moisture and 69% pulp for its Munken Design range [4].

## Route choice

Heat and power are the BREF's examples of efficient mills, in kWh per tonne [3, Table 7.31, p. 754].

| Route | Feed | Heat | Power | Decision |
| --- | --- | ---: | ---: | --- |
| **Uncoated woodfree, separate from the pulp mill** | Virgin kraft pulp in bales, filler | 1,300 | 600 | **Selected.** It fits the issue's scope and has a matched machine run |
| Coated woodfree | The same, with 40% filler and pigment | 1,200 | 600 | Variant. Needs a coating kitchen, latex and a further drying step |
| Packaging paper (fluting) from recovered paper | 100% recovered paper | 1,100 | 300 | Rejected here: another feed and another product. It deserves its own entry |
| Folding boxboard from recovered paper | 100% recovered paper | 1,000 | 450 | Rejected here for the same reason |
| Uncoated woodfree, joined to a pulp mill | Pulp pumped over wet | **OPEN** | **OPEN** | Variant. Saves pulp drying and bale pulping, but the two plants share water and steam |

**Virgin or recovered fibre?** A recovered-fibre machine has a different front end (sorting, screening, sometimes deinking) and more
rejects. Its paper machine is similar, so the machine model here can be reused.

**Coating** is outside the reference case. Surface sizing with starch is inside: the BREF treats it as separate from pigment coating
[3, p. 666].

## Evidence of commercial scale

| Mill | Evidence | Date |
| --- | --- | --- |
| **Arctic Paper Munkedals, Sweden** | Uncoated paper from bought pulp. Capacity 145,000 t/a on two machines; **116,090 t made in 2025** and 112,097 t in 2024 [2, pp. 3, 7] | Report verified 6 May 2026 |
| Papeteries de Clairefontaine, Étival, France | Permitted for 219,000 t/a, or 600 t/d, of paper [5, p. 4]. The grade is not stated there | Inspection of 17 November 2026 |
| Machine in the patent, site not named | About 30 t/h at 970 m/min [1, col. 14, ll. 52–54]. The patent belongs to M-real | Granted 2007; present status **OPEN** |

Deployment can be recorded as **verified, commercial**.

**Proposed size:** the patent's 30 t/h at the reel. After 15% broke (ASSUMED) this gives 25 t/h of saleable paper, or 200,000 t/a at 8,000 h/a (ASSUMED).

## Boundary and steps

- **Inside:** bale pulping, refining, cleaning, mixing, forming, pressing, drying, surface sizing, second drying, calendering, slitting;
  also broke handling, water loops, starch cooking and effluent treatment.
- **Outside:** pulping of wood, making filler and starch, steam and power generation, sheet cutting, packaging.
- **Hand-over of pulp:** baled bleached kraft pulp at 90% dry solids. This is the product state of `kraft-pulp-1`.
- **Hand-over of filler:** calcium carbonate slurry with 52% solids, as in the patent run [1, col. 14, l. 33].

| Step | Reference condition | Source |
| --- | --- | --- |
| 1. Bale pulping | Pulp arrives with about 10% moisture | [3, p. 660] |
| 2. Refining | 75–150 kWh/t for hardwood, 150–250 kWh/t for softwood pulp | [3, Table 7.15, p. 695] |
| 3. Mixing | Fresh pulp, broke and starch; filler and retention aids just before the machine | [1, col. 14, ll. 21–49] |
| 4. Headbox | 0.9–1.0% solids | [1, col. 14, ll. 49–50] |
| 5. Wire | Leaves at 10–20% solids; 15% used (ASSUMED) | [3, p. 661] |
| 6. Press | Leaves at 45–50% solids; 47.5% used | [3, p. 755] |
| 7. First dryer | Steam-heated cylinders; leaves at up to 98% solids; 98% used | [3, pp. 662, 666] |
| 8. Film press | Starch solution at 12% solids (ASSUMED) | Type: [1, col. 14, ll. 56–59] |
| 9. Second dryer | To 95.5% solids | From the product |
| 10. Calender, reel, slitter | Trim and off-grade paper return as broke | [3, p. 665] |

## Fibre and filler balance

**Method.** We start from the product, add what leaves as waste, and so find the feed.

- **Starch** follows from the doses at the machine and the broke loop, worked out [below](#starch-fresh-gross-and-recycled).
- **Other additives, 5 kg/t:** ASSUMED. They cover internal size, retention aids and dyes.
- **Fibre** fills the rest of the sheet.
- **Waste** comes from Munkedals in 2025: 22.2 kg/t of effluent sludge, 15.91 kg/t of paper and board, 0.226 kg/t of solids in the effluent
  [2, p. 7].
- **Dry basis of the waste:** ASSUMED, with support. The mill's product sheet gives 39.8 kg/t *bone dry* for 2024 [6, p. 2], and the recycled
  items in [2] add up to the same figure for that year.
- **Screen and cleaner rejects: 0 kg/t as a separate stream** (ASSUMED, with support). Bought pulp is clean, so woodfree mills purge little
  [3, p. 671]. Rejects usually go to effluent treatment and end up in the sludge, so they are often not reported separately [3, p. 711]. The BREF's
  data for six woodfree mills show zero rejects [3, Table 7.19, p. 712], and Munkedals reports 0.00 kg/t of fibre waste [2, p. 7]. Any rejects are
  therefore taken as **already inside the 22.2 kg/t of sludge**; adding them again would count them twice. Their true amount is **OPEN**. The
  [sensitivity](#sensitivity) tests 5 kg/t on top, at **10% dry solids** (ASSUMED, inside the BREF's usual 1–25% for such rejects [3, p. 711]).
  They would carry 5 × 90 ÷ 10 = 45 kg of water, which raises the fresh water by about 44 kg/t. The solids share affects water only: pulp demand
  rises because of the lost fibre, and the dryer duty stays the same.
- **Make-up of the waste:** sludge half fibre and half filler, waste paper like the product, solids in the effluent half and half (all ASSUMED).

| Dry kg per 1,000 kg of paper | Fibre | Filler | Starch | Other additives | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Paper | 666.1 | 215.0 | 68.9 | 5.0 | 955.0 |
| Waste paper sent out | 11.1 | 3.6 | 1.1 | 0.1 | 15.9 |
| Effluent sludge, screen rejects included | 11.1 | 11.1 | 0 | 0 | 22.2 |
| Screen rejects sent out separately | 0 | 0 | 0 | 0 | 0 |
| Solids in effluent | 0.1 | 0.1 | 0 | 0 | 0.2 |
| Starch dissolved and lost | 0 | 0 | 0 | 0 | 0 |
| **Fresh feed needed** | **688.4** | **229.8** | **70.1** | **5.1** | **993.3** |

In as delivered: **765 kg of pulp** (688.4 ÷ 0.90) and **442 kg of filler slurry** (229.8 ÷ 0.52). Broke is an internal loop, so it is in neither
the feed nor the outlets.

**Residual: 0.0 kg, by construction,** because the fibre feed is found by addition. Closure therefore proves nothing. Not counted: dissolved
organics from pulp and biological growth in the sludge.

### Starch: fresh, gross and recycled

Three starch figures must be kept apart. The size press treats *every* tonne at the reel, also the part that becomes broke. Broke then
brings its starch back to the pulper.

| Dry kg per 1,000 kg of saleable paper | Starch | Arithmetic |
| --- | ---: | --- |
| Gross surface size applied | 59.8 | 1,142.2 dry kg at the reel × 50 ÷ 955 |
| Fresh wet-end starch | 10.3 | 0.9% × 1,142.2 |
| **Fresh starch bought** | **70.1** | Sum of the two |
| Recycled in broke | 12.4 | 15% of the starch at the reel |
| Starch in the paper at the reel | 82.5 | 70.1 + 12.4, or 70.1 ÷ (1 − 0.15) |
| Leaves in saleable and waste paper | 70.1 | 68.94 + 1.15; equals the fresh starch |

- **Broke starch does not replace size.** It returns inside the base sheet, where it takes the place of fibre. The size press still applies its full dose.
- **Wet-end dose:** 0.9% of dry paper, or 18 lb per short ton, is the starting dose of a mill trial on alkaline fine paper [7, Example III]. The
  patent run also adds starch to the stock but gives no amount [1, col. 14, l. 31]. Using the trial's dose here is ASSUMED.
- **All broke starch stays in the sheet** (ASSUMED). This is a simplification: the BREF names repulped, starch-treated broke as a main source of COD in
  fine-paper effluent [3, p. 666]. The sensitivity shows a loss of half and of all of it. The real loss is **OPEN**.

### Independent checks

| Check | Result |
| --- | --- |
| Pulp at Munkedals, 798 kg/t in 2025 and 775 kg/t in 2024 [2, p. 7] | Ours is 765: 4% and 1% lower |
| Starch at Munkedals, 58.7 kg/t in 2025 and 58.1 in 2024 [2, p. 7] | Ours is 70.1: **19% higher** than 2025. A size dose of about 3.2 g/m² instead of 4 would remove the gap (*calculated*); the mill's dose, broke rate and starch moisture are **OPEN** |
| Filler at Munkedals, 320 kg/t in both years [2, p. 7] | Ours is 230 kg dry. That equals 315 kg of a 73% slurry, the strength in [3, Table 7.3]. **The mill does not say whether 320 kg is dry or slurry** |
| Filler in the patent run, from its flows | 207 kg/t against 215 kg/t: **3.8% low** (worked out below) |
| BREF's largest woodfree mill: 576 kg pulp at 5% moisture, 385 kg pigment at 73% solids, 74 kg additives [3, Table 7.3, p. 679] | Adds to 902 kg dry, if additives are dry. A tonne of paper at 4.5% moisture holds 955. We could not close it, so it is **not used** |

**If Munkedals counts dry filler,** its feeds exceed its paper by more than its reported waste, and our filler demand would be about 90 kg/t
too low for that mill. Its product mix also differs from our grade and includes some mechanical pulp [6, p. 2], so part of the match may be chance.

**Patent run, step by step** [1, col. 14, ll. 21–59], per tonne at the reel:

1. Fresh filler: 90 L/min × 0.770 kg/L × 60 ÷ 30 t/h = 138.6 kg. (The 0.770 kg/L equals the carbonate in a 52% slurry.)
2. Dry solids at the reel: 955 kg. Without fresh filler, 50 kg of size and 8.6 kg of wet-end starch (0.9%, as above), 757.8 kg must come from fresh pulp and broke.
3. These are mixed 60:40, read as dry mass (ASSUMED). So broke is 303.1 kg and fresh pulp 454.7 kg.
4. Broke at 21.5% filler carries 303.1 × 0.215 ÷ 0.955 = 68.2 kg.
5. Filler total: 138.6 + 68.2 = 206.8 kg. Losses are left out.

## Broke, retention and the water loop

**Broke** is paper that goes back to the pulper. The BREF gives 5–20% of machine capacity as normal [3, p. 665]; we use 15% (ASSUMED). The
reel then makes 1,196 kg for each saleable tonne. The patent run used far more, about 32% of the reel's dry solids.

**Two kinds of retention** must not be mixed up:

| Retention | Value | Basis |
| --- | ---: | --- |
| **Overall:** solids in saleable paper ÷ solids fed | 96.1% | *Calculated* from the balance |
| **First pass:** solids staying on the wire ÷ solids in the headbox | About 59% | *Calculated*, illustration |
| First pass, filler alone | About 26% | *Calculated*, illustration |

The first-pass figures use 0.95% headbox solids and **4 g/L of filler in the white water**, the patent's control value [1, col. 15, ll. 64–65]. They
ignore fibre fines in that water, so real total retention may be lower. Another fine-paper machine reached 86–91.5% at 0.69–1.05% headbox solids
[7, Example III]. The spread is large, and the design value is **OPEN**.

**Loop size** (*calculated*, per saleable tonne):

| Flow | m³ |
| --- | ---: |
| Headbox | 192 |
| Drained at the wire and returned | 184 |
| Fresh water | 5.1 |

So the machine circulates about 38 times its fresh water. At 0.9% or 1.0% headbox solids the flow is 211 or 176 m³.

**Loop layout** [3, pp. 663–665]: wire water goes straight back to dilute the stock. Excess water passes a save-all, which returns fibre and filler to
the stock and clear water to the showers. The rest goes to treatment. Fresh water enters mainly at the showers [3, p. 684].

## Water balance

| kg per tonne of paper | In | Out |
| --- | ---: | ---: |
| Moisture in pulp | 76 | |
| Water in filler slurry | 212 | |
| **Fresh water, by difference** | **5,100** | |
| Paper | | 45 |
| Evaporated in both dryers | | 1,581 |
| Treated effluent [2, p. 7] | | 3,728 |
| With sludge at 40% solids (ASSUMED) and waste paper | | 34 |
| **Total** | **5,388** | **5,388** |

- **Check:** the BREF's largest woodfree mill takes 4.2 m³/t, evaporates 1.5 and discharges 3.0 [3, Table 7.3]. Ours is higher mainly in effluent.
- **River water at Munkedals** is 4,270 L/min for process *and* cooling [2, p. 7], or 19.3 m³/t (*calculated*). Cooling water is not in our balance.
- **Best available techniques** allow 3.5–20 m³/t of effluent for non-integrated mills [3, BAT 5, p. 785].
- Evaporation from open machine parts is **OPEN**.

## Energy

### Dryer duty

Paper that becomes broke is dried too, so the duty covers 1,142 kg of dry solids at the reel: 1,082 kg of base sheet and 60 kg of size.

| Step | Arithmetic | Water, kg |
| --- | --- | ---: |
| First dryer | 1,082.4 × (52.5 ÷ 47.5 − 2 ÷ 98) | 1,174 |
| Second dryer | 1,082.4 × 2 ÷ 98 + 59.8 × 88 ÷ 12 − 1,142.2 × 45 ÷ 955 | 407 |
| **Total** | | **1,581** |

This is 1.32 t per tonne at the reel. The BREF gives 1–2 m³/t [3, p. 665].

| Heat, kJ per kg of water evaporated | Value | Basis |
| --- | ---: | --- |
| Water from 45 °C to vapour at 85 °C | 2,463 | IAPWS-95 [8]; temperatures ASSUMED |
| Heating the sheet, 1.3 kJ/kg K | 36 | ASSUMED |
| Supply air, last heating from 55 to 95 °C | 278 | Exhaust at 160 g water/kg dry air and 95 °C supply [3, pp. 662–663]; 15 g/kg inlet, 55 °C after heat recovery ASSUMED. Dry-air heat capacity 1.006 kJ/(kg·K), constant (ASSUMED): 1.006 × 40 ÷ (0.160 − 0.015). Heat for the moisture in the supply air is left out |
| Other losses, 5% | 139 | ASSUMED |
| **Heat delivered** | **2,915** | |

| Per tonne of paper | MJ | kWh |
| --- | ---: | ---: |
| Heat delivered by steam | 4,609 | 1,280 |
| Steam at 4 bar(a), 2,160 kg (ASSUMED pressure) | | |
| **Boiler heat,** from 105 °C feedwater (ASSUMED) | **4,964** | **1,379** |

Boiler heat counts the whole step from feedwater to steam (2,298 kJ/kg), not only the latent heat (2,133 kJ/kg). It gives no credit for hot
condensate above 105 °C. Fuel is higher still by the boiler efficiency.

### Whole mill

| Source | Heat, kWh/t | Electricity, kWh/t |
| --- | ---: | ---: |
| **This brief** | **1,280 delivered, dryers only** | **600** |
| BREF example, uncoated woodfree, 400,000 t/a on two machines [3, Table 7.31] | 1,300 | 600 |
| BREF indicative range, graphic paper [3, Table 7.30, p. 753] | 1,300–1,700 | 550–800 |
| Munkedals 2024, product sheet [6, p. 2] | 1,247 steam | 648 |

- **Basis:** the BREF counts the heat in the steam used, so its numbers compare with *delivered* heat, not with boiler heat.
- **Starch cooking, hot water and hall heating are not in our figure.** Their need is **OPEN**.
- **Refining** is part of the electricity: 77–141 kWh/t (*calculated* from the furnish and the ranges in the step table).
- **The mill's two reports do not agree.** The environmental report gives 2,446 kWh/t of total energy for 2024 [2, p. 7]; steam and power in the product sheet
  add to 1,895. The first includes fuel and electricity for boilers. Whether this explains the gap is **OPEN**.

## Sensitivity

Each row changes one input and repeats the whole balance.

Starch columns are dry. "Gross size" is what the size press applies; "fresh" adds the wet-end dose.

| Case | Pulp, kg | Filler, kg dry | Gross size, kg | Fresh starch, kg | Starch in broke, kg | Evaporation, kg | Boiler heat, kWh |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Reference** | **765** | **230** | **59.8** | **70.1** | **12.4** | **1,581** | **1,379** |
| Filler 19% | 793 | 204 | 59.8 | 70.1 | 12.4 | 1,581 | 1,379 |
| Paper moisture 7% | 737 | 230 | 59.8 | 69.8 | 12.3 | 1,519 | 1,325 |
| Sludge 75% fibre / 25% fibre | 771 / 759 | 224 / 235 | 59.8 | 70.1 | 12.4 | 1,581 | 1,379 |
| Twice the sludge and waste paper | 790 | 244 | 60.8 | 71.2 | 12.6 | 1,607 | 1,401 |
| Separate screen rejects, 5 kg/t of dry fibre | 770 | 230 | 59.8 | 70.1 | 12.4 | 1,581 | 1,379 |
| Broke 5% | 773 | 230 | 53.5 | 62.7 | 3.3 | 1,415 | 1,234 |
| Broke 20% | 760 | 230 | 63.5 | 74.5 | 18.6 | 1,680 | 1,465 |
| Broke 32%, as in the patent run | 745 | 230 | 74.8 | 87.6 | 41.2 | 1,976 | 1,724 |
| Size 3 g/m² | 781 | 230 | 44.9 | 55.1 | 9.7 | 1,488 | 1,299 |
| Size 5 g/m² | 748 | 230 | 74.8 | 85.0 | 15.0 | 1,674 | 1,459 |
| No wet-end starch | 776 | 230 | 59.8 | 59.8 | 10.6 | 1,581 | 1,379 |
| Wet-end starch 1.25%, the trial's higher dose [7] | 760 | 230 | 59.8 | 74.1 | 13.1 | 1,581 | 1,379 |
| Half of the broke starch lost (5.7 kg) | 771 | 230 | 59.8 | 70.1 | 11.4 | 1,581 | 1,379 |
| All of the broke starch lost (10.5 kg) | 777 | 230 | 59.8 | 70.1 | 10.5 | 1,581 | 1,379 |
| Press dryness 45% / 50% | 765 | 230 | 59.8 | 70.1 | 12.4 | 1,708 / 1,467 | 1,488 / 1,281 |
| Size solution 8% / 20% solids | 765 | 230 | 59.8 | 70.1 | 12.4 | 1,830 / 1,382 | 1,593 / 1,207 |

- **Filler and size set the pulp demand.** Broke, press dryness and size strength set the heat.
- **More broke means more fresh starch,** because the size press treats more paper for the same sales. Recycled starch then replaces some fibre.
- **Losing broke starch does not change the starch bought,** because the doses are fixed. It raises pulp demand and the effluent load.

## Wastes and hazards

**Not assessed.** Points for a later review:

- **Sludge** goes to soil improvement at Munkedals [2, p. 6]. Its analysis is **OPEN**. Waste routes should follow
  [ADR 0054](../adr/0054-wastes-link-by-their-route-to-treatment-or-recovery.md).
- **Treated effluent** at Munkedals in 2025 carried 0.57 kg COD, 0.23 kg suspended solids, 0.022 kg nitrogen and 0.003 kg phosphorus per tonne [2, p. 7].
- **Filler tanks need bunds.** A carbonate tank at Clairefontaine burst on 30 January 2022 and spilled into the river Meurthe [9, p. 3].
- **Also to study:** paper dust and fire, moving rolls, hot cylinders, biocides, and gases from bacteria in closed water loops.

## Overlap with other entries

| Entry | What it owns | What this brief owns |
| --- | --- | --- |
| `kraft-pulp-1` | Wood chips to baled softwood pulp, with chemical recovery | Everything after the bale. **No pulping here** |
| [#1115, deinked pulp](1115-recycled-fibre-pulping-deinking.md) | Recovered paper to baled deinked pulp | Not used in the reference case; a possible fibre variant |
| [#1616, photographic film and paper](1616-photographic-film-paper.md) | Emulsion making and coating on a bought base | Not the photographic base paper. That is a different, resin-coated grade |
| [#1685, pressure-sensitive tapes](1685-pressure-sensitive-tapes.md) | Adhesive, release coating and slitting | It notes that papermaking is missing. This brief shows the machine, but tape backing and cores are **other grades** |
| [#1650, matches](1650-matches.md) | Splints, match heads and boxes | It points here for paper and board. Boxboard is **not** covered by this grade |
| [#1123, ground calcium carbonate](1123-ground-calcium-carbonate.md) | Dry ground filler powder | Uses filler as slurry. The patent run used the *precipitated* form, which has no library process |
| [#725, native starch](725-native-starch-extraction.md) | Starch from maize | Uses 70 kg/t of modified or cooked starch; the modification step is a gap |

**Pulp supply.** The machine needs 19.2 t/h of air-dry pulp. That is 46% of the output of `kraft-pulp-1` (41.7 t/h), but only the 35% softwood share matches its
product: 6.7 t/h. **Hardwood kraft pulp is a gap.** Using softwood for all of it would be a stand-in, not the same sheet.

**Utilities:** `utility-steam-ng-boiler` and `utility-wwtp` exist. The boiler makes steam at 11 bar(a), so a pressure let-down is needed.

**For a maintainer:** `lci/open/pulp-paper.yaml` already has a screening activity, `paper-uncoated-woodfree`. It is not changed here.

| Per tonne | Screening activity | This brief |
| --- | ---: | ---: |
| Pulp, air-dry | 900 kg | 765 kg |
| Filler | 150 kg | 230 kg |
| Electricity | 800 kWh | 600 kWh |
| Heat | 1,650 kWh | 1,280 kWh delivered, dryers only |

Its notes say the BREF has no figure for uncoated paper, and use a coated mill instead. Table 7.31 does have one: 1,300 kWh of heat and 600 kWh of power. The activity also
leaves out starch.

## Open points

1. Whether the mill's 320 kg/t of filler is dry or slurry. **This decides if the main check holds.**
2. First-pass retention, white-water fines and save-all performance on one machine.
3. Broke rate, size dose and size solution strength of a named mill; starch lost when broke is repulped.
4. Heat for starch cooking, hot water and hall heating; condensate return.
5. Type and dose of internal size, retention aid, brightener and biocide.
6. A hardwood pulp entry, and a precipitated carbonate entry.
7. Wet-end evaporation, sludge analysis and dryness, and the amount of screen rejects inside the sludge.

**Keep P3.** The route is commercial. The pulp demand is close to a real mill's, and the patent run closes on filler within 3.8%. Points 1 to 4 decide whether a process folder can go beyond concept level.

## Calculation

```python
# uv run --no-project --python 3.12 --with chemicals==1.5.2 python paper.py
from chemicals import iapws

def sat(T):                                    # saturated liquid and vapour enthalpy, kJ/kg
    P, rl, rg = iapws.iapws95_saturation(T)
    out = []
    for rho in (rl, rg):
        tau, d = iapws.iapws95_Tc / T, rho / iapws.iapws95_rhoc
        u = tau * (iapws.iapws95_dA0_dtau(tau, d) + iapws.iapws95_dAr_dtau(tau, d))
        out.append(iapws.iapws95_R * T * (u + 1 + d * iapws.iapws95_dAr_ddelta(tau, d)) / 1000)
    return out

def case(filler=215., moist=45., size=50., wet=.009, aids=5., sludge=22.2, paper=15.91, ss=.226, rejects=0.,
         sludge_filler=.5, broke=.15, washed=0., press=.475, pre=.98, conc=.12, slurry=.52, effluent=3728.):
    dry = 1000 - moist
    net = dry + paper                          # dry solids leaving as paper
    reel = net / (1 - broke)                   # dry solids on the reel
    applied = reel * size / dry                # gross surface size, on every reel tonne
    base = reel - applied                      # sheet before the size press
    wet_end = wet * reel                       # fresh wet-end starch, share of dry reel paper
    fresh_starch = applied + wet_end
    reel_starch = fresh_starch / (1 - broke * (1 - washed))      # steady state with broke starch
    in_broke = broke * reel_starch
    lost = washed * in_broke                   # dissolved, to effluent treatment
    paper_starch = reel_starch * net / reel
    assert abs(fresh_starch - paper_starch - lost) < 1e-9        # starch closes
    fill = filler * net / dry + sludge * sludge_filler + ss / 2
    add = aids * net / dry
    fibre = net * (1 - (filler + aids) / dry) - paper_starch + sludge * (1 - sludge_filler) + ss / 2 + rejects
    solids = fibre + fill + fresh_starch + add
    assert abs(solids - net - sludge - ss - rejects - lost) < 1e-9
    ev1 = base * ((1 - press) / press - (1 - pre) / pre)
    ev2 = base * (1 - pre) / pre + applied * (1 - conc) / conc - reel * moist / dry
    ev = ev1 + ev2
    q = (sat(358.15)[1] - sat(318.15)[0], base * 1.3 * 40 / ev, 1.006 * 40 / (.160 - .015))  # sheet 1.3, dry air 1.006 kJ/(kg K): ASSUMED
    heat = 1.05 * sum(q) * ev / 1000           # MJ delivered
    (hl, hg), hf = sat(416.76), sat(378.15)[0] # steam at 4 bar(a), feedwater at 105 C
    steam = heat * 1000 / (hg - hl)
    out = moist + ev + effluent + sludge * 60 / 40 + paper * moist / dry + rejects * 90 / 10  # rejects at 10% solids: ASSUMED
    return dict(fibre=fibre, pulp=fibre / .9, filler=fill, slurry=fill / slurry, solids=solids,
                applied=applied, wet_end=wet_end, fresh_starch=fresh_starch, reel_starch=reel_starch, in_broke=in_broke,
                lost=lost, starch_per_t=paper_starch * dry / net, waste_starch=paper_starch * paper / net, reel=reel, base=base,
                ev1=ev1, ev2=ev2, ev=ev, q=q, heat=heat, steam=steam, boiler_kWh=steam * (hg - hf) / 3600,
                water=out, fresh=out - fibre / 9 - fill * (1 - slurry) / slurry)

r = case()
print(r, "retention", 955 / r["solids"], "filler at 73%", r["filler"] / .73)
rate = 30 * 955 / r["reel"]                    # saleable t/h from 30 t/h at the reel
print("t/h", rate, "kt/a", 8 * rate, "pulp t/h", rate * r["pulp"] / 1000)

for c in (.009, .0095, .010):                  # headbox solids; 4 g/L filler in white water
    web = r["base"] / .15
    Q = (r["base"] - .004 * web) / (c - .004)
    fill = r["reel"] * 215 / 955
    print("headbox m3", Q / 1000, "drained", (Q - web) / 1000, "first pass", r["base"] / (Q * c),
          "filler", fill / (fill + .004 * (Q - web)))

pcc = 90 * .770 * 60 / 30                      # patent run, kg per t at the reel
b = (955 - 50 - .009 * 955 - pcc) / 2.5
print("patent", pcc, "broke", b, b / 955, "filler", pcc + b * .215 / .955, "slurry kg/L", .52 / (.52 / 2.71 + .48))
print("river", 4270 * 525.6 / 116090, "BREF 7.3", 576 * .95 + 385 * .73 + 74,
      "refining", [r["pulp"] / 1000 * (.65 * x + .35 * y) for x, y in ((75, 150), (150, 250))])

for kw in ({}, dict(filler=190.), dict(moist=70.), dict(sludge_filler=.25), dict(sludge_filler=.75),
           dict(sludge=44.4, paper=31.82), dict(rejects=5.), dict(broke=.05), dict(broke=.20), dict(broke=.32),
           dict(size=37.5), dict(size=62.5), dict(wet=0.), dict(wet=.0125), dict(washed=.5), dict(washed=1.),
           dict(press=.45), dict(press=.50), dict(conc=.08), dict(conc=.20)):
    x = case(**kw)
    print(kw, *(round(x[i], 1) for i in ("pulp", "filler", "applied", "wet_end", "fresh_starch", "in_broke", "lost",
                                         "starch_per_t", "ev", "boiler_kWh")))
```

The carbonate density of 2.71 kg/L in the slurry check is ASSUMED.

## Source register

Read on 30 December 2026, in the parts cited. Facts are restated in our own words; no text, table or figure is copied.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | [US 7,198,696 B2](https://patents.google.com/patent/US7198696B2/en), *Method for manufacturing paper with a constant filler content*, M-real Corporation, 3 April 2007. Columns 14 and 15 read | Product, furnish, headbox, machine rate | US patent text: typically not under copyright, apart from marked exceptions ([USPTO terms](https://www.uspto.gov/terms-use-uspto-websites)). Freedom to operate not checked |
| 2 | Arctic Paper Munkedals AB, *Environmental Report 2025* (EMAS). [Swedish edition](https://www.naturvardsverket.se/49b730/contentassets/ee536dfeb14e4aa2a0ec09c157643f50/arctic-paper-munkedals-2025.pdf) at the Swedish EPA, printed pages 1–7; [English edition](https://web.archive.org/web/2025/https://www.arcticpaper.com/globalassets/corporate-site/sustainability/certificates--statements/certificates/emas/apm-emas-report-final-pages_eng.pdf), same pages | Mill output, consumption, waste, water | No open licence found; single facts only |
| 3 | Suhr et al., *Best Available Techniques (BAT) Reference Document for the Production of Pulp, Paper and Board*, JRC, EUR 27235 EN (2015), [doi:10.2791/370629](https://doi.org/10.2791/370629) ([copy read](https://aida.ineris.fr/sites/aida/files/documents-bref/PP_revised_BREF_2015.pdf)). Chapter 7, BAT 5, glossary; printed pages | Steps, energy, water, ranges | Free re-use with acknowledgement, Commission Decision 2011/833/EU, except third-party parts |
| 4 | Arctic Paper, [Paper Profile: Munken Design](https://web.archive.org/web/2024/https://www.arcticpaper.com/globalassets/arcticpaper.com/09-services/certificates/other/paper-profile/2024/paper-profile-munken-design-2024.pdf), data for 2023 | Composition of a sold range | As 2 |
| 5 | DREAL Grand Est, [inspection of Papeteries de Clairefontaine, 17 November 2026](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/cWHGmZati4d9RocTIwxGUrGoZ6TYkQG7), report of 30 November 2026; PDF pages | Permitted capacity | Licence Ouverte 2.0 ([Géorisques notice](https://www.georisques.gouv.fr/mentions-legales)) |
| 6 | Arctic Paper, [Paper Profile and mill declaration: Munken Print](https://web.archive.org/web/2025/https://www.arcticpaper.com/globalassets/arcticpaper.com/09-services/certificates/other/paper-profile/2025/paper-profile-munken-print-2025.pdf), 20 May 2025, data for 2024. Page 2 only: this product contains some mechanical pulp, so its composition is not used | Mill steam, power, dry waste | As 2 |
| 7 | [US 4,643,801](https://patents.google.com/patent/US4643801A/en), *Papermaking aid*, 17 February 1987. Example III and the dose basis read | Retention and wet-end starch dose on another machine | As 1 |
| 8 | C. Bell et al., `chemicals` 1.5.2, module [`iapws`](https://chemicals.readthedocs.io/chemicals.iapws.html) (IAPWS-95) | Water and steam enthalpy | MIT |
| 9 | DREAL Grand Est, [inspection of Papeteries de Clairefontaine, 31 January 2022](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/aS2THSAkAj8kO84atc28K0fq6RJYeheZ); PDF pages | Tank failure | As 5 |

**Not opened, no values used:** the USLCI, ELCD, ProBas and HiQLCD entries named in the issue. They served only as pointers.
