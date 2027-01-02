---
stage: design-brief/v1
issue: 1068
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
    document: 1068-display-liquid-crystals.md
    issue: 1068
    author: claude
  sha256: 7329aac15f0bc9bcedee90ef4ace911af20a17738a58cc96dd94cef852b6c754
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: 'Product sets the functional unit at 1 kg of dry crystals packed under argon, and the
          balance is carried per kilogram. No capacity: industrial scale, tonnage and batch size are OPEN
          throughout.'
      feeds:
        state: present
        evidence: Product names the bought-in ketone 4-(trans-4-propylcyclohexyl)cyclohexanone and the
          balance fixes 1.566 kg of it with 2.223 kg halon-1202, 5.233 kg tris(diethylamino)phosphine,
          0.930 kg bromine, 1.028 kg 3,4,5-trifluorophenol, 1.578 kg potassium carbonate and hydrogen
          per kg.
      product_grade_state:
        state: present
        evidence: Product fixes CAS 208338-50-5, C22H29F5O, trans,trans, at an ASSUMED 99.9% GC purity
          against the 99.92% reached, with the phase transitions 43.5 and 103.0 C and one measured mixture
          resistivity; commercial saleability at that purity is OPEN.
      route:
        state: present
        evidence: Routes and demonstrated scale selects route A (ketone, difluoromethylene compound, dibromide,
          ether, hydrogenation) as the basis of the balance, with the thioester route not selected and
          the dithianylium route kept as the best alternative.
      boundary:
        state: present
        evidence: Boundary tabulates the four synthesis steps, all chromatography, recrystallisation,
          the final silica and argon-dried crystallisation, and solvent and halon recovery as inside;
          feed manufacture, blending into a mixture, panel filling and end of life are outside.
      assumptions:
        state: present
        evidence: 'Marked: the 99.9% specification, joining step 5 of one company''s patent to step 4
          of another''s, equal solvent volume in step 1 of Example 24''s predecessor, no purity correction
          of the gross yields, and the reading of step 1''s stoichiometry.'
      comparison:
        state: present
        evidence: Routes compares the three overall yields it recalculates (42.8, 14.2 and 27.4%) while
          saying they start from different feeds, and the step-5 table compares three purification variants
          on recovery, purity, mixture resistivity and total reagent use (12.6, 12.4 and 11.4 kg/kg).
      target:
        state: present
        evidence: '''Next deliverable'' is a short source search for questions 1 and 2, with an explicit
          rule: a kilogram-scale recipe leads to a batch block flow diagram with solvent recovery, otherwise
          the issue is closed with this brief as the record. It is a bounded next step, though the unconditional
          part of it is a source search rather than an engineering output.'
    consistency:
      confirmed: true
      evidence: 'Ran the brief''s own script arithmetic independently: the four step yields 81.8, 99.8,
        75.5 and 69.5% from the printed masses and the formula weights, giving 42.8% over steps 1-4 and
        35.1% with step 5; every line of the mass balance per kilogram (ketone 1.566, halon 2.223, phosphine
        5.233, bromine 0.930, phenol 1.028, K2CO3 1.578 in; the four by-products, the five ''charge not
        accounted for'' lines, the four organic losses and the 0.220 kg step-5 loss out) and both totals
        at 12.564 and 12.563 kg; every solvent volume and the 263.3 L total, the 311.0 L of water, 0.61
        kg of silica and 0.14 kg of catalyst; the two sensitivity rows at 83 and 90% recovery; the 54%
        of the halon charge accounted for in the isolated step-1 product; and the 4.8 kg of library gaps
        per kilogram. All agree, and the brief states that the closure follows from booking every unisolated
        kilogram as the feed it came from.'
    sources:
      confirmed: false
      evidence: 'Confirmed: the regulatory annex supports the 2021 PFAS definition covering, with noted
        exceptions, any chemical with at least one saturated and fully fluorinated aliphatic carbon, and
        the review supports liquid crystal monomers being described as persistent, bioaccumulative and
        toxic pollutants. Unchecked: every source that carries a number, none of which could be retrieved.'
    open:
    - 'The selected route charges 2.223 kg of halon-1202 per kilogram of product, a substance whose production,
      sale and use the ozone-depleting substances regulation prohibits outside the feedstock exemption,
      and the brief cannot show the exemption is met because neither the conversion nor the emissions
      are known (1.015 kg/kg is ''charge not accounted for''). Needed: evidence that the charge is entirely
      converted with insignificant emissions, or a worked example of route C for this compound with its
      fluoride source stated.'
    - 'The sources that carry the quantities could not be read. The two patents the brief says the balance
      rests on alone (the weighed charges and isolated masses of the four synthesis steps and the phase
      transitions; the purification, 99.92% purity and the resistivity results), and the three further
      patents behind the alternative routes and the cyanobiphenyl remark, all returned rate-limit responses.
      The ozone regulation carrying the prohibition and the feedstock exemption, the compound record carrying
      the identity and CAS number, the dust study behind the 12.0 ng/g median, and the hazard classifications
      returned no text. Needed: the two main patents first, then the regulation.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Electricity, heating and cooling per kilogram are OPEN, and no energy data exist in either patent.
    - Persistence, PFAS status and the hazards of the phosphorus waste need a study before any design.
    - Solvent and palladium recovery rates, and whether distillation or crystallisation can replace the
      columns, are later process questions.
---
# Display liquid crystals: one fluorinated mesogen for active-matrix panels

[Issue #1068](https://github.com/ChemE-as-Code/process-library/issues/1068) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: select one single compound, CAS 208338-50-5, but defer the process folder.** Two open patents
together give weighed charges from a cyclohexanone to the purified, display-tested compound (1, 2). All of it is laboratory
work, on 10 to 100 g. We found no source that says which route a plant uses, how much it makes, or that the compound is sold at
display grade.

Three findings matter most:

- **The balance is heavy.** One kilogram of purified product takes 12.6 kg of reagents, before solvents, and 263 L of
  organic solvent in the volumes the patents state (*calculated*).
- **The best-documented route starts from halon-1202.** The EU lists it as an ozone-depleting substance (5). The recipe charges 2.2 kg
  per kilogram of product. The isolated intermediate accounts for 54% of that; how much really reacts is **OPEN**.
- **Purification decides the grade.** The same compound, handled in air, had 17 times lower resistivity in the test mixture (2).

This is a proposed, unreviewed discovery brief, not a design. Maturity is **not assessed** and no process ID is reserved.

Numbers in parentheses point to the [sources](#sources); "60:15" means column 60, line 15 of a patent.
**ASSUMED** marks our own choice, **OPEN** a gap, and *calculated* a value from the [script](#calculation).

## Product

| Item | Proposal | Status |
| --- | --- | --- |
| Compound | 4-[Difluoro(3,4,5-trifluorophenoxy)methyl]-4'-propylbicyclohexyl, trans,trans; C22H29F5O; CAS 208338-50-5 (6) | Proposed |
| Functional unit | 1 kg of dry crystals, packed under argon | Proposed |
| Purity | At least 99.9% by gas chromatography, area ratio | **ASSUMED** as the specification; 99.92% was reached (2, 19:44–47) |
| Electrical test | 2.0 × 10¹² Ω·m for a mixture with 20% of the compound (2, 19:47–67) | One measured result, not a specification |
| Phase behaviour | Crystal to nematic at 43.5 °C, nematic to isotropic at 103.0 °C (1, 60:51–53) | The same values in a second patent (3, 94:35–37) |
| Commercial saleability | No sales specification, sales volume or commercial supply at this purity established | **OPEN** |

**Feed:** 4-(trans-4-propylcyclohexyl)cyclohexanone, C15H26O, bought in. **Outlet:** the dryer after the last crystallisation.

**Why a single compound and not a mixture?** Displays use mixtures, often of 5 to 15 components (4, 1:35–38), because one compound
cannot meet all the requirements (2, 1:24–29). A documented test mixture does exist and sums to 100%: 20% of this compound, 40% of
4-(3,4-difluorophenyl)-4'-vinylbicyclohexyl and 40% of its 3-butenyl analogue (2, 19:47–64; the patent gives the last two as a 50:50 host).
It was left out because the host needs two more syntheses that we have not sourced. It is also a laboratory
mixture, not a commercial grade.

**Why not a cyanobiphenyl?** 4-Cyano-4'-pentylbiphenyl is simpler and free of fluorine. But the early patent on this family gives
reagent moles without any yield (8, 7:3–8:18), so it cannot carry a balance.

## Routes and demonstrated scale

| Route to the CF2O bridge | Evidence | Largest charge | Overall yield | Use here |
| --- | --- | ---: | ---: | --- |
| **A. Ketone → difluoromethylene compound → dibromide → ether → hydrogenation** | Chisso, Example 1, this compound (1, 59:32–60:53) | 35 g of ketone, **laboratory** | 42.8% from the ketone | **Basis of the balance** |
| **B. Ester → thioester (Lawesson's reagent) → fluorination with HF-pyridine** | Chisso, Example 3, this compound (3, 93:64–94:41) | 10 g of ester, **laboratory** | 14.2% from the ester | Not selected |
| **C. Carboxylic acid → dithianylium salt → oxidative fluorination** | Merck, Examples 2 and 3, the **pentyl** homologue (4, 7:8–8:9) | 10 g of acid, **laboratory** | 27.4% from the acid | Best alternative |

The yields are *calculated*: A from masses and molar masses, B as 33.6% × 42.3% and C as 60.2% × 45.5% as printed. They start from
different feeds, so they do not rank the routes.

- **Route A** is the only one with weighed charges for this compound in every step from a simple ketone.
- **Route B** loses most material in the first step. Chisso itself calls that yield unsatisfactory and notes that HF-pyridine is
  strongly corrosive and needs special equipment (1, 3:43–49).
- **Route C** avoids halon-1202. The Ullmann summary in the issue also describes the bridge as made through a dithianylium
  intermediate. It cannot carry the balance: Example 3 names no fluoride source (4, 7:56–8:9), although the
  method needs one (4, 2:8–13). Other examples in the patent add triethylamine trihydrofluoride (4, 8:65–66).
- **The companies disagree.** Merck says older routes like A, and through a thioester as in B, have low reaction rates, unsatisfactory yields and complicated work-up
  (4, 1:46–67). Chisso claims a high yield for A (1, 4:1–8). Both are patent applicants arguing for their own method.

**Industrial scale is OPEN.** PubChem lists the compound as a REACH registered substance (6). That does not show present
manufacture, sales or display-grade supply, and we did not open the dossier. We did not find a tonnage, a named plant, or a capacity for a single mesogen. The patent owners Chisso, DIC and Merck are not proof of a plant.

## Boundary

| Step | Place |
| --- | --- |
| Four synthesis steps, with quench, washing, drying and solvent removal after each | **Inside** |
| Silica-gel chromatography after each synthesis step | **Inside** |
| Recrystallisation from heptane and ethanol | **Inside** |
| Final silica-gel treatment in hexane, crystallisation, filtration and drying under argon | **Inside** |
| Solvent recovery, halon-1202 recovery or destruction, treatment of aqueous waste | **Inside**, duties **OPEN** |
| Making the ketone, 3,4,5-trifluorophenol, halon-1202, phosphine and other feeds | Outside |
| Blending with other mesogens, degassing and fine filtration of the mixture | Outside: they belong to the mixture, not to this product |
| Panel filling, use and end of life | Outside |

## How the process works

1. **Make the difluoromethylene compound.** Halon-1202 and tris(diethylamino)phosphine react in tetrahydrofuran, cooled to −20 °C at the
   start and kept at 10 °C or below. The ketone is added at 30 °C or below and stirred for 6 h at room temperature (1, 59:40–60).
2. **Add bromine** in 1,2-dichloroethane at −25 °C or below, for 1 h (1, 59:61–60:13).
3. **Form the ether** with 3,4,5-trifluorophenol and potassium carbonate in dimethylformamide, 2 h at 120 °C (1, 60:15–32). Hydrogen bromide
   leaves too, so the ring now holds one double bond.
4. **Hydrogenate** over palladium on carbon, 0.8 MPa and 5 h at room temperature, then recrystallise (1, 60:33–50).
5. **Purify for displays.** Pass a hexane solution through silica gel, crystallise at −10 °C for 3 h, filter, and dry 5 h at 40 °C and 133 Pa.
   Keep oxygen at 3 vol% or less throughout (2, 19:22–43).

```text
C15H26O + CBr2F2 + 2 (Et2N)3P → C16H26F2 + (Et2N)3PBr2 + (Et2N)3PO      step 1, our reading
C16H26F2 + Br2 → C16H26Br2F2                                              step 2
C16H26Br2F2 + C6H3F3O + 2 K2CO3 → C22H27F5O + 2 KBr + 2 KHCO3             step 3, our reading
C22H27F5O + H2 → C22H29F5O                                                step 4
```

The patent does not name the by-products. Its charge of 2 mol of phosphine per mol of halon-1202 fits step 1.

## Yield per step

| Step | Charged | Isolated | Molar yield, gross | Purity information |
| --- | --- | --- | ---: | --- |
| 1 | 35 g ketone | 33 g | 81.8% | Not stated |
| 2 | 10.0 g | 16.2 g | 99.8% | Not stated |
| 3 | 10.0 g | 7.3 g | 75.5% | Not stated |
| 4 | 7.3 g | 5.1 g | 69.5% | Not stated |
| **1 to 4** | | | **42.8%** | |
| 5 | 100 g at 99.90% | 82 g at 99.92% | 82.0% | 99.90% in, 99.92% out, area ratio |
| **1 to 5** | | | **35.1%** | |

**No yield here is corrected for purity**, and the balance uses these gross values. For step 5, 82 g / 100 g = 82.0%. Applying the two area
ratios as if they were mass fractions (**ASSUMED**) gives 82 × 0.9992 / (100 × 0.9990) = 82.02%. That would lower the reagent use by
only 0.02%. Steps 1 to 4 cannot be corrected.

**Joining steps 4 and 5 is ASSUMED.** They come from two companies. Step 5 started from material that was already 99.90% pure, and
patent 1 does not say how pure its product was. If it was less pure, the real yield is lower or an extra crystallisation is needed.

**A check on the charges:** the moles printed in patent 1 agree with its masses within 3%. The largest gap is halon-1202, with 0.23 mol
printed against 0.237 mol calculated.

## Mass balance per kilogram

**Basis:** 1 kg of purified product. Each patent step is scaled by mass, and only the amount carried forward is counted. By-products
follow from the equations above and the isolated yields.

| In | kg/kg | Out | kg/kg |
| --- | ---: | --- | ---: |
| Ketone feed | 1.566 | **Purified product** | **1.000** |
| Halon-1202 | 2.223 | Tris(diethylamino)phosphine dibromide | 2.344 |
| Tris(diethylamino)phosphine | 5.233 | Hexaethylphosphoramide, (Et2N)3PO | 1.516 |
| Bromine | 0.930 | Potassium bromide | 1.032 |
| 3,4,5-Trifluorophenol | 1.028 | Potassium hydrogen carbonate | 0.868 |
| Potassium carbonate | 1.578 | Halon-1202, charge not accounted for | 1.015 |
| Hydrogen, stoichiometric | 0.006 | Phosphine, charge not accounted for | 2.385 |
| | | Bromine, charge not accounted for | 0.012 |
| | | Trifluorophenol, charge not accounted for | 0.386 |
| | | Potassium carbonate, charge not accounted for | 0.379 |
| | | Organics lost in step 1, as ketone | 0.285 |
| | | Organics lost in step 2, as feed | 0.003 |
| | | Organics lost in step 3, as dibromide | 0.586 |
| | | Organics lost in step 4, as feed | 0.532 |
| | | Product lost in step 5 | 0.220 |
| **Total in** | **12.564** | **Total out** | **12.563** |

The residual of 0.001 kg is rounding. **The balance closes by construction**, because all material not isolated is booked
as the feed it came from. It does not show what reacted or where the losses go:

- "Charge not accounted for" is the charge minus what the isolated product of that step needs by the equations. **It is not a measured
  residue.** Neither patent reports a conversion or analyses the leftovers, so the actual conversion of every reagent is **OPEN**.
- For halon-1202, 2.223 − 1.208 = 1.015 kg/kg is not accounted for. It may have formed side products or lost intermediate, or may be left
  over. The amount that would need recovery or destruction is therefore **OPEN**.
- Water quenches the phosphine dibromide. Its final form in the waste is **OPEN**.
- "Organics lost" may be side products, material left on the columns or mother liquor.

### Solvents, water and solids

| Stream | Amount per kg | Basis |
| --- | ---: | --- |
| Heptane, extraction in steps 1 to 3 | 138.4 L | 500 mL per 35 g ketone; 300 mL per batch in steps 2 and 3 |
| Toluene and ethanol, equal amounts, step 4 | 59.8 L | 250 mL per 7.3 g |
| Dimethylformamide, step 3 | 23.9 L | 100 mL per 10.0 g |
| Tetrahydrofuran, step 1 | 17.9 L | 400 mL per 35 g ketone |
| 1,2-Dichloroethane, step 2 | 14.8 L | 80 + 20 mL per 10.0 g |
| Hexane, step 5 | 8.5 L | 400 + 300 mL per 100 g |
| **Organic solvents stated** | **263.3 L** | |
| Quench and wash water, steps 1 to 3 | 311.0 L | 900 mL, 700 mL and 700 mL per batch |
| Silica gel, step 5 | 0.61 kg | 50 g per 100 g |
| 5% palladium on carbon, step 4 | 0.14 kg | 0.6 g per 7.3 g; reuse **OPEN** |
| Heptane and silica gel for the four synthesis columns; solvent for recrystallisation | **OPEN** | Used, but no amount given |
| Magnesium sulfate; nitrogen and argon | **OPEN** | Used, but no amount given |

These are laboratory volumes, chosen for convenience. They are **not** a plant consumption, and 263.3 L leaves out the columns.
Solvent recovery and loss are **OPEN**.

### Energy

**Electricity, heat and cooling are OPEN.** Neither patent gives any energy data. The temperatures and pressures above only show where demand
arises: cooling to −30 °C, a reaction at 120 °C, vacuum at 133 Pa, and evaporation of all the solvent.

### Sensitivity to the last crystallisation

| Step 5 variant | Recovered | Purity | Mixture resistivity | Ketone, kg/kg | All reagents, kg/kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Column, crystallised from hexane, reference** (2, 19:22–67) | 82% | 99.92% | 2.0 × 10¹² Ω·m | 1.566 | 12.6 |
| 1 g silica stirred in, no column (2, 20:12–36) | 83% | 99.91% | 1.8 × 10¹² Ω·m | 1.547 | 12.4 |
| Column, then crystallised from acetone (2, 21:65–22:33) | 90% | 99.92% | 1.2 × 10¹² Ω·m | 1.426 | 11.4 |

The second variant uses 50 times less silica gel for nearly the same result. It is the first thing to test in a design.

## Ionic impurities and resistivity

Display materials need a high resistivity, and it must stay high over the life of the panel (2, 1:16–23). Water, organic ions and inorganic ions
lower it, and the usual remedy is silica gel, alumina or recrystallisation (2, 1:33–40). The CF2O bridge is a weak point: it can oxidise,
hydrolyse or lose fluorine during purification itself (2, 1:41–52).

| Handling after the column | Purity | New ester impurity | Mixture resistivity |
| --- | ---: | ---: | ---: |
| 3 vol% oxygen (2, 19:22–67) | 99.92% | Not reported | 2.0 × 10¹² Ω·m |
| 5 vol% oxygen (2, 23:27–57) | 99.88% | 0.015% | 8.2 × 10¹¹ Ω·m |
| Air, 21 vol% oxygen (2, 22:43–23:18) | 99.79% | 0.080% | 1.2 × 10¹¹ Ω·m |

All three mixtures hold 20% of the compound in a host of 1.0 × 10¹³ Ω·m. The patent calls the last two insufficient (2, 23:19–22 and 23:58–61).
Humidity changed together with oxygen, from 6–7% to 10% and 23%, so the test does not separate the two effects. Limits for single
ions, and a resistivity limit set by a panel maker, are **OPEN**.

## Hazards and persistence

**Not assessed.** These points need a study before any design:

- **Persistence.** An open review describes liquid crystal monomers as a class of persistent, bioaccumulative and toxic pollutants (9). A study
  of 60 indoor dust samples found a close relative of our compound, with the same CF2O and trifluorophenyl groups on a difluorinated
  biphenyl, in 83.3% of them, at a median of 12.0 ng/g (10, Table 1). **Data for our compound itself are OPEN.**
- **PFAS status.** The OECD's 2021 definition covers, with a few exceptions, any substance with a –CF2– group (7, p. 3). By our reading, the CF2O bridge
  falls under it. How the proposed EU restriction would treat this use is **OPEN**.
- **Halon-1202** has an ozone-depletion potential of 1.25 and is in Annex I, Group III, of Regulation (EU) 2024/590. Production, sale and use are
  prohibited (5, Art. 4(1)), with an exemption for feedstock (5, Art. 6(1)). Feedstock must be entirely converted, with insignificant emissions
  (5, Art. 3(1)). Whether this process qualifies is **OPEN**, because neither
  the conversion nor the emissions are known.
- **Solvents and bromine.** The EU classifies 1,2-dichloroethane as able to cause cancer, dimethylformamide as able to damage the unborn child and
  bromine as fatal if inhaled (11).
- **Phosphorus waste.** Hexaethylphosphoramide and the phosphine have not been checked. They are the largest waste group by mass.

## Do the library processes fit?

No process, coverage entry or open activity covers a display liquid crystal.

| Feed | Library today |
| --- | --- |
| Bromine, dimethylformamide, tetrahydrofuran, 1,2-dichloroethane, ethanol, hydrogen | `bromine-1`, `dmf-1`, `thf-1`, `ethylene-dichloride-1`, `ethanol-1`, `hydrogen-1` |
| Toluene; acetone for the variant; nitrogen and argon | `btx-1`; `acetone-1`; `asu-1` for nitrogen, open activity for argon |
| Hexane, potassium carbonate, magnesium sulfate, palladium | Open activities in `lci/open/` |
| Silica gel | Only precipitated silica, in `lci/open/`; **not** the chromatography grade |
| Tris(diethylamino)phosphine | **Gap**; diethylamine from `ethylamines-1` and phosphorus trichloride from `lci/open/` are possible precursors |
| Heptane | **Gap** |
| **Ketone feed, 3,4,5-trifluorophenol, halon-1202** | **Gaps**, 4.8 kg per kg of product together |

Purity has not been compared for any of these. The [fluorobenzene brief, #1596](1596-ring-fluorinated-aromatics.md) is the nearest relative of the
trifluorophenol, but it does not make it.

**Not the same product:** the [liquid crystalline polyesters, #1512](1512-liquid-crystalline-polyesters.md) are melt-processed plastics made by
polycondensation in tonnes per batch. This brief covers small molecules that stay liquid-crystalline near room temperature. They share no
feed, reactor or purification step.

## Open questions

1. Which route does a producer run, and at what batch size? A plant permit or a process patent with kilogram batches would settle it.
2. Is there a matched example of route C for this compound, with the fluoride charge stated?
3. How pure is the product of step 4, and does one crystallisation reach 99.9%?
4. How much solvent do the synthesis columns use, and can distillation or crystallisation replace them?
5. How much halon-1202 really reacts, what does the rest become, and how much solvent and palladium is recovered?
6. What are electricity, heating and cooling per kilogram?
7. Who makes the ketone and the trifluorophenol, and by which route?
8. Is the compound sold at display grade, by whom and to what specification? What limits do panel makers set for resistivity and for
   single ions?

**Priority: keep P3 and defer.** The product and its chemistry are clear, but a model would scale up flask data. Its result would depend mainly
on solvent volumes and recovery rates that we did not find.

**Next deliverable:** a short source search for questions 1 and 2. If it finds a kilogram-scale recipe, draw a batch block flow diagram with
solvent recovery. If it does not, close the issue with this brief as the record.

## Calculation

```python
# uv run --no-project --python 3.12 --with chemicals==1.5.2 python mesogen.py
from chemicals.elements import periodic_table as pt, simple_formula_parser as parse
M = lambda f: sum(pt[e].MW*n for e, n in parse(f).items())
KET, HAL, PH, OL, BR = map(M, ("C15H26O", "CBr2F2", "C12H30N3P", "C16H26F2", "Br2"))
DB, PHE, K, EN, H2, P = map(M, ("C16H26Br2F2", "C6H3F3O", "K2CO3", "C22H27F5O", "H2", "C22H29F5O"))
PBR, PO, KBR, KHC = map(M, ("C12H30Br2N3P", "C12H30N3OP", "KBr", "CHKO3"))

y = [33/OL/(35/KET), 16.2/DB/(10/OL), 7.3/EN/(10/DB), 5.1/P/(7.3/EN)]
print("yields", y, "1-4", y[0]*y[1]*y[2]*y[3], "1-5", y[0]*y[1]*y[2]*y[3]*.82)
print("step 5 gross", 82/100, "area-corrected", 82*.9992/(100*.9990))
print("halon-1202 in isolated step 1 product, share of charge", 33/OL/(49.7/HAL))
print("moles", 35/KET, 49.7/HAL, 117/PH, 10/OL, 6.3/BR, 10/DB, 4.3/PHE, 6.6/K, 7.3/EN)
print("route B", .336*.423, "route C", .602*.455)

def balance(rec):                                      # rec: recovery of step 5
    crude = 1/rec
    en = crude*7.3/5.1; db = en*10/7.3; ol = db*10/16.2; b1 = ol/33; b2 = ol/10; b3 = db/10
    n1, n2, n3, n4 = ol/OL, db/DB, en/EN, crude/P       # kmol made in each step
    i = dict(ketone=35*b1, halon=49.7*b1, phosphine=117*b1, bromine=6.3*b2,
             phenol=4.3*b3, K2CO3=6.6*b3, H2=n4*H2)
    # below: charge minus the need of the isolated product, not a measured residue
    o = dict(product=1, dibromide=n1*PBR, oxide=n1*PO, KBr=2*n3*KBR, KHCO3=2*n3*KHC,
             halon=i["halon"] - n1*HAL, phosphine=i["phosphine"] - 2*n1*PH,
             bromine=i["bromine"] - n2*BR, phenol=i["phenol"] - n3*PHE, K2CO3=i["K2CO3"] - 2*n3*K,
             loss1=i["ketone"] - n1*KET, loss2=ol - n2*OL, loss3=db - n3*DB, loss4=en - n4*EN,
             loss5=crude - 1)
    s = dict(THF=400*b1, heptane=500*b1 + 300*b2 + 300*b3, DCE=100*b2, DMF=100*b3,
             toluene_ethanol=250*crude/5.1, hexane=7*crude)          # L, as mL per g = L per kg
    return i, o, s, dict(water=900*b1 + 700*b2 + 700*b3, silica=.5*crude, PdC=.6*crude/5.1)

for rec in (.82, .83, .90):
    for part in balance(rec):
        r = {k: round(v, 3) for k, v in part.items()}
        print(rec, r, "sum", round(sum(r.values()), 3))
```

## Sources

Accessed 2026-12-29. Facts are restated in our own words; no text, table or figure is copied. **The balance uses only sources 1 and 2.**
The Ullmann chapter was not opened; one qualitative statement comes from its summary in the issue. Atomic masses are from the Python package
`chemicals` 1.5.2 (MIT licence). US patent text is usually free of copyright unless it carries a notice, and none was seen; all patents were read on
the page scans.

1. [US 6,605,747](https://patents.google.com/patent/US6605747B2/en) (Chisso, 12 August 2003), Difluoromethyl ether derivative and process for
   producing the same. **Main source for the synthesis.**
2. [US 9,255,055](https://patents.google.com/patent/US9255055B2/en) (DIC, 9 February 2016), Method for producing compound. **Main source for the
   purification and resistivity.** Its percentages are by mass; purity is a gas-chromatography area ratio (19:1–3).
3. [US 6,007,740](https://patents.google.com/patent/US6007740A/en) (Chisso, 28 December 1999), Polyhaloalkyl ether derivatives as well as liquid crystal
   compositions and liquid crystal display elements containing them.
4. [US 6,787,062](https://patents.google.com/patent/US6787062B2/en) (Merck, 7 September 2004), Producing liquid crystals with CF2O bond.
5. [Regulation (EU) 2024/590](https://eur-lex.europa.eu/eli/reg/2024/590/oj) on substances that deplete the ozone layer, Articles 3, 4 and 6 and
   Annex I. EU law may be reused under Decision 2011/833/EU.
6. PubChem, [compound 11350229](https://pubchem.ncbi.nlm.nih.gov/compound/11350229): identity, CAS number and its listing as a REACH registered substance
   (EC 606-647-0). ECHA allows reuse with acknowledgement; only this single fact is used. The ECHA dossier was not opened.
7. Health and Safety Executive (UK), March 2023,
   [Analysis of the most appropriate regulatory management options: annexes, PFAS](https://www.hse.gov.uk/REACH/assets/docs/pfas-rmoa-annexes.pdf), p. 3.
   Contains public sector information published by the Health and Safety Executive and licensed under the Open Government Licence. The OECD report was not opened.
8. [US 3,947,375](https://patents.google.com/patent/US3947375A/en) (UK Secretary of State for Defence, 30 March 1976), Liquid crystal materials and devices, Example 1.
9. Mohapatra and others, 2025, Liquid Crystal Monomers (LCMs) of Emerging Concern: Recent Progress and Challenges in Wastewater Treatment,
   *Current Pollution Reports* 11, 48, [doi:10.1007/s40726-025-00377-3](https://doi.org/10.1007/s40726-025-00377-3), abstract. CC BY 4.0.
10. Wang and others, 2025, Occurrence characterization of fluorinated liquid crystal monomers in indoor dust and human health exposure risks,
    *Chinese Journal of Chromatography* 43(10), 1127–1135, in Chinese,
    [doi:10.3724/SP.J.1123.2025.03021](https://doi.org/10.3724/SP.J.1123.2025.03021), Table 1. CC BY 4.0.
11. Regulation (EC) No 1272/2008, Annex VI entries, as reproduced by PubChem for
    [1,2-dichloroethane](https://pubchem.ncbi.nlm.nih.gov/compound/11#section=GHS-Classification),
    [dimethylformamide](https://pubchem.ncbi.nlm.nih.gov/compound/6228#section=GHS-Classification) and
    [bromine](https://pubchem.ncbi.nlm.nih.gov/compound/24408#section=GHS-Classification). The regulation itself was not opened.
