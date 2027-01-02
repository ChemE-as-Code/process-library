---
stage: design-brief/v1
issue: 1218
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: industrial formulation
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
# Polyurea (two-component spray system, sold in drums)

[Issue #1218](https://github.com/ChemE-as-Code/process-library/issues/1218) · P3 · trackers
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) and
[#306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Recommendation: model the factory that makes and drums the two liquids, not the spraying.** One liquid is an MDI prepolymer
with free isocyanate groups. The other is a blend of amines. The polymer itself forms only when a contractor sprays them together.

- **One tonne of the matched pair takes about** 268 kg of MDI, 233 kg of polyether diol, 314 kg of polyether amines, 131 kg of an
  aromatic diamine, 51 kg of titanium dioxide and 4 kg of silane (*calculated*, before losses).
- **The recipe holds up:** the isocyanate content calculated from the charge is 16.0 wt%, against 15.7 wt% measured in the patent.
- **Largest gaps:** no library process makes the polyether amines or the aromatic diamine. Losses, heat of reaction, plant energy and
  capacity are not sourced for this product.

This is a proposed, unreviewed discovery brief, not a design. Calculation maturity is **not assessed** and no process ID is reserved.

Numbers in parentheses point to the [sources](#sources). For patents, 5:40–51 means column 5, lines 40 to 51.
**ASSUMED** marks our own choice, **OPEN** a gap, and *calculated* our own arithmetic. t is a metric tonne.

## Which gate

| | Making the two components | Spraying on site |
| --- | --- | --- |
| What is sold | Drums of liquid A and liquid B | A coated roof, tank or floor |
| What happens | One prepolymer reaction, then blending and filling | Heating, high-pressure mixing in the gun, reaction on the surface within seconds |
| Natural unit | 1 t of the matched pair | 1 m² at a stated thickness |
| What sets the inventory | The recipe | The job: thickness, overspray, surface preparation, primer, heating time |
| Decision | **Selected** | **Out of boundary** |

**Why not the spraying?** Its result depends on the job more than on the product. Two producers' declarations put the electricity for
installation at 1.38 kWh/kg (4, p. 10) and 0.03 kWh/kg (5, p. 6), a factor of 46 (*calculated*). The higher figure rests on
a 5.5 kW machine running for 15 minutes (4, p. 10). A coating entry could later use this product as its feed.

**Evidence that the components are sold:**

- ISOMAT (Greece) declares three spray products, two of them pure polyurea. It describes weighing, mixing and filling into steel drums
  (4, pp. 5–6 and 9).
- Mapei declares a pure polyurea made at Robbiano di Mediglia, Italy, with both components in 225-litre drums (5, p. 4).
- Neither declaration mentions a prepolymer reactor. **Whether a named plant makes its own prepolymer or buys it is OPEN**, so deployment of
  the full selected route stays unverified. We found no permit file for such a plant.

## Chemistry and names

In this brief **A is the isocyanate side and B the amine side**, as in (1, 2:27–38). The BASF patent (2) uses the letters the other way round.

| Part | Reference choice | Role |
| --- | --- | --- |
| Isocyanate | MDI, in two isomer mixtures | Gives the free NCO groups |
| Polyether diol | Polyoxypropylene diol, hydroxyl number 56 (1, 5:42–44) | Soft segment of A |
| Polyether amines | JEFFAMINE D-2000, a diamine of 2,000 g/mol (1, 4:23–26), and T-5000 | Soft segment of B |
| Chain extender | ETHACURE 100, diethyltoluenediamine as an 80:20 isomer mixture (1, 4:27–30) | Hard segment of B |

- **In the factory:** R–NCO + HO–R′ → R–NH–CO–O–R′, a urethane. Nothing is split off.
- **On site:** R–NCO + H₂N–R″ → R–NH–CO–NH–R″, the urea that names the product.
- **So the A side is a polyurethane prepolymer.** A "pure" polyurea can still hold urethane groups. "Hybrid" is used when polyether polyol
  is also added to the B side (1, 3:23–27). The reference has none there.

## Boundary and basis

**Functional unit: 1,000 kg of matched liquids, 500 kg of A and 500 kg of B, in closed drums, without the drums.**

- **In:** MDI, polyether diol, polyether amines, chain extender, silane, titanium dioxide, nitrogen, heat, cooling, power, drums.
- **Inside:** diol drying, prepolymer reaction, back-blending, B-side blending, sampling, drumming, vent treatment.
- **Outside:** making the feeds, transport, surface preparation, primer, spraying, cure and disposal.

### What 1:1 by volume means in mass

Spray machines are set for equal **volumes**: 1:1 is preferred in (1, 3:49–51) and fixed in a sold product (6, p. 2). The mass ratio
follows from the densities, so it changes with the product.

| Product | Density A, kg/L | Density B, kg/L | A:B by mass at 1:1 by volume |
| --- | ---: | ---: | ---: |
| ISOMAT-PUA 1360, pure polyurea (4, p. 6) | 1.06 | 1.06 | 1.00 (*calculated*) |
| ISOMAT-PUA 2230, pure polyurea (4, p. 6) | 1.11 | 1.04 | 1.07 (*calculated*; its sheet prints 1:1 by weight) |
| ITW Polyurea 2000 (6, p. 1) | not given | not given | 1.12 (printed) |
| Huntsman patent, Example 1 (3, 8:39–47) | not given | not given | 1.12 (printed) |

**The reference uses 1.00.** Both densities of 1.06 kg/L are **ASSUMED** to apply to the recipe below, whose own densities are not reported.
At 1.06 kg/L the functional unit is 943 L, or 472 L of each side (*calculated*).

## Process

| Stage | Conditions and target | Status |
| --- | --- | --- |
| 1. Receive and store | Molten or liquid MDI under dry gas. The B side needs tanks for two amines and the extender | Conditions **OPEN** |
| 2. Dry the diol | Water limit and vacuum | **OPEN** |
| 3. React the diol with the first MDI | 80 °C for 2 h in a batch reactor (2, 9:9–11) | From a similar MDI and diol pair; **ASSUMED** to transfer |
| 4. Check the intermediate | 10.0 wt% NCO (*calculated*). The patent's usual range is about 5–13% (1, 2:54–56) | No measured value |
| 5. Back-blend with the second MDI | Final NCO 15.7 wt%, about 898 cP at 25 °C (1, 5:48–50) | Temperature and time **OPEN** |
| 6. Blend the B side | Amines, extender and silane, then disperse the pigment | Order **ASSUMED**; energy and time **OPEN** |
| 7. Filter and drum | Both sides, dry gas over A | Filter size and losses **OPEN** |

**Why two MDI additions?** A prepolymer made with nearly pure 4,4′-MDI gave the best coatings but tended to crystallise at room
temperature. Adding MDI rich in the 2,4′ isomer afterwards gives a stable liquid (1, 4:1–18). The patent calls the general method,
a low-NCO prepolymer blended with MDI rich in 2,4′, the industry's preferred one (1, 1:36–46).

Capacity, batch size, number of vessels and operating hours are **OPEN**.

## Material balance

The recipe is Prepolymer III with its B side, from Example 2 of the Huntsman patent (1, 5:40–51 and 6:9–16). It reports a sprayed coating
with 3,195 psi tensile strength (1, Table II). The patent gives no scale or losses.

**Per 1,000 kg of matched product** (*calculated*, 500 kg of each side, no losses)

| Side | Material | Share of side, wt% (1) | kg |
| --- | --- | ---: | ---: |
| A | MDI, 10% 2,4′ and 90% 4,4′ | 28.09 | 140.45 |
| A | Polyoxypropylene diol | 46.50 | 232.50 |
| A | MDI, half 2,4′ and half 4,4′ | 25.41 | 127.05 |
| B | Polyether diamine D-2000 | 52.30 | 261.50 |
| B | Polyether triamine T-5000 | 10.46 | 52.30 |
| B | Diethyltoluenediamine | 26.15 | 130.75 |
| B | Silane A-187 | 0.84 | 4.20 |
| B | Titanium dioxide | 10.25 | 51.25 |
| | **Total in** | | **1,000.00** |
| | **Product out** | | **1,000.00** |
| | **Residual** | | **0.00** |

**The zero residual proves nothing.** Each recipe adds up to 100% and we assume no losses. These rows are still missing:

| Stream | Value | Note |
| --- | --- | --- |
| Off-specification product, heels, filter waste | **OPEN** | Spray-foam plants report 10.7 kg of waste per tonne of their polyol blend, of which 6.2 kg is recycled (7, Table 3-3; sum *calculated*) |
| Water removed from the diol | **OPEN** | |
| Vents, and what the vent treatment uses | **OPEN** | |
| Nitrogen or dry air | **OPEN** | |
| Cleaning agent | **OPEN** | |
| Steel drums | 61.5 kg/t as a comparison (4, p. 7) | Weighted average of three products, not this recipe. Not in the total |

### Checks

| Check | Calculated | Reported |
| --- | ---: | ---: |
| NCO in the final A side | 16.0 wt% | 15.7 wt% (1, 5:48–49) |
| NCO in the A side of Example 1, another recipe | 15.1 wt% | 15.1 wt% (1, 4:50–60) |
| 2,4′-MDI in the whole A side | 15.5 wt% | 15.5 wt% (1, 5:50–51) |
| Isocyanate index of the BASF recipe, at 109 parts to 100 by mass | 107 | 104 (2, 9:28–32) |

- **Arithmetic for the first row, per 100 g of A.** MDI brings (28.09 + 25.41) / 250.25 × 2,000 = 427.6 mmol of NCO. The diol takes
  46.5 × 56 / 56.106 = 46.4 mmol. That leaves 381.2 mmol, or 381.2 × 42.017 / 1,000 = 16.0 g.
- **The gap of 0.3 points is unexplained.** Water in the diol, side reactions or the accuracy of the analysis could each cause it.
- **The BASF check** uses 51% MDI and 49% of a diol with hydroxyl number 59 (2, 8:63–9:1). Its amines have amine numbers of 57 and 247
  (2, 8:38–40 and 8:53–56). The patent does not say how it calculated 104.

### Sensitivity to the mass ratio

The index is the number of NCO groups per amine group, times 100. The amine side brings 352 mmol per 100 g: 52.3 from D-2000, 6.3 from
T-5000 and 293.4 from the extender. This **ASSUMES** ideal molar masses and three amine groups on T-5000 (5,000 g/mol).
The A side brings 373.7 mmol per 100 g, from the measured 15.7%.

| A:B by mass | Index | A, kg | B, kg | All MDI, kg | Extender, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| **1.00, reference** | **106** | **500.0** | **500.0** | **267.5** | **130.8** |
| 1.07, densities of PUA 2230 | 113 | 516.3 | 483.7 | 276.2 | 126.5 |
| 1.12, as sold by ITW | 119 | 528.3 | 471.7 | 282.6 | 123.3 |

The patent gives an index range of 90 to 115 (1, 3:55–57). So a ratio of 1.12 belongs to other recipes, not to this one. The density
of both sides is therefore the first thing to measure or source.

### Is this recipe like a sold product?

ISOMAT gives ranges for a weighted average of its three products, one of which is a hybrid (4, p. 7).

| Part, kg per kg of its own side | This recipe | ISOMAT range |
| --- | ---: | ---: |
| MDI in A | 0.54 | 0.30–0.60 |
| Polyether polyol in A | 0.47 | 0.40–0.70 |
| Polyether amine in B | 0.63 | 0.35–0.55 |
| Diamine in B | 0.26 | 0.10–0.30 |
| Polyether polyol in B | 0 | 0.15–0.35 |
| Titanium dioxide in B | 0.10 | 0.05–0.10 |

We read the ranges as shares of each side (**ASSUMED**; the table says "product/component"). The A side fits. The B side differs mainly
because the average includes polyol, which this recipe does not have.

## Energy

**All OPEN for polyurea.** We found no plant figure for steam, cooling, power or nitrogen.

- **Closest comparison:** plants that blend and drum the polyol side of spray foam use 62 kWh of electricity and 71.4 MJ of natural gas per
  tonne of blend (7, Table 3-3). They run no prepolymer reaction and disperse no pigment that the report names. Do not copy it into a model.
- **Heat of reaction:** the prepolymer step forms 232 mol of urethane per tonne of product (*calculated*: 232.5 kg × 56 / 56.106).
  The heat per mole and the cooling duty are **OPEN**.

## Hazards

| Item | Sourced fact | Not assessed or OPEN |
| --- | --- | --- |
| MDI | EU harmonised classification includes respiratory and skin sensitiser (H334, H317), suspected carcinogen (H351) and harmful if inhaled (H332) (8) | Exposure during charging, sampling and drumming |
| MDI in workplace air | US ceiling limit 0.02 ppm, or 0.2 mg/m³ (9) | Vent flow and concentration |
| Free MDI in the A side | At least 42 wt% (*calculated*, below). EU rules require user training and a label statement when diisocyanates reach 0.1 wt% (10, entry 74, para. 1–2) | Measured content |
| Diethyltoluenediamine | The 2,4-diamine isomer is classified as harmful by mouth and skin (H302, H312), eye irritant (H319), possible organ damage on repeated exposure (H373) and very toxic to aquatic life (H400, H410) (11) | The commercial isomer mixture; spill and wash-water handling |
| Water in the A side | Isocyanate groups react with water and release CO₂ (13, section 1). For polymeric MDI, a dangerous pressure can build up in a sealed container (14, *Air & Water Reactions*) | That warning is **ASSUMED** to hold for this prepolymer. Reaction rate, pressure reached and relief sizing |
| Polyether amines, silane, titanium dioxide dust | | Not assessed |

- **Free MDI.** 46.4 mmol of hydroxyl groups can tie up at most 46.4 mmol of the 213.8 mmol of MDI. The remaining 167.4 mmol is 41.9 g per
  100 g of A. This assumes no other reaction uses MDI. So this product cannot come below 0.1 wt%, and the training and label route applies.
- **Water.** Every 0.1 wt% of water in the diol releases 0.57 kg of CO₂ per tonne of product and lowers the NCO content by 0.22 points
  (*calculated*, if all of it reacts). One water uses two NCO groups: the first gives an amine and one CO₂, and the amine then takes up a
  second NCO to form a urea (13, section 1). The same paper feeds water and a diisocyanate at 1:1 by mole (13, section 2.3). Side reactions
  of the urea can use more NCO (13, Scheme 2) and are left out.

## Links to the library

| Existing work | What it covers | Relation |
| --- | --- | --- |
| `mdi-1` | Monomeric and polymeric MDI | Supplier. It treats the 2,4′ and 4,4′ isomers as one (its DESIGN.md, L-3), but this recipe needs two different isomer mixtures. That separation is **OPEN** |
| `hexamethylene-diisocyanate-1` | Monomeric HDI | Not used. It could feed an aliphatic variant |
| [#1147 polyether polyols](1147-polyether-polyols.md) | A glycerol-started **triol** of hydroxyl number 56 | Same chemistry and hydroxyl number, but this recipe needs a **diol**. A new grade, not a direct link |
| [#1516 polyurethane prepolymers](1516-polyurethane-prepolymers.md) | MDI on a 1,000 g/mol PTMEG, 8.15% NCO, sold alone to elastomer casters, with low-free-MDI and blocked grades | See below |
| [#1149 foam](1149-polyurethane-foam.md), [#1517 dispersions](1517-polyurethane-dispersions.md), [#1164 TPU](1164-thermoplastic-polyurethane.md) | Other products from the same feeds | No overlap |
| `titanium-dioxide-1` | Raw rutile | Pigment grade and surface treatment to be checked |
| Polyether amines, diethyltoluenediamine, silane | **No library producer** | Bought feeds. A route for the amines is in (2, 8:17–33): polyol, ammonia and hydrogen over a nickel-cobalt catalyst at 195 °C and 120 bar |

**Who claims what.** #1516 owns the stand-alone prepolymer, the removal of free MDI and the blocking step. This brief owns the matched
pair: a prepolymer with extra MDI blended back in, the amine blend, and the ratio between them. Both use a stirred batch reactor for the same
urethane reaction, so a model here should reuse the reactor of #1516 once it exists. #1516 lists MDI on polypropylene glycol only as a variant.

## Variants, not selected

- **Aliphatic:** the complete recipes we read use isophorone diisocyanate, for example 40.5% with 59.5% of D-2000 at
  12.8% NCO (3b, Table 1). We found no complete HDI recipe.
- **BASF recipe:** the best second case. It has a stated mass ratio, reaction conditions and the route to its amines (2, columns 7–9). It was
  made at laboratory scale and has no pigment.
- **Hybrid with polyol in B:** sold, for example as ISOMAT-PUA 1240 (4, p. 5). No full recipe was selected here.
- **Other polyureas,** such as the capsule walls in [#1094](1094-microencapsulation.md), are different products.

## Next steps

1. Find the density of both sides of a pigmented pure polyurea, then fix the mass ratio.
2. Find a permit or producer document that shows a prepolymer reactor beside the B-side blending. It would settle deployment, batch size and
   vents.
3. Source the heat of reaction, diol water limit, losses, nitrogen and energy.
4. Decide with #1147 who makes the polyoxypropylene diol, and propose an entry for polyether amines.
5. Then draw a batch block flow diagram following [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md).

## Calculation

Molar masses come from the atomic masses in source 12: MDI (C₁₅H₁₀N₂O₂) 250.25, NCO 42.017, KOH 56.106,
diethyltoluenediamine (C₁₁H₁₈N₂) 178.27, water 18.015 and CO₂ 44.010 g/mol. Hydroxyl and amine numbers are in mg KOH/g, so
groups in mmol/g are the number divided by 56.106.

## Sources

All were read on 2026-12-30. Facts are restated in our own words. No table, figure or passage is copied, and no right to practise a patent
is implied. The producers' documents (4–7) carry no open licence that we found: only single facts are used from them.

| No. | Source | Used for | Terms |
| --- | --- | --- | --- |
| 1 | [US 6,797,798 B2](https://patents.google.com/patent/US6797798B2/en), *Spray polyurea coating systems*, Huntsman International, 28 September 2004 | Recipe, NCO contents, ratio, index range | US patent text |
| 2 | [US 8,946,373 B2](https://patents.google.com/patent/US8946373B2/en), *Polyureas preparable from two polyetheramines and a prepolymer*, BASF, 3 February 2015 | Reaction conditions, second recipe, amine route | US patent text |
| 3 | [US 7,078,475 B2](https://patents.google.com/patent/US7078475B2/en), *Synergistic amine chain-extenders in polyurea spray elastomers*, Huntsman Petrochemical, 18 July 2006 | Mass ratio at equal volumes | US patent text |
| 3b | [US 6,403,752 B1](https://patents.google.com/patent/US6403752B1/en), *Secondary aliphatic diamines as curing agents for polyurethanes and polyureas prepared using high-pressure impingement mixing*, UOP, 11 June 2002. Table 1, columns 8–9 | Aliphatic variant | US patent text |
| 4 | ISOMAT, [environmental product declaration EPD-IES-0016839](https://www.environdec.com/library/epd16839), *Hot spray-applied polyureas*, 17 October 2024 | Densities, composition ranges, plant steps, drums, spraying power | Producer's copyright. Facts only |
| 5 | Mapei, [environmental product declaration EPD-IES-0028141](https://www.environdec.com/library/epd28141), *Purtop 1000*, 14 January 2026 | Plant location, drums, installation power | Producer's copyright. Facts only |
| 6 | ITW Performance Polymers, [Polyurea 2000 technical data sheet](https://itwperformancepolymers.com/wp-content/uploads/umb/1411/tds-polyurea-2000.pdf), May 2018 | Volume and mass ratio | Producer's copyright. Facts only |
| 7 | thinkstep for the Spray Polyurethane Foam Alliance, [EPD background report](https://www.jm.com/content/dam/jm/global/en/building-insulation/Files/BI%20Toolbox/Life-Cycle-Assessment-of-Spray-Polyurethane-Foam-Insulation-Report.pdf), v1.1, October 2018. Table 3-3, p. 22 | Comparison for blending energy and waste. **Foam, not polyurea** | © thinkstep. Facts only |
| 8 | [Regulation (EC) No 1272/2008](https://eur-lex.europa.eu/eli/reg/2008/1272/oj), Annex VI, entry for 4,4′-MDI. Read through [PubChem, CID 7570](https://pubchem.ncbi.nlm.nih.gov/compound/7570#section=GHS-Classification), not in the Regulation itself | MDI classification | EU law, reuse with acknowledgement |
| 9 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1, methylene bisphenyl isocyanate | Workplace limit | US public domain |
| 10 | [Commission Regulation (EU) 2020/1149](https://eur-lex.europa.eu/eli/reg/2020/1149/oj), REACH Annex XVII entry 74, read in the [legislation.gov.uk copy](https://www.legislation.gov.uk/eur/2020/1149/annex). Later changes not checked | 0.1 wt% limit | EU law, reuse with acknowledgement |
| 11 | As source 8, entry for 2,4-diamino-3,5-diethyltoluene, read through [PubChem, CID 74980](https://pubchem.ncbi.nlm.nih.gov/compound/74980#section=GHS-Classification) | Extender classification | EU law, reuse with acknowledgement |
| 12 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, `elements.periodic_table` | Atomic masses | MIT |
| 13 | T. Stern, [*Chemical Structure and Side Reactions in Polyurea Synthesized via the Water–Diisocyanate Synthesis Pathway*](https://doi.org/10.3390/polym15173524), Polymers 15 (2023) 3524. Sections 1 and 2.3, Scheme 2. **Made with HDI, not MDI** | Water reaction, CO₂ and NCO used per water | CC BY 4.0 |
| 14 | NOAA, [CAMEO Chemicals, polymeric diphenylmethane diisocyanate](https://cameochemicals.noaa.gov/chemical/8999), section *Air & Water Reactions* | Pressure hazard in a sealed container | US federal database, free to read. Facts only |
| — | *Polyureas* in [Ullmann](https://doi.org/10.1002/14356007) and [Kirk-Othmer](https://doi.org/10.1002/0471238961) | **Not read.** Titles from the issue only, no values used | Licensed |
