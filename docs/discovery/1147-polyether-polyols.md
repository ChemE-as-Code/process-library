---
stage: design-brief/v1
issue: 1147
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
    document: 1147-polyether-polyols.md
    issue: 1147
    author: claude
  sha256: 9f578f1a94678d8057ee4cb56bf5e620abcce02ff0a92305868c509751d9f6a6
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets 1,000 kg of filtered polyol in the plant tank and an assumed 30 kt/a on
          one line, 3.75 t/h at 8,000 h/a, close to the 29 kt/a average per line at Pernis.
      feeds:
        state: present
        evidence: Reference case lists 864.3 kg propylene oxide, 110.5 kg ethylene oxide (50.2 mixed,
          60.3 as end cap), 29.9 kg glycerol, 2.4 kg potassium hydroxide flakes and the work-up chemicals;
          filter aid and nitrogen are OPEN.
      product_grade_state:
        state: present
        evidence: Product specifies a glycerol-started flexible-foam triol with hydroxyl number 56, 11%
          ethylene oxide, real functionality 2.84, 0.016% water and 0.028 meq/g unsaturation, without
          antioxidant.
      route:
        state: present
        evidence: Routes selects batch alkoxylation with potassium hydroxide, a mixed block, an ethylene
          oxide cap, acid neutralisation, drying and filtration; double-metal-cyanide catalysis and a
          rigid grade are variants.
      boundary:
        state: present
        evidence: Boundary puts oxide day tanks, starter drying, reaction, neutralisation, drying, filtration,
          vent scrubber and product tank inside; feeds, antioxidant, blending, foaming and cake disposal
          outside.
      assumptions:
        state: present
        evidence: 'Marked in place: capacity, unsaturation taken from a similar triol, conditions moved
          from propylene-oxide-only feeding, polyol held in the cake, 90 t batches and heat capacities.
          Propylene oxide is found by difference.'
      comparison:
        state: present
        evidence: Cross-check with USLCI compares 864.3, 110.5 and 29.9 kg/t with US averages of 857,
          107 and 28.2; Comparison with the screening datasets covers two library activities.
      target:
        state: present
        evidence: Next tier names a concept batch flowsheet built from fatty-alcohol-ethoxylates-1, with
          oxide loss as a visible input and cooling calculated first.
    consistency:
      confirmed: true
      evidence: Recomputed the hydroxyl-number steps, all reference-case rows (1,025.7 kg both sides),
        both patent charge checks (1.6 and 3.4% oxide unexplained), 1,517 MJ/t heat, the 4.9, 1.3 and
        1.34 MW loads, the rigid variant at 382 and 4.6, US electricity of 0.31 GJ/t and supplier demands.
        All agree. The library activities match. The source patent's 11 against 13.3% ethylene oxide is
        stated and covered by a sensitivity row.
    sources:
      confirmed: false
      evidence: 'Confirmed: (1) 200 kt/a, seven lines, the 1.29 and 0.13 GJ/t estimate and 172 kt/a; (1b)
        570 and 650 kt/a, 13 batch lines, 0.80 and 0.07 PJ/a, 10 kt/a losses; (9) the 3,000 g/mol slabstock
        triol; (10) the 56-3 grade; (11) 1,500 kJ/kg, density and hazards; (12b), (12c); (17) 88 ± 4 kJ/mol,
        abstract only; (18) recipe, energy, emissions and work-up; (21) the Freeport content. Both (1)
        and (1b) call potassium hydroxide most common, yet the polyol processes they describe use double-metal
        cyanide. Unread: patents (2) to (8), (13), (15) (rate limit); (12), (14), (19) (robots.txt); (20)
        unreachable; (22) a cover page; (16) project pages only.'
    open:
    - 'Sources not confirmed. Patents (2) to (8), (13) and (15) hit the host''s rate limit: (2) carries
      the recipe, work-up and unsaturation, (3) the reference grade and ethylene oxide split, (4) the
      operating conditions, the others route and check values. (12), (14) and (19) are excluded by robots.txt
      and carry the plant count, reporting rule and older inventory; (20) was unreachable and (22) gave
      only a cover page. (17) was seen as an abstract, so 92 and 103.8 kJ/mol are unchecked, and for (16)
      only project pages were seen. Needed: a reading of (2), (3) and (4) first.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Batch size, number of stages, cycle and kinetics belong to the reactor design.
    - Metered steam and electricity, filter aid, nitrogen and plant oxide losses refine the inventory.
    - Evidence of the catalyst at a named plant, and a slabstock grade's oxide split, can be added later.
---
# Polyether polyols (flexible and rigid foam grades)

[Issue #1147](https://github.com/ChemE-as-Code/process-library/issues/1147) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: model a glycerol-started flexible-foam triol of hydroxyl number 56.** Propylene oxide (PO) and
ethylene oxide (EO) are added in batches with potassium hydroxide (KOH) as catalyst: first PO mixed with a little EO, then an end cap of EO alone.
The KOH is then neutralised and filtered off.

- **One tonne takes about** 864 kg of PO, 111 kg of EO (50 kg mixed with the PO, 60 kg as end cap), 30 kg of glycerol and 2.4 kg of KOH flakes (*calculated*).
- **It gives about** 14 kg of wet filter cake, before filter aid, and 12 kg of water vapour (*calculated*).
- **The reaction releases 1.5 GJ/t.** About 1.3 GJ/t of that must be cooled away (*calculated*).
- **Published energy use differs by source:** 1.29 GJ/t of steam and 0.13 GJ/t of electricity is an estimate (1, p. 25). Producers of four
  US plants reported 0.31 GJ/t of electricity, plus natural gas (18), but for a different work-up.
- **Largest gaps:** oxide losses, steam use, batch cycle, nitrogen and filter aid.

This is a proposed, unreviewed discovery brief, not a design. Maturity is **not assessed** and no process ID is reserved.

Numbers in parentheses point to the [sources](#sources). For patents, 4:12–15 means column 4, lines 12 to 15.
**ASSUMED** marks our own choice, **OPEN** a gap, and *calculated* a value from the [script](#calculation) or from arithmetic shown here.
t is a metric tonne. The hydroxyl number (OHN) is in mg KOH/g.

## Product

| Item | Reference grade | Basis |
| --- | --- | --- |
| Functional unit | 1,000 kg of filtered polyol in the plant tank, without antioxidant | Proposed |
| Hydroxyl number | 56 | "Polyol A", a glycerol-started KOH grade (3, 10:1–4) |
| Ethylene oxide | 11 wt%: 5% mixed with PO, 6% as end cap | (3, 10:1–4). **The patent conflicts with itself:** its Table 1 gives 13.3% |
| Functionality, nominal | 3 | Glycerol has three hydroxyl groups |
| Functionality, real | 2.84 | *Calculated* below |
| Molar mass, nominal | 3,006 g/mol | 3 × 56,106 / 56 |
| Unsaturation | 0.028 meq/g | **ASSUMED** from a similar triol of OHN 52 (2, Table 1, runs 3-1 to 3-4) |
| Water | 0.016% | (2, 3:25). A sold grade allows at most 0.1% (10, p. 4) |
| Acid number | 0.007 | (2, 3:24). The same sold grade allows at most 0.05 (10, p. 4) |
| Antioxidant, colour, residual oxides, aldehydes | | **OPEN** |

**This size is sold for slabstock foam.** Covestro offers a 3,000 g/mol triol for it (9), and Harke one with OHN 53–59 (10, p. 4).
Neither says how much EO is in it.

**The EO cap is a grade choice.** Polyol A was tested in hot-cure moulded foam (3, 10:30–48), not slabstock. Moving EO between cap and
mixed block does not change the mass balance. The right split for slabstock is **OPEN**.

**Capacity: 30 kt/a on one line**, or 3.75 t/h at 8,000 h/a (**ASSUMED**). Shell Pernis averages 29 kt/a per line: 200 kt/a (1, p. 4) on
seven lines (1, p. 22).

### Plants

| Plant | Capacity | Lines | Catalyst |
| --- | --- | --- | --- |
| Shell, Pernis, Netherlands | 200 kt/a (1, p. 4) | 7 (1, p. 22) | KOH called the most common one (1, p. 22) |
| Dow, Terneuzen, Netherlands | 570 kt/a; a permit for 650 kt/a was granted in 2015 (1b, p. 11) | 13 (1b, p. 30) | The same general remark (1b, p. 30) |

- **Neither report says which catalyst each line uses.** Both also describe a double-metal-cyanide (DMC) process.
- **Named US plants:** the permit files we could open name plants but give no recipe or capacity; see [permit evidence](#permit-evidence).
- **United States:** 23 plants fell under the polyether polyol air rule in December 2025 (12, PDF p. 15). That rule also covers products that are not for foam.
- **US production volume:** none from the Chemical Data Reporting rule, because it excludes polymers (14).

### Permit evidence

We looked for permits that confirm the KOH route, batch size, capacity or emissions at a named plant. **None that we could read does.**

| Plant | File | What it shows | Limit |
| --- | --- | --- | --- |
| Covestro, South Charleston, West Virginia | Title V permit 039-00102, final permit of 2 October 2025, in the state's list (20) | A current permit exists, with a fact sheet | **Not read.** The state's document server refused every connection on 2026-12-30. It is the best next file to open |
| Dow, Freeport, Texas | Statement of basis for permit O2203, area Chemicals & Metals (3), 13 February 2026 (21, pp. 1–2, 21–22, 40–43, 86) | The US polyether polyol air rule applies to some of its storage vessels, a flare and other units | The process description covers PO and propylene glycols only (21, pp. 2–3). No polyol reactor, catalyst or capacity |
| Carpenter, Pasadena, Texas | Renewal application for permit 123305, January 2026 (22, PDF p. 27 of the main attachment) | A site that blends polyether polyols: 1.30 short tons a year of volatile organics proposed | **Blending only**, not alkoxylation. Not evidence for this route |
| Shell, Pernis and Dow, Terneuzen | Permits not found in our web searches | Capacity, from (1) and (1b) | (1b) reports the 650 kt/a permit second-hand |

So KOH at a named plant, and its emissions per tonne, stay **OPEN**.

## Routes

| Question | KOH, reference | DMC, variant |
| --- | --- | --- |
| Catalyst left at the end | 0.2–0.5% (4, 18:32–33), must be removed | 60 ppm in the product; no removal step described (3, 10:18–40) |
| Work-up | Acid, vacuum drying, filtration (2, 3:12–20) | Digestion and stripping (3, 10:38–40) |
| Unsaturated by-product | 0.06 meq/g at an equivalent weight of 1,350 (5, Table I) | Lower, which is why makers use it for long chains (1b, p. 31) |
| Solid waste | About 14 kg/t of cake, plus filter aid | None from catalyst removal |
| Decision | **Selected** | Variant |

**Why KOH?** It has a complete open recipe from charge to analysis (2), and it links to more library entries. **What it costs:** a
filter cake, a drying step and more mono-ol.

**The split between KOH and DMC today is OPEN.**

## Boundary

- **Inside:** oxide day tanks and dosing; starter drying; reaction and digestion; neutralisation; vacuum drying; filtration; vent
  scrubber; product tank.
- **Entering:** PO, EO, glycerol, KOH, sulfuric acid, adsorbent, filter aid, water, nitrogen, steam, power, cooling water.
- **Leaving:** polyol, wet filter cake, condensate, scrubber liquor, vents.
- **Outside:** making the feeds; antioxidant; blending; polymer polyols; foaming; cake disposal.

### Process steps

| Step | Conditions | Source |
| --- | --- | --- |
| 1. Dry the starter with KOH | 130 °C, vacuum, nitrogen purge | (4, 18:34–38) |
| 2. Feed the mixed block: all 864 kg/t of PO with 50 kg/t of EO | 105–120 °C, 6–10 h | Split (3, 10:1–4); conditions of a feed of PO alone (4, 18:38–40), **ASSUMED** to hold with EO |
| 3. Digest the mixed oxides | 105–140 °C, time **OPEN** | (4, 18:40–41), for PO alone |
| 4. Feed the end cap: 60 kg/t of EO alone | 115–130 °C, 2 h, under nitrogen | Split (3, 10:1–4); conditions (4, 18:41–43) |
| 5. Strip off light ends | Vacuum, 30 min at reaction temperature | (4, 18:43–45) |
| 6. Neutralise | 90 °C, water and 62% sulfuric acid | (2, 3:12–15) |
| 7. Add adsorbent and dry | 120 °C, below 10 mmHg (13 mbar) | (2, 3:16–19) |
| 8. Filter | With diatomaceous earth | (2, 3:19–20) |

**EO therefore enters twice.** 5% of the polyol goes into the mixed block and 6% into the cap, 11% in all (3, 10:1–4). Per tonne that is
50.2 + 60.3 = 110.5 kg (*calculated*).

- **The mixed feed is 5.5 wt% EO** if it is spread over all the PO (*calculated*). That spread is **ASSUMED**: the patent does not say whether
  some PO is fed alone first.
- **Digestion comes before the cap.** Unreacted PO left in the reactor would otherwise end up in the cap.
- **Source (4) feeds PO alone, then EO alone.** Only its conditions are used here, not its feed split.

Steps 1 to 5 come from a 35-litre reactor and a longer-chain product. Source (2) ran PO at 130 °C and EO at 120 °C (2, 3:8–11). A Huntsman
patent dries at 140 °C and about 10 mbar for 150 min, to below 0.05% water (6, 5:44–47).

**The batch grows 34-fold.** The glycerol is only 3% of the final mass, too little to stir or cool in a full-size reactor.
Plants can make a short triol first. An OHN 250 triol, as used in (7, 11:24–31), would be 219 kg/t of product, so the
second stage would grow about 4.6-fold (*calculated*). The number of stages is **OPEN**.

## Chemistry

- **Growth:** R–OH + C₃H₆O → R–O–C₃H₆–OH, and the same with C₂H₄O. Each step keeps the number of hydroxyl groups.
- **Side reaction:** the base turns some PO into allyl alcohol, which starts its own chain (5, 1:25–28). That chain has one hydroxyl
  group and one double bond. It is called a mono-ol, and it is counted as unsaturation.
- **Water** also starts a chain, with two hydroxyl groups. So the starter must be dried.
- **Neutralisation:** 2 KOH + H₂SO₄ → K₂SO₄ + 2 H₂O. In the reactor the KOH is present as alkoxide, so its water leaves in step 1.

### From hydroxyl number to starter

| Step | Arithmetic | Result |
| --- | --- | ---: |
| Hydroxyl groups | 56 / 56.106 | 0.9981 mol/kg |
| Less those on mono-ol | 0.9981 − 0.028 | 0.9701 mol/kg |
| Glycerol | 0.9701 / 3 × 92.094 | 29.8 g/kg |
| Chains | 0.9701 / 3 + 0.028 | 0.3514 mol/kg |
| Real functionality | 0.9981 / 0.3514 | 2.84 |
| Real number-average molar mass | 1,000 / 0.3514 | 2,846 g/mol |
| Mono-ol share of the chains | 0.028 / 0.3514 | 8.0 mol% |

This assumes no diol from water. For comparison, (3, Table 1) reports 3.1% renewable content for Polyol A, close to these 3.0% of glycerol.

**Water is a real specification issue.** 100 ppm in the PO, the level of `propylene-oxide-1`, would add 0.5 to the hydroxyl number
(*calculated*, if all of it reacts).

## Mass balance

### Checks on the patent charges

Source (2) gives the full charge and the measured hydroxyl number for two triols. Example 3 was made in a 200-litre reactor.

| Check | Example 1 (2, 3:7–28) | Example 3, polyol A (2, 4:16–22 and Table 1) |
| --- | ---: | ---: |
| Glycerol / PO / EO | 92 / 2,500 / 500 g | 4.8 / 145.2 / 30 kg |
| KOH, 85% | 7.5 g | 0.85 kg |
| Hydroxyl number from the glycerol alone | 54.4 | 48.7 |
| **Measured** | **56.8** | **52** |
| If all water brought by the KOH had reacted | 60.8 | 61.2 |
| Oxide missing, if that explains the rest | 1.6% | 3.4% |
| Acid equivalents per KOH | 1.00 | 1.00 (run 3-3) |

**The open residual is about 1.6% and 3.4% of the oxide.** The measured number is higher than the glycerol explains, even after 0.028 meq/g
of mono-ol. Two causes fit equally well: oxide that never joined the polyol, or a little water left in the starter. The patent does not
describe a drying step for these two polyols, so we cannot tell. For Example 1 the 0.028 is **ASSUMED**; its unsaturation is not given.
Without any mono-ol its gap would be 4.4%, so 1.6% is not an upper limit.

### Reference case, per 1,000 kg of product

| kg/t | In | Out | Basis |
| --- | ---: | ---: | --- |
| Glycerol | 29.9 | | From the hydroxyl number |
| Ethylene oxide, mixed with the PO | 50.2 | | 5% of the polyol made |
| Ethylene oxide, end cap | 60.3 | | 6% of the polyol made |
| Propylene oxide | 864.3 | | **By difference** |
| KOH flakes, 85% | 2.4 | | 7.5 g per 3,092 g charge (2, 3:8–11) |
| Water for the work-up | 9.7 | | 30 g per 3,092 g (2, 3:12–13) |
| Sulfuric acid, 62% | 2.9 | | 9 g per 3,092 g (2, 3:14) |
| Magnesium sulfate, 7 H₂O | 1.0 | | 3 g per 3,092 g (2, 3:16) |
| Magnesium silicate | 4.9 | | 15 g per 3,092 g (2, 3:17) |
| Product, with 0.16 kg of water | | 1,000.0 | |
| Water from starter drying | | 1.0 | From the KOH |
| Water from vacuum drying | | 10.7 | |
| Cake: potassium sulfate | | 3.2 | All KOH neutralised |
| Cake: magnesium sulfate and silicate | | 5.8 | As charged, **ASSUMED** |
| Cake: polyol held back | | 4.9 | **ASSUMED** equal to the silicate; a patent says it can be that much (8, 2:41–43) |
| Oxide in light ends and vents | **OPEN** | **OPEN** | |
| Filter aid, nitrogen | **OPEN** | **OPEN** | |
| **Total of the known rows** | **1,025.7** | **1,025.7** | |

- **The totals match by construction**, because PO is found by difference. They prove nothing about losses.
- **Every 1% of oxide lost adds 9.7 kg/t of oxide**, in and out. The patent checks above leave about 1.6 and 3.4% unexplained.
- **An estimate for Terneuzen puts total losses at 10 of 580 kt/a, or 1.7%** (1b, Table 19).
- **Filter aid will add cake and hold back more polyol.** Neither amount is known.
- **Bought KOH is often a solution.** `potassium-hydroxide-1` makes 50 wt%, which would add about 1.7 kg/t of water to step 1.

### Sensitivity

| Case | Glycerol, kg/t | PO, kg/t | EO, kg/t | Real functionality |
| --- | ---: | ---: | ---: | ---: |
| **Reference** | **29.9** | **864.3** | **110.5** | **2.84** |
| OHN 48, the grade in the [foam brief](1007-foams.md) | 25.5 | 868.7 | 110.5 | 2.82 |
| 13.3% EO, as in Table 1 of (3) | 29.9 | 841.2 | 133.6 | 2.84 |
| 16.2% EO, as in Example 1 of (2) | 29.9 | 812.3 | 162.5 | 2.84 |
| No EO | 29.9 | 974.8 | 0 | 2.84 |
| Unsaturation 0.061 meq/g (5, Table I) | 28.9 | 865.3 | 110.5 | 2.67 |
| No unsaturation | 30.8 | 863.4 | 110.5 | 3.00 |

**The EO content moves the feeds most.** Unsaturation hardly changes the feeds, but it changes the product.

**What raises unsaturation:** heat. With the same KOH starter, a chain of about 2,000 g per hydroxyl group reached 0.084 meq/g at 110 °C and
0.143 at 130 °C (5, 9:48–10:2). This is a reason to keep PO near 105–120 °C, although cooler means slower.

## Heat and cooling

| Per tonne of product | MJ | Basis |
| --- | ---: | --- |
| PO reaction | 1,296 | 864.3 kg × 1,500 kJ/kg (11, p. 8) |
| EO reaction | 221 | 110.5 kg × 88 kJ/mol / 44.05 g/mol; 88 ± 4 measured (17, p. 9) |
| **Released** | **1,517** | Mixed step 1,397, cap 120 |
| Warming cold oxides from 25 to 125 °C | −228 | 2.33 and 2.39 kJ/(kg K), estimated (16) |
| **To be cooled away** | **1,289** | Mixed step 1,183, cap 106 |

**Where the EO value comes from.** It is a measured value, not a package value, so [ADR 0037](../adr/0037-package-property-values-are-single-facts.md)
does not apply to it. Source (17) measured it in a flow calorimeter with 1.5 mol of EO per mole of fatty alcohol, a base catalyst and a jacket at
165–170 °C. The ± 4 is one standard deviation. Using it for the oxide chains here is **ASSUMED**.

- **The same paper also gives 92 and 103.8 kJ/mol** (17, p. 5). The 92 is a literature value from works we did not read. The 103.8 came from
  scanning calorimetry, and the authors explain why it reads high.
- **`fatty-alcohol-ethoxylates-1` uses 92.** That would add 10 MJ/t here, or 0.7% of the heat (*calculated*).

**Check of the PO value.** A Dow patent gives about 32,000 Btu per cubic foot (13, 18:60–62). That is 1,192 MJ/m³. At
830 kg/m³, the liquid density of PO at 20 °C (11, p. 8), it is 1,436 kJ/kg or 83 kJ/mol. The value used here is 87 kJ/mol, 4% higher. The patent does not give
the temperature of its volume, so 20 °C is **ASSUMED**.

**Cooling sets the reactor size.**

- **Averaged over the running hours:** 1.34 MW for 3.75 t/h.
- **While the mixed block is fed:** 4.9 MW over 6 h. **During the cap:** 1.3 MW over 2 h. This is for 90 t batches; batch size and feed times
  are **ASSUMED**, the times at the short end of (4). The mixed block sizes the cooler.
- **If feeding runs ahead of the reaction:** 5% of unreacted PO in the liquid could heat it by about 36 K without cooling, at an
  **ASSUMED** 2.1 kJ/(kg K). This is an illustration, not a safety limit.

## Energy use

| Source | Steam, GJ/t | Electricity, GJ/t | What it is |
| --- | ---: | ---: | --- |
| Literature value in (1, Table 5) | 1.29 | 0.13 | "Theoretical", from a 2007 study we did not read |
| Pernis, 172 kt/a (1, p. 27) | 1.28 | 0.12 | 0.22 and 0.02 PJ/a (1, Table 9), allocated by the authors |
| Terneuzen, 565 kt | 1.42 | 0.12 | 0.80 and 0.07 PJ/a (1b, Table 19) |
| Average of four US plants, 2015 and 2017 (18, pp. 58–59) | not given; 20.5 m³/t of natural gas and 3.5 m³/t of fuel gas | 0.31 | Reported by the producers: 27.1 + 58.1 kWh/t, from the grid and from cogeneration |

**The first three rows are not independent.** The two site figures were estimated with the same literature value. None is a meter reading.

**The US row is independent, but its process differs.** Most of its producers run continuous reactors, and the catalyst is washed out with
water and a solvent (18, p. 58). So its electricity does not transfer directly to a batch plant with a filter. At an **ASSUMED** 38 MJ/m³ its
natural gas is about 0.8 GJ/t (*calculated*). How much of it makes steam or power is not stated.

**What we can explain is much smaller.** Evaporating the 11.7 kg of water takes 31 MJ/t, and warming the polyol from 90 to 120 °C takes
63 MJ/t (**ASSUMED** 2.1 kJ/(kg K)). Together that is **0.09 GJ/t**. Left out: heating up the reactor, steam for stripping and vacuum jets,
warm tanks, cleaning and losses. What makes up the rest is **OPEN**.

**The reaction releases more heat than the reported steam contains.** At 105–130 °C it could make hot water or low-pressure steam. No source
says whether plants use it.

## Variants

### Rigid-foam polyol

A Dow patent gives a full batch with sucrose and glycerol (15, 6:50–68).

| Item | Value |
| --- | --- |
| Charge | 7.5 lb glycerol, 13 lb sucrose, 60 lb PO, 80 g of 50% KOH |
| Per tonne of charge (*calculated*) | 93 kg glycerol, 161 kg sucrose, 745 kg PO, 1.1 kg KOH |
| Average functionality (*calculated*) | 4.6 |
| Hydroxyl number | 382 *calculated*, 393 measured |
| Conditions | 110 °C; PO over about 12 h; about 4 h of digestion |
| Work-up | Formic acid, then vacuum drying. **No filtration is described** |

**It is a simpler process:** half the KOH, no filter cake, and less oxide per tonne. The salt stays in the product. The formic acid
charge is 2.7 times the KOH in moles (*calculated*), so some of it must leave with the vapour or stay in the polyol.

Amine-started rigid grades were not studied.

### Bio-based starters

| Starter | Renewable share of the polyol | Note |
| --- | --- | --- |
| Glycerol, reference | 3.1% (3, Table 1) | From biodiesel, as in `glycerol-1` |
| Sucrose and glycerol, rigid | 25% (*calculated*: 93 + 161 of 1,000 kg) | The usual rigid route is already partly bio-based |
| Castor oil | 34.6% (3, Table 1, Polyol E) | DMC catalyst, OHN 56.1 (3, 10:51–54) |
| Hydroxylated soybean oil | 45.2% (3, Table 1, Polyol D) | DMC catalyst with phosphoric acid (3, 10:44–50) |

**Oil starters need the DMC route**, at least in this patent. A castor-oil grade is therefore a variant of both starter and catalyst.

**The soy-based polyol named in the issue is a different product:** its USLCI dataset lists no PO or EO. See the
[cross-check](#cross-check-with-uslci).

## Comparison with the screening datasets

The library has two estimates. **This brief changes neither.**

| Input per kg | `polyether-polyol` in `lci/open/polymers.yaml` | `polyether-polyol-propylene-oxide-glycerol` in `lci/open/chemicals-organics-b3.yaml` | Evidence here |
| --- | ---: | ---: | --- |
| PO, kg | 0.980 | 0.969 | 0.864 with EO; 0.975 without |
| EO, kg | 0 | 0 | 0.111. **Missing in both** |
| Glycerol, kg | 0.030 | 0.031 | 0.030. **Supported** |
| Steam heat, MJ | 1.05 | 1.44 | 1.28–1.42, estimates. **Right order** |
| Electricity, kWh | 0.125 | 0.100 | 0.03–0.04, estimates (1, 1b); 0.085, reported (18). **Lower, but unsettled** |
| Oxide loss | 1% | 0 | **OPEN**; 1.6 and 3.4% unexplained in the patent checks |

Two datasets for the same product should be merged when a process exists.

## Cross-check with USLCI

**For checking only. No design value comes from this section.**

**The current USLCI release was not read.** The Federal LCA Commons, which the issue links, answered every request with "403 Forbidden" on
2026-12-30. Two substitutes were read:

- **A public copy of the 2020 Q3 release** (19). Its two polyether polyol datasets cover the years 2002 to 2003. They are cradle-to-gate results:
  they list crude oil, gas and salt, not PO, EO or glycerol. They cannot check the recipe.
- **The 2022 report of the US industry average** (18), by the consultant that also made those datasets. It gives the plant step on its own.
  The report says that its public unit processes will go to USLCI (18, p. 2). We could not confirm that they are in the current release.

| Per tonne of flexible-foam polyol | This brief | US average (18, p. 59) | Difference |
| --- | ---: | ---: | ---: |
| PO, kg | 864.3 | 857 | +0.9% |
| EO, kg | 110.5 | 107 | +3.3% |
| Glycerol, kg | 29.9 | 28.2 | +6.0% |
| Sum, kg | 1,004.7 | 992.2 | +1.3% |

- **The recipe agrees within 6%**, although it was derived from a hydroxyl number and one patent grade. The US average mixes several grades.
- **It says nothing about oxide loss.** Its listed feeds add up to less than the product, so something is left out or rounded.
- **Air emissions of PO and EO** are given only as orders of magnitude: 0.001 and 0.0001 kg/t (18, p. 59). The older dataset has 0.40 and
  0.011 kg/t, but for the whole chain from raw materials (19).
- **Rigid grade:** the USLCI dataset names sucrose, a hydroxide catalyst and PO (19). That matches the variant above, but gives no recipe.
- **Soy-based polyol:** the USLCI dataset uses 0.909 kg of refined soy oil per kg and lists no PO or EO (19). So it is **not** a polyether made by
  this route, and it is no substitute for the bio-based starters above.

## Library links

Demands are for 30 kt/a.

| Link | Interface |
| --- | --- |
| **`propylene-oxide-1`** | PO, 25.9 of its 100 kt/a. It models 99.99 wt% with about 100 ppm of water. Limits for water and aldehydes are **OPEN** |
| **`propylene-oxide-sm-1`** | The same PO, 99.99 wt%, from a 300 kt/a plant with styrene as co-product. Its styrene could also feed polymer polyols |
| **`ethylene-oxide-1`** | EO, 3.3 of its 160 kt/a, 99.998 wt%. Transport and storage of EO decide where the plant can stand |
| **`glycerol-1`** | Starter, 0.90 of its 10 kt/a, 99.7 wt%. Its water must be removed in step 1 |
| **`polyester-polyols-1`** | Sister product, not a substitute: an adipate diol of OHN 55. Its batch structure can be reused |
| **`tdi-1`** | Partner in flexible foam. The polyol alone takes 87 kg of TDI per tonne at equal groups (*calculated*); water in the foam recipe takes more |
| **`mdi-1`** | Partner in rigid foam. Links to the rigid variant, not to the reference |
| **`polyurethane-recycling-1`** | Its recovered polyol would replace virgin polyol. Its scrap holds a 6,000 g/mol triol, so this grade is not its like-for-like comparison |
| `fatty-alcohol-ethoxylates-1` | **The template** for the reactor, oxide dosing and vent scrubber |
| `potassium-hydroxide-1`, `sulfuric-acid-1` | Small feeds: about 60 t/a of pure KOH and 54 t/a of pure acid |
| [Foam brief, #1007](1007-foams.md) and [prepolymer brief, #1516](1516-polyurethane-prepolymers.md) | Both wait for a polyether polyol. The foam brief uses OHN 48; see the sensitivity table |

## Emissions and hazards

**Not assessed.** The sources show:

| Topic | What is known | Gap |
| --- | --- | --- |
| PO | Flash point −37 °C, boils at 34 °C (11, p. 7); explosive at 1.7–37 vol% in air (11, p. 8) | Reactor inerting, relief sizing |
| EO | EPA calls it highly carcinogenic to humans (12b, p. 1) and explosive by nature (12c, p. 30) | Headspace limits, storage |
| Runaway reaction | Bases, acids and metal halides can start violent PO polymerisation (11, p. 9) | Trips, allowed oxide build-up |
| Vents | EO: 99.9% reduction or below 1 ppmv is one option in the 2026 US rule (12, PDF p. 36). Longer digestion counts as a control method (12, PDF p. 130) | kg/t **OPEN** for this route; US averages in the [cross-check](#cross-check-with-uslci) |
| Water | About 12 kg/t of condensate, plus scrubber liquor | Its load **OPEN** |
| Cake | 14 kg/t, about a third polyol, before filter aid | Disposal route **OPEN** |

## Open points

1. **Oxide loss** at plant scale, and residual PO and EO after digestion.
2. **Metered steam and electricity** for a batch plant with a filter, and whether reaction heat is recovered.
3. **Batch size, cycle and number of stages.**
4. **Filter aid** and the polyol it holds back.
5. **Nitrogen** for inerting and stripping.
6. **EO content** of a slabstock grade: 11 or 13.3% in (3), and unknown for the sold grades.
7. **Unsaturation** of an OHN 56 grade made by this recipe.
8. **Feed limits** for water and aldehydes.
9. **KOH or DMC:** the shares today.
10. **Plant permits:** read the Covestro South Charleston permit and fact sheet; confirm the catalyst and emissions at a named plant.
11. **Current USLCI release:** compare its unit process, if it has one, with the US average used here.
12. **Mixed block:** whether some PO is fed alone before the EO starts.
13. **Kinetics** of the PO addition and of allyl alcohol formation. None was read.

## Next tier

**Go ahead with a concept batch flowsheet.** The feeds are well supported and two waiting briefs need the product.

- Start from `fatty-alcohol-ethoxylates-1`. Add PO, a second stage, neutralisation and filtration.
- Set glycerol from the hydroxyl number, with unsaturation as an input.
- Keep oxide loss as a visible input, for example 0, 1.7 and 3.4%.
- Calculate cooling first. It decides batch size and cycle.
- Keep steam and electricity as marked estimates until plant data is found.
- Model the rigid grade second: it shares the reactor and skips the filter.

**Priority: raise from P3 to P2**, a proposal for the maintainer. It is the missing link between the PO, EO and glycerol entries and the
polyurethane products.

## Calculation

Run with Python 3.12, `thermo` 0.6.1 and `chemicals` 1.5.2. Values and methods are listed under source 16.

```python
from chemicals.elements import periodic_table as pt
from thermo import Chemical, IAPWS95Gas, IAPWS95Liquid
C, H, O, K, S = (pt[e].MW for e in "CHOKS")
PO, EO, GLY, SUC, W = 3*C+6*H+O, 2*C+4*H+O, 3*C+8*H+3*O, 12*C+22*H+11*O, 2*H+O
KOH, ACID, SALT = K+O+H, 2*H+S+4*O, 2*K+S+4*O
# 1. Patent charges of US 4,306,943 in g: glycerol, PO, EO, 85% KOH; measured hydroxyl number, unsaturation mol/kg
for name, g, p, e, k, ohn, u in (("Ex. 1", 92, 2500, 500, 7.5, 56.8, .028), ("Ex. 3 A", 4800, 145200, 30000, 850, 52, .028)):
    m, oh, water = g+p+e, 3*g/GLY, .85*k/KOH + .15*k/W
    print(name, "OHN", oh/m*1e3*KOH, "with KOH water", (oh+2*water)/m*1e3*KOH,
          "oxide missing", (m-oh/(ohn/KOH-u)*1e3)/(p+e))
print("acid per KOH", 2*9*.62/ACID/(7.5*.85/KOH), 2*1020*.62/ACID/(850*.85/KOH))
# 2. Balance per 1,000 kg of product with 0.016% water; work-up charges per 3,092 g of Example 1
def ref(ohn=56., eo=.11, u=.028):
    made = (1000-.16)/(1-15/3092); g = (ohn/KOH-u)/3
    r = dict(gly=g*GLY*made/1e3, eo=eo*made); r["po"] = made-r["gly"]-r["eo"]
    for x, q in dict(koh=7.5, water=30, acid=9, hydrate=3, silicate=15).items(): r[x] = q/3092*made
    k = .85*r["koh"]/KOH
    out = dict(product=1000, dry=k*W+.15*r["koh"], vac=r["water"]+.38*r["acid"]-.16, salt=k/2*SALT,
               hydrate=r["hydrate"], silicate=r["silicate"], polyol=r["silicate"])
    return r, out, made, ohn/KOH/(g+u), 1e3/(g+u)
r, out, made, f, mn = ref()
print(r, sum(r.values()), out, sum(out.values()), "made", made, "f", f, "Mn", mn)
for a in (dict(ohn=48.), dict(eo=.133), dict(eo=500/3092), dict(eo=0.), dict(u=.061), dict(u=0.)):
    q = ref(**a); print(a, {x: round(q[0][x], 1) for x in ("gly", "po", "eo")}, "f", q[3])
print("100 ppm water in PO, OHN +", r["po"]*1e-4/W*2/made*1e3*KOH, "OHN 250 triol", made*(56/KOH-.028)/(250/KOH))
# 3. Heat, MJ/t
def cp(n):
    h = Chemical(n).HeatCapacityLiquid; h.method = "ROWLINSON_POLING"
    return sum(h.T_dependent_property(298.65+i) for i in range(100))/100/Chemical(n).MW
print("PO heat in the Dow patent, kJ/kg", 32000*1.05506/.0283168/830)  # 830 kg/m3 from source 11
def duty(po, eo, dh=88):
    q = po*1.5 + eo*dh/EO
    return q, q - .1*(po*cp("propylene oxide") + eo*cp("ethylene oxide"))
mix, cap = .05*made, .06*made
heat, net = duty(r["po"], r["eo"])
print("EO mixed", mix, "cap", cap, "EO in mixed feed, %", 100*mix/(mix+r["po"]))
print("mixed step", duty(r["po"], mix), "cap", duty(0, cap), "EO heat", r["eo"]*88/EO, "extra at 92", r["eo"]*4/EO)
print("MW, 90 t: mixed step in 6 h", 90*duty(r["po"], mix)[1]/3600/6, "cap in 2 h", 90*duty(0, cap)[1]/3600/2)
dh = (IAPWS95Gas(T=393.15, P=1333.22, zs=[1]).H() - IAPWS95Liquid(T=298.15, P=101325., zs=[1]).H())/W
print("released", heat, "net", net, "evaporation", (out["dry"]+out["vac"])*dh/1e3, "at kJ/kg", dh, "warming", made*2.1*.03)
print("cp", cp("propylene oxide"), cp("ethylene oxide"))
print("mean MW", 3.75*net/3600, "feeding MW", 90*net/3600/8, "rise K", .05*1500/2.1, "TDI", 56/KOH*174.159/2)
# 4. Rigid variant, US 4,521,548 Example 3, lb
g, s, p = 7.5, 13, 60; m, oh = g+s+p, 3*g/GLY+8*s/SUC
print("OHN", oh/m*1e3*KOH, "f", oh/(g/GLY+s/SUC), [1e3*x/m for x in (g, s, p)], "formic per KOH", 90/46.025/(40/KOH))
```

## Sources

Read on 2026-12-30, in the parts named. Facts are restated in our own form; no text, table or figure is copied.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | T. Block, S. Gamboa Palacios, T. van Dril, [Decarbonisation options for large volume organic chemical production, Shell Pernis](https://www.pbl.nl/downloads/pbl-2020-decarbonisation-options-for-large-volume-organic-chemical-production-shell-pernis-4274pdf), PBL and TNO, 2020; (1b) H. Eerens, D. van Dam, [the same for Dow Terneuzen](https://www.pbl.nl/downloads/pbl-2022-decarbonisation-options-for-large-volume-organic-chemicals-production-dow-terneuzen-4883pdf), 2022. Polyol sections; printed page numbers | Plants, energy estimates, loss estimate | Parts may be reproduced if the source is stated |
| 2 | [US 4,306,943](https://patents.google.com/patent/US4306943A/en), Dai-ichi Kogyo Seiyaku, 22 December 1981. Examples 1 to 3 and Table 1, read on the page scan | Recipe, work-up, analyses, unsaturation | US patent text † |
| 3 | [US 10,323,212 B2](https://patents.google.com/patent/US10323212B2/en), Covestro, 18 June 2019. Columns 9 to 12 | Reference grade, DMC route, oil starters | US patent text † |
| 4 | [US 9,051,412 B2](https://patents.google.com/patent/US9051412B2/en), Bayer MaterialScience, 9 June 2015. Column 18, general procedure | Operating conditions | US patent text † |
| 5 | [US 5,010,187](https://patents.google.com/patent/US5010187A/en), Dow, 23 April 1991. Examples and Table I | Unsaturation with KOH | US patent text † |
| 6 | [US 9,012,695 B2](https://patents.google.com/patent/US9012695B2/en), Huntsman, 21 April 2015. Column 5 | Drying conditions | US patent text † |
| 7 | [US 5,962,749](https://patents.google.com/patent/US5962749A/en), Bayer, 5 October 1999. Example 7 | Short triol as starter | US patent text † |
| 8 | [US 4,122,035](https://patents.google.com/patent/US4122035A/en), BASF Wyandotte, 24 October 1978. Columns 2 to 4 | Polyol held in the filter cake | US patent text † |
| 9 | Covestro, [Arcol F-3022](https://solutions.covestro.com/en/products/arcol/arcol-f-3022_05493811-13016920), product page | A sold slabstock grade | No open licence; single facts |
| 10 | Harke Group, [polyol product range](https://cdnc.heyzine.com/flip-book/pdf/67c9465c89a5f6c42d25ec2eb83d35d603aab03f-1.pdf), grade 56-3 | A sold grade and its limits | No open licence; single facts |
| 11 | Cefic, [Guidelines for the distribution of propylene oxide](https://www.petrochemistry.eu/wp-content/uploads/2019/03/CEFIC-PO_GuidelinesForTheDistributionOf-BROCH_V02-18032019.pdf), March 2019 | Heat of polymerisation and liquid density of PO, both printed on p. 8; hazards | No open licence; single facts |
| 12 | US EPA, [final rule on polyether polyols production](https://public-inspection.federalregister.gov/2026-05261.pdf), 2026, pre-publication copy; (12b) [fact sheet of the proposal](https://www.epa.gov/system/files/documents/2024-12/fact-sheet_pepo_proposal.pdf), 2024; (12c) [basis and purpose document](https://19january2021snapshot.epa.gov/sites/static/files/2015-06/documents/poly_bp.pdf), May 1997, printed page numbers | Plant count, emission limits, hazards | US government documents |
| 13 | [US 8,912,364 B2](https://patents.google.com/patent/US8912364B2/en), Dow, 16 December 2014. Column 18 | Check of the PO heat | US patent text † |
| 14 | [40 CFR 711.6](https://www.ecfr.gov/current/title-40/section-711.6), paragraph (a)(1) | Polymers are not reported | US government work |
| 15 | [US 4,521,548](https://patents.google.com/patent/US4521548A/en), Dow, 4 June 1985. Example 3 | Rigid variant | US patent text † |
| 16 | C. Bell and contributors, [`thermo`](https://github.com/CalebBell/thermo) 0.6.1 and [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2. Liquid heat capacities of PO and EO, mean of 25 to 125 °C, by `ROWLINSON_POLING` (Poling, Prausnitz and O'Connell, *The Properties of Gases and Liquids*, 5th ed.), from the package's `HEOS` critical constants and `HEOS_FIT` gas heat capacities, which it describes as fits to equations of state calculated with REFPROP; it does not name the equation for PO. Water by IAPWS-95 (Wagner and Pruß, 2002); atomic masses. None of the underlying works was read here | Heat capacities, heat of evaporation | MIT for the code; single values, facts only ([ADR 0037](../adr/0037-package-property-values-are-single-facts.md)) |
| 17 | T. Zahnd and others, [Modeling and safe operation of fatty alcohol ethoxylation in a continuous flow calorimeter](https://doi.org/10.1021/acs.oprd.5c00362), *Organic Process Research & Development*, 2026; [open copy](https://irf.fhnw.ch/handle/11654/55675). PDF pages 4, 5, 8 and 9 | Heat of the EO reaction | CC BY 4.0 |
| 18 | Franklin Associates for the American Chemistry Council, [Cradle-to-gate life cycle analysis of polyether polyol for flexible foam polyurethanes](https://www.americanchemistry.com/content/download/13011/file/Cradle-to-Gate-Life-Cycle-Analysis-of-Polyether-Polyol-for-Flexible-Foam-Polyurethanes.pdf), December 2022. Printed pages 2, 58 and 59 (PDF pp. 7, 63 and 64) | Cross-check of recipe and electricity | No open licence; single facts |
| 19 | NREL, U.S. Life Cycle Inventory Database, 2020 Q3 release, in a [public copy on GitHub](https://github.com/bkuczenski/USLCI_2020Q3R2/tree/d78d3331724696538c90e6dab2e4b03a319932be) that is not run by NREL. Datasets `44a82a4a-95fd-3c31-9829-cf0763dd3a93` (flexible), `7095d0dc-7ae2-3d72-845e-9158ad075fc1` (rigid) and `0d1d9f2b-1295-328a-82a0-1f43b135007b` (soy) | Cross-check only | The datasets are marked as not under copyright and open to everybody; single facts |
| 20 | West Virginia DEP, [list of Title V permits](https://dep.wv.gov/daq/permitting/titlevpermits/Pages/default.aspx), entry Covestro LLC, South Charleston, 039-00102 | That a permit exists; the permit was not read | State government page; facts only |
| 21 | Texas TCEQ, [statement of basis, permit O2203](https://www.tceq.texas.gov/assets/public/permitting/air/publicnotice/39097sob.pdf), Dow Texas Operations Freeport, 13 February 2026 | Permit evidence | State government document; facts only |
| 22 | E. R. Carpenter, L.P., [renewal application, permit 123305](https://www.tceq.texas.gov/assets/public/permitting/air/reports/applications/403314-ac.pdf), project 403314, January 2026, as published by TCEQ | Permit evidence | No open licence; single facts |

† The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) say that patent text is typically not under copyright, apart
from marked exceptions. Whether a patent is still in force was not checked, nor was freedom to operate.

**Not used:**

- The two Ullmann articles named in the issue. They were not opened.
- The [EU polymers BREF](https://aida.ineris.fr/sites/aida/files/documents-bref/pol_bref_1006.pdf), October 2006 draft. A text search found no polyether polyols in it.
- An [LCA of CO₂-based polyols](https://doi.org/10.1039/c4gc00513a) under CC BY 3.0. The publisher's site refused access. It may hold energy data for conventional polyols.
