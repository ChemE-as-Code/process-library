---
stage: design-brief/v1
issue: 1164
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: polymers
family_note: ''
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
# Thermoplastic polyurethane (TPU)

[Issue #1164](https://github.com/ChemE-as-Code/process-library/issues/1164) · P3 · Coverage tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174) · **Unreviewed. Calculation maturity is not assessed.** No process ID is reserved and no design is approved.

Letters in brackets refer to the [source register](#sources-and-reuse). **ASSUMED** marks a value chosen here, **OPEN** a value not yet sourced and *calculated* our own arithmetic.

## Decision

**Make a polyester TPU of Shore A 85 from 4,4′-MDI, poly(butylene adipate) diol and 1,4-butanediol, all fed together (one-shot) to a co-rotating twin-screw reaction extruder.**

- **It has a complete feed record.** Comparative Example 2 of [A] gives all three feed rates, the polyol's hydroxyl number, the extruder diameter, temperatures, an ageing step and the measured hardness.
- **The library nearly makes the feeds.** `polyester-polyols-1` supplies an adipate diol with almost the same hydroxyl number (55.2 against 56.1 mg KOH/g). A polyether grade would need PTMEG, for which only a [brief](1677-ptmeg.md) exists.
- **The route is industrial.** Bayer named the extruder and belt processes as the two best known and said both were in industrial use [E, col. 1]. No source read ties this exact grade to a named plant, so its deployment stays **unverified**.

The recipe is the patent's comparison case, not its invention. It bloomed in damp heat and scored below the invention on demoulding and texture [A, Tables 2–3]. It is a plain reference grade, not a recommended interior-trim material.

| Alternative | What changes | Why not first |
| --- | --- | --- |
| Belt process | A prepolymer is mixed with the short diol, cured on a belt heated up to 130 °C, then size-reduced and heated. Making the prepolymer takes 1–2 h [E, col. 1] | No weighed recipe with throughput was found |
| Prepolymer in line, then extruder | Polyol and MDI react in a tube before butanediol joins in the extruder; run at about 660 kg/h in an 83 mm machine [H] | Extra reactor; useful as a later variant |
| High-shear premixing extruder ahead of the main one | Fewer specks in the product, 850–1,000 kg/h [B, Examples 2–3] | Second machine; same recipe and balance |
| Polyether grade (PTMEG 1000) | 36.17 MDI, 55.81 polyol and 8.02 butanediol by mass [B, Examples 5–6] | No library polyol; hardness OPEN |

## Overlap with the library

| Existing work | Relation |
| --- | --- |
| `mdi-1` | Supplies monomeric MDI, but as an isomer mixture. Separation of pure 4,4′-MDI is not modelled there, and this process needs it |
| `polyester-polyols-1` | Supplies a poly(ethylene-co-butylene adipate) diol, not the pure butylene adipate of [A]. Hardness must be confirmed for the swap |
| `1-4-butanediol-1` | Supplies the chain extender. Its water content needs a limit |
| `tdi-1` | Not used. TDI is not the diisocyanate of this grade |
| [#1516 prepolymers](1516-polyurethane-prepolymers.md) | Sells a liquid with free NCO groups, made with a large MDI excess. Here NCO and OH are nearly equal and the product is a finished solid polymer |
| [#1517 dispersions](1517-polyurethane-dispersions.md) | Aliphatic polyurethane-urea particles in water. No water phase or diamine here |
| [#1149 foams](1149-polyurethane-foam.md) | Crosslinked and blown. TPU is linear, and gas is a defect |
| `polyurethane-thermoplastic` in `lci/open/polymers.yaml` | Tier-0 screening record with an ASSUMED polyether recipe. [Compared below](#check-against-the-library-screening-record) |

## Boundary and basis

- **Functional unit:** 1,000 kg of dried TPU pellets at the plant gate, on a dry basis, packaging mass excluded (ASSUMED).
- **Inside:** feed drying and metering, reaction, pelletising, drying, ageing, wax addition, packing, and collection of vents and scrap.
- **Outside:** making MDI, polyol and butanediol; pigment compounding; moulding; off-site scrap treatment.
- **Scale:** one line at the 400.8 kg/h of [A]. At an ASSUMED 8,000 h/a this is about 3,200 t/a (*calculated*). For comparison, the first phase of a TPU site announced by Covestro was about 30,000 t/a [F], without naming the reactor type.

## Process

1. **Prepare feeds.** Dry the polyol and butanediol under vacuum (conditions OPEN). Hold the polyol at 78–82 °C, butanediol at 58–62 °C and MDI at 43–47 °C [A, col. 7]. Blend additives and catalyst into the polyol (ASSUMED).
2. **React.** Meter all three streams into a 92 mm twin-screw extruder. Set 200–230 °C in the reaction section and 150–230 °C downstream [A, col. 7]. Residence time in this machine is OPEN. A 53 mm machine took 0.8–2.5 min at 30–100 kg/h [D, col. 15].
3. **Pelletise under water** and spin off the water. [A] does not name its pelletiser. This step comes from [B, Example 1], a similar recipe at 850 kg/h.
4. **Dry** at 80–90 °C [B, Example 1]. A related BASF line dries in a fluidised bed at 90–110 °C for 5–10 min to below 0.03 wt% water [C, col. 6]. Use that as the moisture target.
5. **Age** for 2 h at 118–122 °C [A, col. 7], so that hard segments can order. The alternative is 15 h at 80 °C [C, col. 6]. *Calculated* pellet hold-up at 400.8 kg/h is 0.8 t for the first and 6.0 t for the second.
6. **Add wax, cool, screen and pack** in moisture-tight bags or boxes (ASSUMED).

## Recipe check: isocyanate index

The index is NCO groups divided by OH groups. MDI (250.256 g/mol) carries two NCO, equal to 33.58 wt% NCO. Butanediol (90.122 g/mol) carries two OH. For a polyol, mol OH per kg is the hydroxyl number divided by 56.106.

Reference recipe [A, col. 7, Comparative Example 2], all molar values *calculated*:

| Feed | kg/h | Basis | mol/h of groups |
| --- | ---: | --- | ---: |
| Poly(butylene adipate) diol, about 2,000 g/mol | 250.8 | 56.1 mg KOH/g | 250.8 OH |
| 1,4-Butanediol | 31.2 | 2 OH per molecule | 692.4 OH |
| MDI | 118.8 | 2 NCO per molecule | 949.4 NCO |
| **Total** | **400.8** | | **index = 949.4 / 943.2 = 1.007** |

The molar mass is *calculated* from the hydroxyl number with two OH per chain. Butanediol to polyol is 2.76 mol/mol. **Hard-segment fraction, counted as all MDI plus butanediol, is 150.0 / 400.8 = 37.4 wt%.** Counting only butanediol and the MDI that pairs with it gives 29.4 wt%.

Other weighed recipes give a similar index, which supports the reading of the feed data (*calculated*):

| Recipe | Index | MDI + butanediol, wt% |
| --- | ---: | ---: |
| [A] Comparative Example 1, polyol of 112.2 mg KOH/g, also Shore A 85 | 0.987 | 41.1 |
| [B] Examples 1–4, adipate of about 2,450 g/mol | 1.012 | 33.0 |
| [B] Examples 5–6, PTMEG of about 1,000 g/mol | 0.998 | 44.2 |
| [D] Example 1a, adipate of 51.65 mg KOH/g | 1.035 | 32.8 |

**Small errors matter.** Near an index of 1, chain length is very sensitive to the ratio.

- One unit of polyol hydroxyl number moves the index by about 0.5%. Using the library polyol at 55.2 without re-metering raises it from 1.007 to 1.011.
- Water uses two NCO per molecule. At 0.04 wt% water in the polyol, a level reported for adipate polyols (`polyester-polyols-1`, SRC-3), the index falls from 1.007 to 0.995 and 0.6 kg of CO₂ forms per tonne of polymer.
- MDI metering error passes straight through: 1% in feed is 1% in index.

So meter by mass, correct each polyol lot for its hydroxyl number, acid number and water, and trim MDI on melt pressure or viscosity.

## Material balance per 1,000 kg of pellets

[A] says that antioxidant, hydrolysis stabiliser and UV stabiliser were added, but not how much. The package below is therefore ASSUMED:

- **Hydrolysis stabiliser and pellet wax** (ethylene bis-stearamide) at the proportions of [B, Examples 1–4]: 0.53 parts per 100 and 0.05 wt%.
- **Catalyst** at 10 ppm of tin(II) dioctoate, also from [B]. The patent does not state the ppm basis; total mass is assumed. [A] names no catalyst for this step.
- **Antioxidant** at 0.2 wt%. [A, col. 6] gives a wide range of 0.05–3 parts.
- **UV stabiliser** left out: natural, unpigmented grade.

Polymer is then 992.19 kg, split in the proportions of the reference recipe. **Start-up, purge and off-size scrap is ASSUMED at 1% of gross output;** the real rate is OPEN. All values are *calculated* from these inputs.

| In | In the pellets, kg | Gross feed with 1% scrap, kg |
| --- | ---: | ---: |
| Polyester diol | 620.86 | 627.13 |
| MDI | 294.09 | 297.06 |
| 1,4-Butanediol | 77.24 | 78.02 |
| Hydrolysis stabiliser | 5.30 | 5.35 |
| Antioxidant | 2.00 | 2.02 |
| Wax | 0.50 | 0.51 |
| Catalyst | 0.01 | 0.01 |
| **Total** | **1,000.00** | **1,010.10** |

**Out:** 1,000.00 kg of pellets and 10.10 kg of scrap. **Residual: zero before rounding.** The polyaddition releases no by-product, so this only shows that the arithmetic is consistent. It takes scrap at pellet composition and leaves out:

- water dried from the feeds, and the pelletiser water that is evaporated (OPEN)
- pellet moisture, at most 0.3 kg at 0.03 wt%
- CO₂ from residual feed water, about 0.6 kg in the case above
- MDI vapour and fines (OPEN).

Clean scrap can be ground and reprocessed [D, col. 13]. The base case sends it out, because the permitted regrind share is OPEN.

## Energy

- **Extruder.** [D, col. 15] reports a net specific energy of 0.05–0.15 kWh/kg, or 50–150 kWh/t, on a 53 mm machine at 30–100 kg/h. That is a 1976 patent and a small machine. The value for 92 mm at 400 kg/h is OPEN, as are motor losses.
- **Reaction heat.** No readable measurement for MDI with these diols was found, so the value is **OPEN**. With an ASSUMED 80 kJ released per mol of urethane and 2,335 mol of OH per tonne, it is about 187 MJ/t (52 kWh/t). Each 10 kJ/mol of error is 23 MJ/t.
- **Consequence** (*calculated*, ASSUMED heat capacity 2.0 kJ/kg K). The reaction alone would heat the mix by about 93 K, and the screw by another 90–270 K. Feeds enter at about 66 °C on a mass average. Without cooling, even the low end reaches about 249 °C, above the 200–230 °C setpoint. The barrel therefore needs **net cooling** at steady state, and heating mainly at start-up.
- **Everything else** is OPEN: feed melting and drying, vacuum, pelletiser water loop, pellet dryer, ageing silo and conveying.

## Check against the library screening record

| Per kg of TPU | Screening record | This brief, gross |
| --- | ---: | ---: |
| MDI, kg | 0.3535 | 0.297 |
| 1,4-Butanediol, kg | 0.101 | 0.078 |
| Polyol, kg | 0.5555, polyether | 0.627, polyester |
| Electricity, kWh | 0.4, whole line, ASSUMED | 0.05–0.15, extruder net only |

The record describes a harder polyether mix, with 45% MDI plus butanediol against 37% here. The two electricity figures have different scopes, so the gap is neither a saving nor a contradiction. This brief does not change the record.

## Hazards and emissions

- MDI is a respiratory and skin sensitiser. Enclose melting and metering, and extract the feed throat, die and any melt spill.
- Hot TPU can split back to isocyanate and alcohol. Limit melt temperature and time, and extract at start-up and purge.
- Water in a closed MDI tank makes CO₂ and pressure. Use dry nitrogen and size relief for water ingress.
- Pellet fines are combustible dust. Pelletiser water needs fines removal before discharge.
- No plant permit with TPU emission rates was found, so all emission factors are OPEN.

## Open points and next step

1. Hardness and melt flow with the library's ethylene/butylene adipate diol in place of butylene adipate.
2. A source for 4,4′-MDI, since `mdi-1` stops at the isomer mixture.
3. Heat of reaction and kinetics at 200–230 °C, including the reverse reaction.
4. Metered electricity by unit, residence time and barrel cooling duty on a production-size line.
5. Start-up, purge and screen-change scrap, and the regrind share allowed.
6. Water and acid limits for the polyol, water limit for butanediol, and the additive package.

If the brief is accepted, the next deliverable is a block flow diagram with a fixed-conversion reactor, the recipe above and index as an input. The belt process can follow as a second reactor option.

## Sources and reuse

Patents A–E and H were read on 2026-12-30. Their facts are used in our own words and arithmetic; no text, table or figure is reproduced, no open licence is assumed and no right to practise is implied.

| Ref | Source | Used from |
| --- | --- | --- |
| A | [US 10,556,982 B2](https://patents.google.com/patent/US10556982B2/en), Hyundai Motor, 2020 | Col. 6 (additive ranges); col. 7 (extruder, temperatures, ageing, Comparative Examples 1–2); Tables 2–3 and col. 11 (performance) |
| B | [US 8,287,788 B2](https://patents.google.com/patent/US8287788B2/en), BASF, 2012 | Col. 5–6, Examples 1–6 |
| C | [US 6,538,075 B1](https://patents.google.com/patent/US6538075B1/en), BASF, 2003 | Col. 6, opening of the Examples. Drying and annealing only; its product is a modified TPU |
| D | [US 3,963,679](https://patents.google.com/patent/US3963679A/en), Bayer, 1976 | Col. 13 (regrind, Example 1a); col. 15 (throughput, residence time, energy) |
| E | [US 5,795,948](https://patents.google.com/patent/US5795948A/en), Bayer, 1998 | Col. 1, background |
| F | [Chemical Engineering, 23 February 2023](https://www.chemengonline.com/covestro-to-build-its-largest-tpu-site-in-china/), Covestro's Zhuhai site | Announced capacity only. Copyright article; start-up not checked |
| G | This repository: `processes/polyester-polyols-1/DESIGN.md`, `processes/mdi-1/DESIGN.md`, `lci/open/polymers.yaml` | Hydroxyl number, polyol water, MDI isomers, screening record. CC BY 4.0 |
| H | [US 5,567,791](https://patents.google.com/patent/US5567791A/en), Bayer, 1996 | Example with tubular prepolymer reactor and ZSK 83 kneader |

The Ullmann articles named in the issue were not read for this brief. Carbon Minds is a discovery lead only. No value from either is used.
