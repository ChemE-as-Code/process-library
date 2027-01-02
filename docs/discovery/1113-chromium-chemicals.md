---
stage: design-brief/v1
issue: 1113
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
    document: 1113-chromium-chemicals.md
    issue: 1113
    author: claude
  sha256: d89b029bb393a945862cd345d1327fe16772a40eea6e6764189132718c4622c8
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product, feed and boundary sets 1,000 kg of sodium dichromate dihydrate. Evidence of
          operation proposes 50,000 t/a over 8,000 h, or 6.25 t/h.
      feeds:
        state: present
        evidence: The feed table gives a chemical-grade South African chromite with 48.80% Cr2O3 and its
          other oxides. Result adds 747 kg soda ash and 329 kg sulfuric acid per tonne.
      product_grade_state:
        state: present
        evidence: Dry dihydrate crystals at the plant gate, counted as pure, with up to 0.5% sodium sulfate
          noted. The sales specification is open.
      route:
        state: present
        evidence: Route decision selects a lime-free double soda roast with sulfuric acid acidification.
          Roasting with lime is rejected; carbon dioxide and electrolysis are variants.
      boundary:
        state: present
        evidence: Inside runs from ore drying to crystal drying and reduction of Cr(VI) in the residue.
          Mining, soda ash, acid, tanning salts, chromium metal and landfill are outside.
      assumptions:
        state: present
        evidence: Assumptions lists 85% chromium recovery, sodium and chromate left in the residue and
          no dust loss. Roast air adds 10 GJ of methane and 8.5% oxygen in the gas.
      comparison:
        state: present
        evidence: Checks against outside data sets the 85% recovery against 79-88% implied by the patent
          charges and against residue per tonne at Corpus Christi and Castle Hayne.
      target:
        state: present
        evidence: Thin. Open points says the balance is ready for a first process model, and asks for
          one plant year with matching tonnages. No diagram or stream table is named.
    consistency:
      confirmed: true
      evidence: Recomputed ore, soda, oxygen, acid, sulfate, residue and its parts, the second-roast charge
        (14.3% soda), liquor, the three air cases, all sensitivity rows, both variants and the implied
        plant recoveries. All reproduce within rounding and the balance closes at 2,566.2 kg. The eight
        items describe one process.
    sources:
      confirmed: false
      evidence: 'Confirmed: [4] both 1997 capacities, limestone in the Castle Hayne feed, pH 4.0, evaporation
        to 85%, sulfate capacity, residue analyses and treatment reagents; [5] ore grade and both 2023
        sites; [6] one US company; [11] sulfur and flour reduction. Mismatch: [4] does not show two soda
        ash roasts in series at Corpus Christi. Not read: [1], [2], [8], [10], [12], [17] (rate limit);
        [3] (redirect page without content); [7], [14], [15], [16] (robots rule); [13] (empty response);
        [18] (host not reachable). Atomic masses [9] were used but not checked against the package. The
        0.397 kg Cr proxy was found in our mappings file.'
    open:
    - 'The brief says Corpus Christi roasts ore with soda ash twice in series and calls it the closest
      match to the proposed roast. The EPA document [4, pp. 5-6] describes a hearth with soda ash, then
      a kiln that treats filtered impurities with sodium hydroxide and additional ore. Needed: a corrected
      description, and a statement of what plant evidence remains for the lime-free double roast with
      soda ash.'
    - 'Sources not read: [1] (rate limit) carries both roast charges, temperatures, times and leach conditions;
      [3] (redirect page only) the whole ore analysis; [2] (rate limit) liquor purification and sulfate
      removal; [10] (rate limit) the 74-90% recovery range; [8] (rate limit) the case against lime; [17]
      (rate limit) the oxygen range; [12] (rate limit) bicarbonate calcining; [18] (host not reachable)
      the methane heating value; [7] (robots rule) the conflicting roast claim; [13] (empty response),
      [14], [15], [16] (robots rule) the legal limits. Needed: a reading of the cited passages, first
      [1] and [3].'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Metered kiln fuel, steam and electricity per tonne.
    - Mother-liquor purge, sulfate purity and reducing-agent doses.
    - Exposure, dust and residue stability assessment.
---
# Chromium chemicals: sodium dichromate from chromite by lime-free soda roasting

**Unreviewed discovery brief for [#1113](https://github.com/ChemE-as-Code/process-library/issues/1113) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174), priority P3.** No process ID is reserved. Calculation maturity and review are **not assessed**.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our own arithmetic, and **OPEN** marks missing data.

**Proposed entry: sodium dichromate dihydrate crystals from chromite concentrate, roasted twice with soda ash and no added lime, then acidified with sulfuric acid.** A producer's patent calls it by far the most important starting material for chromium chemicals [8, col. 2 l. 16–17]. Chromium(III) oxide follows as a variant.

What the evidence supports:

- **Material balance: usable for screening.** At 85% chromium recovery, one tonne of product needs about 1.23 t of ore and 0.75 t of soda ash. It leaves 0.48 t of sodium sulfate, 0.78 t of dry residue and 0.31 t of carbon dioxide (CO₂) from the soda ash.
- **Roast conditions: from a patent.** The double roast has a full charge, temperatures and times [1]. Whether a plant runs exactly this recipe is **OPEN**.
- **Roast air: a basis, not plant data.** Reaction, combustion and excess air are kept apart. The excess follows from a patent's oxygen range [17]. The fuel use is **ASSUMED**.
- **Energy: missing.** We found no open figure for kiln fuel, steam or electricity.

## Product, feed and boundary

**Functional unit: 1,000 kg of sodium dichromate dihydrate, Na₂Cr₂O₇·2H₂O, as dry crystals at the plant gate.** The balance counts them as pure. Real crystals can carry up to 0.5 wt% sodium sulfate [2, col. 2 l. 1–7]. The saleable specification is **OPEN**.

**Feed: dry South African chromite of chemical grade.** One published analysis [3, Table 1] sets the whole feed:

| Component | wt% | In the balance |
| --- | ---: | --- |
| Cr₂O₃ | 48.80 | Reacts |
| Iron, reported as Fe₂O₃ | 31.30 | Taken as 28.16 FeO (*calculated*). All iron divalent is **ASSUMED** |
| Al₂O₃ | 7.15 | Inert |
| MgO | 7.03 | Inert |
| SiO₂ | 3.45 | Inert, but it can bind soda |
| CaO, TiO₂, V₂O₅, MnO | 0.54, 0.70, 0.31, 0.29 | Inert. Vanadium needs its own removal step |
| Not accounted for | 3.57 | Inert, **ASSUMED**. It is 100 minus the rows above, with iron as FeO |

Other sources give slightly leaner ore: 45–46% Cr₂O₃ at the two US plants [4, pp. 5, 17], and above 45% for chemical grade in general [5, p. 17.1]. The alumina here is low. The ore in the roasting patent has 14.87% [1, col. 7 l. 29–30].

**Inside:** ore drying and grinding, mixing, both roasts, leaching, liquor purification, acidification, evaporation, crystallisation, drying, dust return and reduction of hexavalent chromium, Cr(VI), in the residue.

**Outside:** ore mining and upgrading ([#775](775-chromite-ferrochromium.md)), soda ash (`soda-ash-1`), sulfuric acid (`sulfuric-acid-1`), chrome tanning salts, [chromium metal](1472-chromium-metal.md), and the final landfill.

## Evidence of operation

| Plant | What the source says | Limits |
| --- | --- | --- |
| Corpus Christi, Texas (Elementis in 2000) | Roasts ore with soda ash twice in series. Lime appears only in vanadium removal. Acidifies by electrolysis. 49,900 t/a capacity in 1997 [4, pp. 4–7] | Closest match to our roast, but not to our acidification |
| Castle Hayne, North Carolina (OxyChem in 2000) | Rotary kilns, most residue recycled, sulfuric acid, sodium sulfate sold. 106,200 t/a capacity in 1997 [4, pp. 4, 17–20] | Closest match to our acidification. Its kiln feed **included limestone** [4, p. 17] |

Both sites made sodium dichromate from chromite in 2023, under one owner [5, p. 17.1]. In 2025 one US company still turned chromite into chromium chemicals [6, p. 1]. The recipes they use today are **OPEN**.

One conflict: a 2016 review names the Occidental plant as a user of non-calcium roasting [7, non-calcium roasting paragraph], while the US Environmental Protection Agency (EPA) lists limestone in its feed. We follow EPA, which drew on the company's own survey reply.

**Proposed capacity: 50,000 t/a**, about the size of Corpus Christi in 1997. At 8,000 h/a (**ASSUMED**) that is 6.25 t/h.

## Route decision

| Choice | Decision and reason |
| --- | --- |
| **Lime-free double roast** | **Selected.** It avoids adding lime, and the patent gives matched charges and conditions [1] |
| Roast with lime | **Rejected.** Lime holds back alumina but forms calcium chromate [1, col. 1 l. 34–39]. A producer's patent reports up to 4 t of hazardous waste per tonne of dichromate, carcinogenic because of its calcium chromate [8, col. 2 l. 53–56] |
| **Sulfuric acid** | **Selected** for acidification. Simple chemistry, practised at Castle Hayne [4, p. 19] |
| CO₂ under pressure | Main variant. It returns half of the chromate's sodium as bicarbonate |
| Electrolysis | Later variant. It gives caustic soda and needs power data |

Residue from no-lime roasting usually still holds some CaO, below 5 wt%. High-lime residue holds up to 35 wt% [8, col. 3 l. 11–14].

## Process steps

1. **Prepare.** Dry and grind the ore. Mix with soda ash and dried residue from an earlier first roast. The residue keeps the charge from fusing in the kiln [1, col. 5 l. 27–31].
2. **First roast.** 31.7 parts ore, 15.5 parts soda ash and 52.8 parts recycled residue. The soda is 43.35% of what all the chromium in the mix would need. 1,050 °C for 30 min [1, col. 9 l. 44–53].
3. **Leach.** Cool to 700–800 °C and leach countercurrently [1, col. 6 l. 37–40; col. 9 l. 53–58]. A leach pH of about 6.2 to 7.0 keeps alumina out of the liquor. The strong liquor holds 41.3 g of dichromate equivalent per 100 g [1, col. 9 l. 56–58; col. 10 l. 10–13].
4. **Second roast.** Dry the residue and return part of it to step 1. Roast the rest with fresh soda: about 86% residue and 14% soda ash, or 54.4% of the residue's chromium demand. 1,177 °C for 45 min, then leach again [1, col. 10 l. 14–28].
5. **Purify the liquor.** Any dissolved aluminium, silicon and iron drop out at pH 7–9.5, set with dichromate solution. Calcium oxide at pH 10–13 removes vanadium. Sodium carbonate at 50–100 °C then removes calcium [2, col. 4 l. 26–45].
6. **Acidify.** Sulfuric acid to pH 4.0 [4, p. 19].
7. **Evaporate.** Most sodium sulfate crystallises by the time the liquor reaches about 70 wt% dihydrate, leaving about 0.5 wt% in solution [2, col. 1 l. 29–33]. Castle Hayne evaporates to 85% and removes the sulfate by centrifuge [4, p. 19].
8. **Crystallise** the dichromate by cooling, centrifuge and dry [4, p. 20]. Return the mother liquor. Crystallisation temperature is **OPEN**.
9. **Treat the residue.** Reduce Cr(VI) before disposal. Corpus Christi used sodium sulfide and sulfuric acid, Castle Hayne ferrous chloride and lime [4, pp. 9, 22]. Reagent doses are **OPEN**.

As a cross-check on temperature, Bayer describes a rotary kiln at 1,000–1,100 °C with a carrier material [2, col. 4 l. 23–26]. The carrier is not named there, so this does not prove lime-free operation.

The main balance counts only the oxygen that reacts. Excess and combustion air are in [Roast air](#roast-air).

## Screening balance

### Reactions

- Roast, chromium: `Cr2O3 + 2 Na2CO3 + 1.5 O2 -> 2 Na2CrO4 + 2 CO2`
- Roast, iron: `2 FeO + 0.5 O2 -> Fe2O3`
- Acidification: `2 Na2CrO4 + H2SO4 -> Na2Cr2O7 + Na2SO4 + H2O`
- Crystallisation: `Na2Cr2O7 + 2 H2O -> Na2Cr2O7·2H2O`

Molar masses in g/mol, from atomic masses in [9]: dihydrate 297.998, Cr₂O₃ 151.990, Na₂CO₃ 105.988, Na₂CrO₄ 161.973, H₂SO₄ 98.078, Na₂SO₄ 142.042, CO₂ 44.010.

### Assumptions

| Input | Value | Basis |
| --- | --- | --- |
| Chromium recovered, ore to crystals | 85% | **ASSUMED**, inside the 74–90% reported for chromite roasting [10, col. 2 l. 27–29] |
| Sodium lost in the residue | 0.249 kg per kg of chromium lost | Ratio in Castle Hayne's treated residue, 11,300 mg/kg Na to 45,400 mg/kg Cr [4, p. 27]. Its use here is **ASSUMED** |
| Sodium chromate left in the residue | 0.65 wt% of dry residue | Middle of 0.3–1.0% at Corpus Christi [4, p. 9]. Its use here is **ASSUMED** |
| Dust and liquor losses | None | **ASSUMED**. Captured dust returns to the process |

### Arithmetic

1. Product: 1,000 / 297.998 = 3.3557 kmol. It holds 2 × 3.3557 × 51.9961 = **348.97 kg Cr**.
2. Chromium fed: 348.97 / 0.85 = 410.55 kg. Lost to residue: **61.58 kg**.
3. Ore: 410.55 × 151.990 / 103.992 = 600.0 kg Cr₂O₃, and 600.0 / 0.4880 = **1,229.6 kg**.
4. Sodium: 4 × 3.3557 × 22.98977 = 308.59 kg for the chromate, plus 0.249 × 61.58 = 15.33 kg lost. Total 323.92 kg, or **746.7 kg Na₂CO₃**.
5. CO₂ from soda ash: 746.7 × 44.010 / 105.988 = **310.0 kg**.
6. Oxygen: 161.8 kg for chromium (including the chromate left in the residue) and 38.6 kg for iron, together **200.4 kg**.
7. Acid: 3.3557 × 98.078 = **329.1 kg H₂SO₄** (100% basis). Sulfate: 3.3557 × 142.042 = **476.7 kg Na₂SO₄**.
8. Water: 2 mol per mol for the crystals, less 1 mol formed, leaves 3.3557 × 18.015 = **60.5 kg** taken up.

### Result

kg per 1,000 kg of dihydrate. Rows are rounded separately.

| Stream | Total | Cr | Na |
| --- | ---: | ---: | ---: |
| **In** | | | |
| Chromite, dry | 1,229.6 | 410.55 | |
| Soda ash | 746.7 | | 323.92 |
| Oxygen reacted | 200.4 | | |
| Sulfuric acid, 100% | 329.1 | | |
| Water, net | 60.5 | | |
| **Total in** | **2,566.2** | **410.55** | **323.92** |
| **Out** | | | |
| Sodium dichromate dihydrate | 1,000.0 | 348.97 | 154.30 |
| Sodium sulfate, dry | 476.7 | | 154.30 |
| Residue, dry | 779.5 | 61.58 | 15.33 |
| CO₂ from soda ash | 310.0 | | |
| **Total out** | **2,566.2** | **410.55** | **323.92** |

The totals agree because the residue is built from the unreacted elements. That confirms the arithmetic, not the plant.

**Residue, 779.5 kg dry:** 384.9 Fe₂O₃, 283.3 other ore components, 87.6 Cr₂O₃, 18.7 bound sodium as Na₂O, and 5.1 Na₂CrO₄. It holds 7.9 wt% Cr, equal to 11.5 wt% as Cr₂O₃, of which 1.6 kg is Cr(VI). The purification cake is counted here, without its lime, carbonate or combined water. Reduction reagents would add more.

**CO₂ from kiln fuel comes on top and is OPEN.** The figure under [Roast air](#roast-air) follows from an assumed fuel use.

### Internal streams

- **Recycled residue: about 2,050 kg** to the first roast (52.8 / 31.7 × 1,229.6). It is larger than the ore feed, so it matters for kiln size and heat.
- **Soda split:** 601.2 kg to the first roast (15.5 / 31.7 × 1,229.6). The remaining 145.5 kg goes to the second, checked [below](#second-roast-charge).
- **Chromate liquor: about 2,421 kg.** 41.3 g dichromate equivalent per 100 g is 44.9 wt% Na₂CrO₄. The liquor holds 1,087 kg Na₂CrO₄ and 1,334 kg water, ignoring other salts.
- **Water to evaporate: about 1,274 kg** (1,334 minus the 60.5 kg net uptake). Bayer's 300–500 g/L liquor [2, col. 1 l. 18–19] may need more. Residue washing and impurity purges also add water.
- **Mother liquor: about 940 kg returned per pass.** This takes 85% liquor into the crystalliser [4, p. 19] and 69% liquor out, both as wt% dihydrate (**ASSUMED**): 1,000 × (1 − 0.85) / (0.85 − 0.69). The lower figure is only the weak end of the range in which liquor is sold [4, p. 20], not a measured mother liquor.
- **Mother-liquor purge: OPEN.** The balance has none, so it does not show where sulfate and other salts build up.
- **Vanadium: 3.8 kg V₂O₅ enters with the ore.** The share that dissolves is **OPEN**.

### Second-roast charge

**The second charge holds 145.5 kg of soda ash and 870.6 kg of dry residue, so it is 14.3% soda.** The patent says about 14% [1, col. 10 l. 18–20].

Three choices are **ASSUMED**: both roasts turn the same share of soda into chromate, all iron oxidises in the first roast, and the first residue is washed free of chromate. The recycled residue leaves and returns unchanged, so it cancels out.

1. Share of soda turned into chromate, from the overall balance: 6.743 kmol Na₂CrO₄ (product plus the 5.1 kg left in the residue) from 7.045 kmol Na₂CO₃, or **95.7%**. The rest stays in the residue as Na₂O.
2. First roast: 601.2 / 105.988 = 5.673 kmol soda, giving 5.429 kmol chromate.
3. Chromium left as Cr₂O₃: 600.0 − 5.429 / 2 × 151.990 = **187.5 kg**.
4. Residue sent on: 384.9 Fe₂O₃ + 283.3 other ore components + 187.5 Cr₂O₃ + 15.1 Na₂O = **870.6 kg** (sum of unrounded parts).
5. Soda fraction: 145.5 / (145.5 + 870.6) = **14.3%**.
6. Full soda demand of 187.5 kg Cr₂O₃: 187.5 / 151.990 × 2 × 105.988 = 261.4 kg. The charge covers 145.5 / 261.4 = **55.6%**, against 54.4% in the patent. Exactly 54.4% would need 142.2 kg.

The second roast then closes on the final residue:

| Second roast, kg | In | Out |
| --- | ---: | ---: |
| First residue, dry, not recycled | 870.6 | |
| Soda ash | 145.5 | |
| Oxygen reacted | 31.5 | |
| Sodium chromate leached out | | 207.7 |
| Final residue, dry, with 5.1 Na₂CrO₄ | | 779.5 |
| CO₂ from soda ash | | 60.4 |
| **Total** | **1,047.6** | **1,047.6** |

If the iron stayed divalent through the first roast, the residue would weigh 832.1 kg and the soda fraction would be 14.9%.

### Roast air

**Only the reaction oxygen is part of the mass balance above.** The other two flows pass through the kilns and leave with the off-gas.

| Air, per 1,000 kg of dihydrate | Basis |
| --- | --- |
| **Reaction air** | *Calculated* from the 200.4 kg of oxygen that reacts: 168.9 kg in the first roast (130.3 for chromium, 38.6 for iron) and 31.5 kg in the second |
| **Combustion air** | *Calculated*, just enough to burn the fuel. The fuel is **ASSUMED** to be methane at 10 GJ (lower heating value) for both roasts together |
| **Excess air** | *Calculated* so that the kiln gas leaves with 8.5 vol% oxygen. That is the middle of the 5–12 vol% a patent gives for the gas just above the ore [17, col. 2 l. 30–34] |

Limits of this basis:

- The oxygen range comes from a rotary-hearth furnace with lime in the charge. Using it for the wet gas leaving a lime-free rotary kiln is **ASSUMED**.
- The 10 GJ only sets the scale. Heating both charges, recycled residue included, takes about 5.7 GJ at 1.1 kJ/(kg K) (**ASSUMED**), before off-gas and wall losses. **It is not an energy result.**
- Air is dry with 20.95 vol% oxygen and 28.96 g/mol (**ASSUMED**). Leakage into the kilns counts as excess air.

Method, in kmol: gas without excess air G₀ = nitrogen from reaction and combustion air + CO₂ from soda and fuel + water from fuel. Excess air = y × G₀ / (0.2095 − y), with y the oxygen fraction in the gas.

Lower heating value of methane, from `CH4 + 2 O2 -> CO2 + 2 H2O` with all species as gases at 298.15 K: formation enthalpies are −74.600 kJ/mol for methane, −393.510 for CO₂ and −241.826 for water vapour [18, printed pp. 14, 15 and 21]. That gives 393.510 + 2 × 241.826 − 74.600 = **802.562 kJ/mol**. One GJ of methane is therefore 1,000 / 802.562 = 1.246 kmol and needs 2.492 kmol of oxygen.

| kg dry air per 1,000 kg of dihydrate | 5 vol% O₂ | **8.5 vol% O₂** | 12 vol% O₂ |
| --- | ---: | ---: | ---: |
| Reaction air | 866 | **866** | 866 |
| Combustion air at 10 GJ | 3,445 | **3,445** | 3,445 |
| Excess air | 1,471 | **3,205** | 6,294 |
| **Total air** | **5,782** | **7,515** | **10,604** |
| Change in total per GJ of fuel | 464 | **604** | 855 |

Rows are rounded separately. All flows are linear in fuel, so another fuel figure needs only the last row. The split of fuel between the kilns does not matter while both hold the same oxygen level.

**Reference off-gas: 7,825 kg**, or 6,113 m³ at 0 °C and 1 atm. It holds 5,776 nitrogen (with argon), 742 oxygen, 310 CO₂ from soda, 548 CO₂ from the assumed fuel and 449 water. This closes: 7,515 air + 200 fuel + 310 CO₂ from soda − 200 oxygen reacted = 7,825. Dust and moisture in the charge are left out.

At 6.25 t/h of product, the reference air flow is about 47 t/h. Measured kiln oxygen, air and fuel are **OPEN**.

### Sensitivity

| Case | Ore | Soda ash | Oxygen | Dry residue | Cr₂O₃ in residue | CO₂ from soda |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 74% recovery | 1,412 | 782 | 206 | 989 | 18.1% | 325 |
| **85% recovery** | **1,230** | **747** | **200** | **780** | **11.5%** | **310** |
| 90% recovery | 1,161 | 734 | 198 | 701 | 8.1% | 305 |
| 85%, ore at 46% Cr₂O₃ | 1,304 | 747 | 205 | 859 | 10.5% | 310 |

kg per 1,000 kg of dihydrate. "Cr₂O₃ in residue" counts all chromium. The last row scales up the other ore components in proportion (**ASSUMED**). Acid and sulfate do not change.

If the ore's iron were already all trivalent, oxygen and residue would both fall by 38.6 kg in the reference case.

## Checks against outside data

**Recovery implied by the patent's charges: 79–88%.** The upper figure comes from these steps:

- "Dichromate equivalent" in [1, col. 3 l. 18–37] is on the dihydrate. One kg needs 2 × 105.988 / 298 = 0.711 kg of soda ash.
- In a 30 min roast at 1,000 °C, 15.5 parts of soda gave 21.11 parts of dichromate equivalent [1, col. 9 l. 17–36]. The limit is 15.5 / 0.711 = 21.8, so 97% of the soda did its job.
- Per 100 kg of ore with 89.4 kg equivalent [1, col. 8 l. 50–51], the first roast gets 48.9 kg soda and yields 66.6 kg. That leaves 22.8 kg.
- The second roast gets 22.8 × 0.711 × 0.544 = 8.8 kg soda and yields 12.0 kg, if it uses soda equally well (**ASSUMED**).
- Together: 78.6 / 89.4 = 88%, before washing and dust losses.

At 97% use, the product needs 734 kg of soda ash, close to our 747 kg.

**The 88% is an upper estimate, because it does not reproduce the patent's 14% soda charge.** It gives 11%, for the patent's ore and not for ours. Per 100 kg of ore:

| | Patent ore, 97% soda use | Patent ore, fitted to 14% soda | Our reference balance |
| --- | ---: | ---: | ---: |
| Dichromate equivalent in ore, kg | 89.4 | 89.4 | 95.7 |
| Yield of first roast, kg | 66.6 | 55.7 | 65.8 |
| Left in first residue, kg | 22.8 | 33.7 | 29.9 |
| First residue, dry, kg | 70.1 | 80.2 | 70.8 |
| Second soda, kg | 8.8 | 13.0 | 11.8 |
| **Soda in second charge** | **11.2%** | **14.0%** | **14.3%** |
| Dichromate equivalent in first residue | 33% | 42% | 42% |
| Recovery | 88% | 79% | 85% |

- **Residue in the first two columns:** 54.4 kg of ore other than Cr₂O₃, 3.1 kg of oxygen taken up by iron (our ore's iron content, **ASSUMED**), the unreacted Cr₂O₃ and the unused soda as Na₂O. In the first column that is 54.4 + 3.1 + 11.6 + 0.9 = 70.1 kg, and 8.8 / (8.8 + 70.1) = 11.2%.
- **Why ours is higher than 11%:** the patent fixes first-roast soda per kg of ore. Our ore is richer, so more chromium is left for the second roast. That takes 11.8 kg of soda per 100 kg of ore, or 145.5 kg per tonne of product, instead of 8.8 kg.
- **The patent agrees with 42%, not 33%.** A 14% charge at 54.4% of demand means 0.14 / 0.86 / 0.711 / 0.544 = 42% dichromate equivalent in the residue. Two test residues hold 43.2% and 41.2% [1, col. 7 l. 64–65; col. 8 l. 24].
- **What the fit means:** the middle column lowers soda use in both roasts to 81% until the charge reaches 14%. Recovery drops to 79%. So the patent's charges support 79–88%, and our **ASSUMED** 85% lies inside.

**Plant residues in 1998, divided by 1997 capacity.** Actual output is **OPEN**, so these are illustrations. Capacity is taken as dihydrate (**ASSUMED**).

| Plant | Chromium in residue | Implied recovery | Residue per t product |
| --- | --- | ---: | --- |
| Corpus Christi [4, pp. 4, 7, 9, 16] | 6,540 t | 73% | 1.20 t with 30% moisture, 0.84 t dry |
| Castle Hayne [4, pp. 4, 26, 30] | 5,880 t | 86% | 1.22 t treated, moisture not stated |

Our 0.78 t dry residue is of the same size. Two cautions apply. Output below capacity would lower the implied recoveries. EPA does not say whether the chromium contents are on a wet or dry basis.

**Sodium sulfate does not match.** Castle Hayne's sulfate capacity of 126,000 short tons [4, p. 20] is 1.08 t per tonne of dichromate capacity. Our reaction gives 0.48 t. The site also makes chromic acid [4, p. 17], which may explain part of the gap. The cause is **OPEN**.

## Variants

**Chromium(III) oxide, Cr₂O₃.** EPA describes heating dichromate with sulfur and wheat flour in a kiln, then washing, drying and grinding [11, p. 5 of the PDF]. The ideal reaction with sulfur alone is `Na2Cr2O7·2H2O + S -> Cr2O3 + Na2SO4 + 2 H2O`.

| kg per 1,000 kg Cr₂O₃ | In | Out |
| --- | ---: | ---: |
| Sodium dichromate dihydrate | 1,960.6 | |
| Sulfur | 211.0 | |
| Cr₂O₃ | | 1,000.0 |
| Sodium sulfate | | 934.5 |
| Water | | 237.1 |
| **Total** | **2,171.6** | **2,171.6** |

Yield, excess sulfur, sulfur dioxide, temperature and kiln heat are **OPEN**. Give this variant its own product basis. It is also the candidate feed for [chromium metal, #1472](1472-chromium-metal.md), whose purity limits are not checked here.

**CO₂ acidification.** Ideal reaction: `2 Na2CrO4 + 2 CO2 + H2O -> Na2Cr2O7 + 2 NaHCO3`.

- Bayer reports 4–15 bar, at most 50 °C and 80–90% conversion per step [2, col. 4 l. 55–61]. The rest needs another acidification step.
- At full conversion, each tonne gives 564 kg of bicarbonate. Calcined at 200–300 °C [12, col. 3 l. 67–68], it returns 356 kg of soda ash (*calculated*).
- That would halve the soda bound in chromate and avoid the acid and the sulfate. Compression, cooling and calcining energy are **OPEN**.

## Hazards and regulation

This is not a hazard assessment. **Exposure, dust emissions and residue stability are not assessed.** The sources state:

- **EU:** Regulation (EU) No 348/2013 classes sodium dichromate as carcinogenic, mutagenic and toxic for reproduction, each category 1B. It adds the substance to the REACH authorisation list with a sunset date of 21 September 2017 [13, recital 5 and Annex]. Later amendments were not checked.
- **US workplaces:** the limit for airborne Cr(VI) is 5 µg/m³ as an 8-hour average [14, § 1910.1026(c)].
- **US water:** this industry has its own effluent rules. The § 415.172 monthly average limits are 0.00050 kg Cr(VI) and 0.0044 kg total chromium per tonne of product [15]. Site permits may differ.
- **US waste:** both plants classed the untreated ore residue as hazardous for chromium, code D007 [4, pp. 9, 23–24]. *Treated* roasting and leaching residue is on the list of excluded mineral-processing wastes [16, § 261.4(b)(7)(ii)(N)]. That is a legal category, not a statement that the residue is harmless.

Name these streams in a model: kiln off-gas dust, leach vapour, residue before and after reduction, purification cake, and dryer exhaust.

## Library overlap

| Entry | Relation |
| --- | --- |
| `soda-ash-1`, `sulfuric-acid-1` | Suppliers of the two main reagents |
| [Chromite and ferrochromium, #775](775-chromite-ferrochromium.md) | Upstream ore. Its assumed 40% Cr₂O₃ concentrate is too lean for this feed |
| `sodium-chlorate-1` | Uses sodium dichromate. Its background proxy in `lci/mappings.yaml` counts 0.397 kg Cr per kg, for the **anhydrous** salt. The dihydrate holds 0.349 |
| [Leather tanning, #755](755-leather-tanning.md) | Uses chromium salts made from dichromate |
| [Sodium sulfate, #1364](1364-sodium-sulfate-sodium-sulfide.md) | Possible outlet for the by-product, if its chromium content allows |
| [Vanadium, #799](799-vanadium.md) | Related soda-roast chemistry. No credit for the vanadium cake |

## Open points

1. Kiln fuel, kiln air and off-gas oxygen, waste-heat recovery, evaporation steam and electricity, metered per tonne of product.
2. One plant year with matching ore, soda, product, sulfate and residue tonnages.
3. Present roast recipe at a named plant, with any lime or limestone.
4. Chromium recovery and soda use for high-alumina ore, including the second roast.
5. Mother-liquor purge, wash water and the chromium content of the sodium sulfate.
6. Lime, carbonate and reducing-agent doses, and Cr(VI) in the residue after treatment.
7. Product specification and crystallisation temperature.

**Keep P3.** The balance is ready for a first model. Point 1 decides whether an energy or climate result is possible.

## Source register

Read on 30 December 2026. Facts only, in our own words. No text, table or figure is copied. Patent citations give column and line of the printed patent. A patent citation gives no right to use the invention.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | S. N. Subbanna, Allied Chemical, [US 4,162,295](https://patents.google.com/patent/US4162295A/en), *Method for production of alkali metal chromates from chrome ores*, 1979 | Double roast, leach, soda use, lime | US patent, facts only |
| 2 | R. Weber et al., Bayer, [US 5,273,735](https://patents.google.com/patent/US5273735A/en), *Process for the preparation of sodium dichromate*, 1993 | Purification, sulfate, CO₂ route | US patent, facts only |
| 3 | S. Parirenyatwa et al., *Comparative study of alkali roasting and leaching of chromite ores and titaniferous minerals*, Hydrometallurgy 165 (2016) 213–226, [doi:10.1016/j.hydromet.2015.08.002](https://doi.org/10.1016/j.hydromet.2015.08.002) | Ore analysis | CC BY 4.0 |
| 4 | US EPA, [Sodium Dichromate Listing Background Document](https://archive.epa.gov/epawaste/hazard/web/pdf/sod-dich.pdf), August 2000. Printed page numbers; PDF page is four higher | Both US plants, residues, acidification | US government document, facts only. Data come from company survey replies |
| 5 | R. F. Schulte, USGS, [2023 Minerals Yearbook, Chromium](https://pubs.usgs.gov/myb/vol1/2023/myb1-2023-chromium.pdf), advance release, January 2026 | Ore grade, plants in 2023 | US public domain, except marked third-party items |
| 6 | USGS, [Mineral Commodity Summaries 2026, Chromium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-chromium.pdf), February 2026 | US activity in 2025 | US public domain |
| 7 | Zhang, Shi and Jiang, *Advances towards a Clean Hydrometallurgical Process for Chromite*, Minerals 6 (2016) 7, [doi:10.3390/min6010007](https://doi.org/10.3390/min6010007) | Statement on non-calcium roasting users | CC BY 4.0 |
| 8 | R. Ortmann et al., Lanxess, [US 9,725,364](https://patents.google.com/patent/US9725364B2/en), *Method for reducing hexavalent chromium in oxidic solids*, 2017 | Lime and residue | US patent, facts only |
| 9 | C. Bell et al., [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, `elements.periodic_table` | Atomic masses | MIT |
| 10 | K.-C. Scherhag et al., Bayer, [US 5,482,690](https://patents.google.com/patent/US5482690A/en), *Low-residue high-extraction production of sodium dichromate*, 1996 | Chromium yield range | US patent, facts only |
| 11 | US EPA, [Chromium, ferrochromium and ferrochromium-silicon](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/id4-chro.pdf), mineral processing sector report, undated | Chromium oxide steps, no numbers | US government document. It cites an encyclopedia in places; nothing from those parts is used |
| 12 | N. Lonhoff et al., Bayer, [US 5,250,274](https://patents.google.com/patent/US5250274A/en), *Process for the production of sodium dichromate*, 1993 | Bicarbonate calcining | US patent, facts only |
| 13 | [Commission Regulation (EU) No 348/2013](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32013R0348) | EU classification and authorisation | EU law, reuse under Decision 2011/833/EU |
| 14 | [29 CFR 1910.1026](https://www.ecfr.gov/current/title-29/section-1910.1026), text as of 1 December 2026 | Workplace limit | US law, public domain |
| 15 | [40 CFR 415.172](https://www.ecfr.gov/current/title-40/section-415.172), text as of 1 December 2026 | Effluent limits | US law, public domain |
| 16 | [40 CFR 261.4](https://www.ecfr.gov/current/title-40/section-261.4), text as of 1 December 2026 | Waste category | US law, public domain |
| 17 | S. J. Hultman et al., Pittsburgh Plate Glass, [US 3,336,102](https://patents.google.com/patent/US3336102A/en), *Process of roasting chromite ore to produce sodium chromate*, 1967 | Oxygen range in the roasting gas | US patent, facts only |
| 18 | B. J. McBride, M. J. Zehe and S. Gordon, [NASA Glenn Coefficients for Calculating Thermodynamic Properties of Individual Species](https://ntrs.nasa.gov/citations/20020085330), NASA/TP-2002-211556, 2002. Table B1, printed pp. 14 (CH₄), 15 (CO₂) and 21 (H₂O) | Heating value of methane | US government report; its NASA record says public use permitted, no third-party material. It compiles earlier work, which was not read |

**Not used for any value:** the ecoinvent listing and the Ullmann article named in the issue. Neither was read for this brief. No BREF (EU reference document on best available techniques) was consulted.
