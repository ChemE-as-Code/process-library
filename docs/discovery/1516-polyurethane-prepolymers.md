# Polyurethane prepolymers (MDI on PTMEG 1000)

Discovery brief for [#1516](https://github.com/ChemE-as-Code/process-library/issues/1516), under #306 and #174. P3 candidate. Calculation maturity and review are **not assessed**. No process ID is reserved and no design is approved.

Letters in square brackets refer to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value not yet sourced, and *calculated* our own arithmetic.

## Decision

**Reference case: polytetramethylene ether glycol of 1,000 g/mol (PTMEG 1000) reacted with 2.6 mol of MDI per mol, in a batch reactor under dry nitrogen, sold with its unreacted MDI still in it.** This is the make-up of a commercial cast-elastomer prepolymer with about 14 wt% free MDI [A, col. 8, l. 18–22].

Two grades stay as named variants, each adding steps to the reference:

- **Low-free-monomer grade:** wiped-film stripping, with the MDI returned to the reactor.
- **Blocked grade:** the stripped prepolymer capped with caprolactam.

The pair was chosen because open sources cover all three grades for MDI on a polyether, and the free-monomer figure can be checked by calculation.

**The main gap is the last step of stripping.** The open MDI examples stop at 0.35–0.7 wt% free MDI. The EU limit is 0.1 wt%. Commercial MDI prepolymers below 0.1% exist [D, p. 13–14], but no source read gives the conditions that make them.

## Overlap with the library

Checked against `coverage.yaml`, `chemicals/chemicals.yaml` and `processes/`: no entry makes an isocyanate-terminated prepolymer.

| Existing work | Relation |
| --- | --- |
| `mdi-1` | Supplies the MDI (its monomeric stream). It does not model isomers, so the 4,4′ content needed here is OPEN |
| PTMEG, [#1677](1677-ptmeg.md) | Supplies the polyol. **A brief only: no library process makes PTMEG** |
| `thf-1` | Feeds PTMEG, not this process directly |
| `tdi-1`, `hexamethylene-diisocyanate-1` | Diisocyanates for other grades |
| `polyester-polyols-1` | Diol of about 2,000 g/mol for polyester grades |
| Polyether polyols from propylene oxide, #1147 | Needed for MDI/PPG grades. No library producer; `propylene-oxide-1` stops at the monomer |
| `caprolactam-1` | Blocking agent for the blocked variant. Oxime and pyrazole blocking agents are not in the chemicals registry |
| [#1517](1517-polyurethane-dispersions.md) dispersions | Makes and uses its own prepolymer on site; it does not buy this one |
| #992 elastane, #1164 thermoplastic polyurethane, #1149 foams | Separate products from the same feeds |
| #954, #1172 adhesives | Customers |

**Out of scope:** adhesive and foam formulation, casting and curing, and making the feeds.

## Boundary and basis

| Item | Reference value | Status |
| --- | --- | --- |
| Functional unit | 1 t of prepolymer in closed, nitrogen-blanketed drums; drum mass excluded | ASSUMED |
| Capacity, batch size, site | None chosen | OPEN |
| PTMEG | 1,000 g/mol, two OH groups, so hydroxyl number 112.2 mg KOH/g | Grade from A; functionality ASSUMED; number *calculated* |
| MDI | Molten, pure diisocyanate, 250.26 g/mol, 125.13 g per NCO | Purity ASSUMED |
| MDI to PTMEG | 2.6 mol/mol, equal to NCO/OH of 2.6 | A, col. 8, l. 18–22 |
| Free MDI | 14 wt% | A, same place |
| Total NCO content | 8.15 wt% | *Calculated* below |
| Product viscosity, shelf life | Release specifications, not design results | OPEN |

- **In:** PTMEG, MDI, nitrogen, heat, cooling, power, vacuum.
- **Inside:** polyol drying, MDI melting and metering, reaction, degassing, filtration, drumming. The variants add stripping and MDI recycle, or capping.
- **Out:** prepolymer, polyol water, vents, off-specification batches, cleaning waste.

## Process

1. **Dry the polyol** under vacuum. Conditions and water limit are **OPEN**. Each 0.1 wt% of water in the PTMEG would lower the NCO content by 0.28 percentage points and release 1.5 kg of CO2 per tonne of product (*calculated*: one water uses two NCO groups).
2. **React.** Charge molten MDI, then add PTMEG so that isocyanate stays in excess.
3. **Hold and degas.** The closest open example runs MDI and PTMEG 1000 at 80 °C for 6 h under nitrogen, with 1–10 torr in the last hour [B, col. 12, l. 60–67]. It used a ratio of 2, not 2.6, and names no catalyst for this step.
4. **Check the endpoint** by titrating NCO against the calculated value. A lower result points to water or side reactions.
5. **Filter and fill** under dry nitrogen.

The heat of reaction, addition time and cooling duty are **OPEN**. A catalyst is **ASSUMED** absent.

## Stoichiometry and balance

Reaction: R–NCO + R′–OH → R–NH–CO–O–R′. Nothing is split off, so mass in equals mass out.

**NCO content.** One mole of PTMEG (1,000 g) and 2.6 mol of MDI (650.7 g) weigh 1,650.7 g. They bring 5.2 NCO and 2 OH groups. With all OH reacted, 3.2 NCO remain: 3.2 × 42.017 / 1,650.7 = **8.15 wt%**.

**Free MDI check.** If both NCO groups of MDI are equally reactive (**ASSUMED**), the unreacted share of the MDI is (1 − 1/2.6)², or 0.985 mol per mol of PTMEG. That is **14.9 wt%**, close to the reported 14%. If every PTMEG took exactly two MDI, only 9.1% would remain. So some chains are linked together, and a model needs those oligomers.

**Reference grade, per tonne** (*calculated*, no losses)

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| PTMEG 1000 | 605.8 | Prepolymer molecules | 860.0 |
| MDI | 394.2 | Free MDI | 140.0 |
| **Total** | **1,000.0** | **Prepolymer as sold** | **1,000.0** |

## Variant 1: low-free-monomer grade

**What the limit means.** Entry 74 of REACH Annex XVII restricts industrial and professional use of diisocyanates, and their sale for it, unless the total is below **0.1 wt%** or the training and labelling conditions are met [E, para. 1–2]. It is a legal threshold, not a design value. A plant would aim below it, by a margin that is **OPEN**. Whether a lower monomer content also changes the hazard classification, as the issue says, was not checked here.

**Open stripping data**

| Prepolymer | Free monomer, wt% | Jacket | Pressure | Source |
| --- | --- | --- | --- | --- |
| MDI/PTMEG 1000, 2.6 mol/mol | 14 → 0.35, one pass | 161 °C | 0.004 torr (0.5 Pa) | A, col. 8, l. 15–30 |
| MDI/PTMEG 1000, 10 mol/mol | about 57 → 21 → 3.0 → 0.7, three passes | 140 °C, then 160 °C twice | 0.02–0.06 torr (3–8 Pa) | A, col. 8, l. 35–60 |
| TDI prepolymer | 13.7 → 0.06, with nitrogen sweep | 141 °C | 0.79 mmHg (105 Pa) | C, col. 6, run 18 |

- **TDI is much easier to strip.** It passes the limit at a far higher pressure.
- **More heat is not the answer.** One TDI prepolymer rose from 0.20% to 5.0% free TDI when the jacket went from 200 to 255 °C, put down to the polymer breaking down [C, col. 6, runs 15–16]. A gives 120–175 °C as the range for MDI [A, col. 6, l. 64–67] and prefers residence times of 10 s to 5 min [A, col. 7, l. 1–3].
- **To test for MDI:** a second stage, or a nitrogen sweep. The sweep is shown here only for TDI.

**Balance per tonne of stripped product** (*calculated*). All stripped MDI is returned and none is lost: **ASSUMED**.

| Stream, kg | From the reference (2.6 mol/mol) | High excess (10 mol/mol) |
| --- | ---: | ---: |
| Free MDI before → after stripping, wt% | 14 → 0.35 | 57.2 → 0.7 |
| PTMEG | 702.0 | 661.8 |
| MDI charged to the reactor | 456.7 | 1,656.1 |
| Reactor product to the evaporator | 1,158.7 | 2,317.9 |
| MDI stripped and recycled | 158.7 | 1,317.9 |
| **Fresh MDI** | **298.0** | **338.2** |
| Product (PTMEG + fresh MDI) | 1,000.0 | 1,000.0 |

- The 57.2% assumes that exactly two MDI react per PTMEG.
- High excess gives a purer adduct: 5.54% NCO, 99% of theory [A, col. 8, l. 61–64]. It evaporates about **eight times** as much MDI. Stripping the reference is therefore the base for this variant.
- Reaching 0.09% instead of 0.35% adds only about 3 kg of recycle per tonne. The difficulty is vacuum and film renewal, not mass.
- Each 1% of the stripped MDI lost costs 1.6 kg of fresh MDI per tonne. The real recovery, purge and build-up of MDI dimer are **OPEN**.
- A 7 mol/mol run in dimethyl phthalate gave under 0.5% free MDI and 5.10% NCO, 91% of theory [B, col. 12, l. 24–45]. It adds a solvent to recover, so it is not preferred.

## Variant 2: blocked grade

The best open example caps a low-free MDI/polyether prepolymer (3.70% NCO, under 0.1% free MDI) with caprolactam at one mole per NCO, for 2 h at 80 °C and 1–10 torr [D, p. 13–14, Example V].

*Calculated:* 3.70% NCO is 0.881 kmol per tonne of prepolymer, needing **99.6 kg** of caprolactam (113.16 g/mol). One tonne of blocked product takes 909.4 kg of prepolymer and 90.6 kg of caprolactam. The example's 80 parts per 800 agree with this.

| Blocking agent | Release temperature | Status |
| --- | --- | --- |
| Caprolactam | MDI examples were deblocked at 180 °C or cured at 150 °C [D, p. 15, Examples XI–XII] | Cure settings, not a measured onset |
| Methyl ethyl ketoxime | Starts above 80 °C [D, p. 14] | Close to the capping temperature |
| 3,5-Dimethylpyrazole | Named as an option [D, p. 18, claim 5] | OPEN |

Many blocked isocyanates split between 80 and 160 °C [D, p. 2]. The released agent leaves during the customer's cure, so its emission belongs to the user's inventory and must be passed on with the product data.

## Other variants

- **TDI/PTMEG:** 60 °C for 6 h, then stripped below 0.1% [B, col. 10, Example 2]. The best-supported route to a product under the EU limit, and the **first alternative**.
- **MDI/PPG:** 80 °C overnight at NCO/OH of about 9.6 (*calculated*), stripped to 0.63% free MDI [F, col. 5, Example 1]. Waits for a polyether polyol producer.
- **p-Phenylene diisocyanate:** its vapour freezes on the condenser unless solvents are added [A, col. 9, l. 17–35; col. 10, Example 1].
- **HDI, IPDI, NDI, XDI, and polyester, polycaprolactone or polycarbonate polyols:** not studied here.

## Hazards, utilities and materials

- Isocyanates sensitise the airways and skin. Keep charging, sampling and drumming closed, and treat vents. MDI is hot in the melter and evaporator, which raises its vapour pressure.
- Water makes CO2, so a wet closed drum or vessel can build up pressure. Size relief for water ingress as well as for loss of cooling.
- Steam or hot oil, chilled water, vacuum power, nitrogen and cleaning solvent are all **OPEN**. No open consumption figure was found.
- Materials of construction are **OPEN**.

## Model needs and next step

- **Components:** PTMEG 1000, MDI, and the two- and three-MDI adducts as pseudo-components. PTMEG is not yet in the chemicals registry.
- **Reactor:** second-order urethane kinetics; rate data **OPEN**.
- **Evaporator:** MDI vapour pressure with a polymer-solution model for its activity. Ordinary equilibrium stages will be too optimistic at a few pascals, where film transport limits. Fit to the first two rows of the stripping table.

**Open points to close, in order**

1. Conditions that bring an MDI prepolymer below 0.1 wt%.
2. MDI recovery, purge and dimer formation on recycle.
3. Heat of reaction, kinetics and hold time at NCO/OH 2.6.
4. Polyol water limit, viscosity and shelf life.
5. Capacity, batch size and site.

**Next deliverable:** a batch block flow diagram of the reference with both variants as optional sections, following [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md). It needs the brief accepted first. Balanced PFD, inventory and 3D are deferred.

## Source register

Patent facts are used in our own words. No tables, figures or passages are reproduced, and no right to practise is implied. A to F were read on 2026-12-28.

| Ref | Source | Read |
| --- | --- | --- |
| A | [US 5,703,193](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5703193), *Removal of unreacted diisocyanate monomer from polyurethane prepolymers*, Uniroyal, 1997 | Columns 5–14 |
| B | [US 6,943,202 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6943202), *Radiation-curable polyurethane* | Columns 9–16 |
| C | [US 5,051,152](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5051152), *Preparation of urethane prepolymers having low levels of residual toluene diisocyanate* | Columns 5–6 |
| D | [WO 2018/102387 A1](https://patentimages.storage.googleapis.com/15/70/c5/66ac6dbab8fbce/WO2018102387A1.pdf), *Blocked isocyanate terminated prepolymers with improved processing properties*, Lanxess, 2018 | Pages 1–3 and 8–19 |
| E | [Commission Regulation (EU) 2020/1149](https://eur-lex.europa.eu/eli/reg/2020/1149/oj), adding entry 74 to REACH Annex XVII | Annex, in the [copy on legislation.gov.uk](https://www.legislation.gov.uk/eur/2020/1149/annex) dated 31 December 2020. Later EU changes not checked |
| F | [US 6,884,904 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6884904), *MDI-based polyurethane prepolymer with low monomeric MDI content* | Columns 1–8 |
| G | [Polyurethanes, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a21_665.pub3), pub3. Section 3.1.3, p. 8–9 (blocking); 5.2.2–5.2.3, p. 22–25 (prepolymers, stripping); 8.1, p. 52–55; 10, p. 60–62; 14.1, p. 65–66 | **Not read for this brief.** Licensed; locators from the issue, no values used |
