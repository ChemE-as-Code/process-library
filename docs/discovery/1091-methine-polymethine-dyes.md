---
stage: design-brief/v1
issue: 1091
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: null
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
    document: 1091-methine-polymethine-dyes.md
    issue: 1091
    author: claude
  sha256: b68f0c2d4d36747543534273467b21185e2fc65d6858d825f2f4966430f7241d
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and functional unit sets 1 t of the acetate liquid at the plant gate, holding
          400 kg of dye acetate, and the whole balance is carried on it. Plant capacity and batch size
          are OPEN.
      feeds:
        state: present
        evidence: The Feeds table gives 140.2 kg p-anisidine, 197.1 kg Fischer's base, 79.8 kg sodium
          nitrite, 307.6 kg acetic acid in three charges, 175.5 kg dimethyl sulfate, 6.8 kg magnesium
          oxide, 51.3 kg caustic and 1,406 kg of water per tonne.
      product_grade_state:
        state: present
        evidence: Product and functional unit fixes C.I. Basic Yellow 28 as the acetate salt, CAS 58798-47-3,
          sold as an acidic aqueous liquid of about 40% dye, 15% acetic acid and 45% water; trade strengths,
          density and tolerances are OPEN.
      route:
        state: present
        evidence: Route selection takes route A, one-pot coupling then methylation in 1,2-dichloropropane
          and conversion to the acetate, as the reference, with four alternatives kept as variants or
          rejected.
      boundary:
        state: present
        evidence: Boundary and sequence puts coupling, phase separations, methylation, destruction of
          leftover dimethyl sulfate, anion change, solvent recovery, dilution, vent treatment and the
          three liquors inside; making the three feeds, final effluent treatment, packing and dyeing outside.
      assumptions:
        state: present
        evidence: 'Marked: the 95% coupling yield carried to Example 24, the 97% recovery afterwards,
          the brand composition used in place of the example''s glycol and emulsifier finish, equal solvent
          volume, the hydrochloric acid charge, and the booking of the losses between product and liquors.'
      comparison:
        state: present
        evidence: The calculated coupling pH of 4.8 is set against the 4.9 the patent reports for the
          same charges, the magnesium oxide and caustic charges against what the stoichiometry needs,
          and a second patent's methylation batch against 99.6% or 82.2% of theory depending on the salt.
      target:
        state: absent
        evidence: Read the whole file. 'Open questions' lists seven things to find (a plant recipe, measured
          recovery, a substitute solvent, analyses of the liquid and the liquors, supply, losses and energy)
          and keeps P3; no next output such as a BFD or stream table is named.
    consistency:
      confirmed: true
      evidence: 'Recomputed: the molar masses 381.47, 433.52, 357.88 and 307.39 from the formulae; 400
        kg of acetate = 1.0486 kmol and 454.6 kg as the methyl sulfate; every batch charge in moles; the
        coupling yield 291.6/307.39 = 0.9486 mol, 95.0% on the limiting Fischer''s base; the scale factor
        400/351.0 = 1.1395 and every feed row from it; the dilution acetic acid as 62.97 kg bound plus
        150 free less 170.9 charged; the dilution water as 441.6 in the product less 18.9 formed in the
        anion change; the feed total 2,407.5 kg; all three liquors line by line, including 94.8 kg sodium
        acetate and 67.3 kg acetic acid in liquor 1, the magnesium split between 38.3 kg methyl sulfate
        and 1.4 kg chloride, 9.9 kg methanol from the excess dimethyl sulfate, 14.1 kg of lost dye and
        140.6 kg sodium methyl sulfate, and the outlet total 2,407.6 with the stated 0.1 kg of rounding;
        the 983 kg of process water all reporting to the liquors; the 151 kg of methyl sulfate ion; the
        pH 4.8; the 0.205 kmol of unaccounted caustic as 9.3 kg; all three recovery sensitivity rows;
        and the 660 kg solvent circulation and 52 kWh/t of evaporation. All agree.'
    sources:
      confirmed: false
      evidence: 'Confirmed by reading: 8 (density 1.158, latent heat 122 Btu/lb), 9 (powder, and liquid
        in 1,000 kg tanks), 11 (anisidine 0.5 mg/m³; dimethyl sulfate 1 ppm and 5 mg/m³, both with skin
        notation), 13 (likely carcinogenic; draft finding of unreasonable risk under 11 conditions of
        use) and 15 (diazo coupling with Fischer''s base, then dimethyl sulfate; methyl sulfate salt,
        433.52 g/mol). Unreachable: 1, 2 and 3 (host rate limit), 4, 5, 10 and 12 (browser check) and
        14 (robots rule). For 6 and 7 only the catalogue pages opened, not the cited pages. Recipe, yield
        and sold composition are therefore unverified.'
    open:
    - 'The solvent of the only recipe that ends in the acetate liquid is 1,2-dichloropropane, which the
      brief itself calls a gate: EPA''s 2026 draft evaluation finds unreasonable risk to workers under
      eleven conditions of use, and the documented alternative, chlorobenzene, has no worked example for
      the acetate step, which the brief marks OPEN. Needed: a solvent that passes a substitution review
      and still allows the caustic wash and phase separation, or an acetate-step example in chlorobenzene.'
    - 'Sources not reached: 1 (US 4,376,728, rate limit; carries all charges, the coupling yield and the
      acetate step), 2 (US 4,765,797, rate limit; carries the 40% dye, 15% acid, 45% water product), 3
      (US 4,281,112, rate limit; carries the methylation check), 4, 5, 10 and 12 (PubChem, browser check;
      identities and hazard classes), 6 and 7 (trade statistics, catalogue page only; US makers) and 14
      (40 CFR 261, robots rule; waste codes). Needed: read 1 and 2 first, since they define the route,
      the balance and the product.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Measured dye recovery from coupling to finished liquid, and an analysis of a sold liquid including
      residual dimethyl sulfate, belong to later qualification.
    - Reaction calorimetry, diazonium stability and nitrous gas release are hazard work for a later phase.
    - Solvent loss, its split between vent, liquors and product, and metered plant energy are later inventory
      items.
---
# Methine and polymethine dyes: C.I. Basic Yellow 28 acetate liquid

[Issue #1091](https://github.com/ChemE-as-Code/process-library/issues/1091) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Proposed, unreviewed · P3**

**Choice:** C.I. Basic Yellow 28 as its **acetate salt**, sold as an acidic aqueous liquid with about 40% dye. It is a golden yellow cationic dye for acrylic fibre. Fischer's base (1,3,3-trimethyl-2-methyleneindoline) is coupled with *p*-anisidine and nitrite in one pot, methylated with dimethyl sulfate, and changed from the methyl sulfate to the acetate by a caustic wash and acetic acid.

**Main findings:**

- **The sold form is documented.** A Hoechst patent describes a commercially available liquid brand: about 40% dye acetate, 15% acetic acid and 45% water [2, 2:48–50 and 4:52–55].
- **A recipe leads to that salt.** Bayer gives a general procedure for acetate liquids [1, 7:13–30] and a worked example for this dye [1, Example 24, 15:57–16:38].
- **All recipes are laboratory charges** of about 1 mol or less. A present supplier names the same three feeds and steps [15], but no plant record was found: solvent, salt and scale are **OPEN**.
- **One tonne of liquid needs** about 140 kg *p*-anisidine, 197 kg Fischer's base and 175 kg dimethyl sulfate, and leaves about 1.4 t of aqueous liquor (*calculated*, with an **ASSUMED** 97% dye recovery after coupling).
- **The main obstacle is the solvent.** The worked example uses 1,2-dichloropropane, see [Hazards](#hazards-and-restrictions).

Labels: *calculated* is our own arithmetic, **ASSUMED** is an estimate for review, **OPEN** has no source yet. Numbers in brackets refer to the [source register](#source-register). Patents are cited as column:line.

## Product and functional unit

| Item | Value | Basis |
| --- | --- | --- |
| Dye | C.I. Basic Yellow 28, C.I. 48054 | [4] |
| Dye type | Diazamethine (hydrazone) dye. The indolium ring is joined to the aryl group through –CH=N–N(CH3)– | [2, 2:14–16] for the class; [4] for the structure |
| **Reference salt** | **Acetate**, C22H27N3O3, CAS 58798-47-3, EC 261-448-2 | [5]; 381.47 g/mol *calculated* |
| Same cation, other salts | Methyl sulfate, C21H27N3O5S, CAS 54060-92-3, 433.52 g/mol; chloride, C20H24ClN3O, 357.88 g/mol | [4]; masses *calculated* |
| **Sold form** | Liquid, about 40% dye acetate, 15% acetic acid, 45% water | [2, 2:48–50] |
| **Functional unit** | **1 t of this liquid at the plant gate** | Choice |

**Pure dye in the functional unit:** 1,000 × 0.40 = 400 kg of dye acetate, or 400 / 381.47 = 1.0486 kmol. The same dye cation as methyl sulfate would weigh 1.0486 × 433.52 = 454.6 kg. State the salt whenever a strength is quoted.

**Other sold forms.** The same patent lists a liquid with about 20% dye **chloride**, 10% acetic acid and 70% water [2, 6:2–5]. A present supplier offers powder and a liquid in 1,000 kg tanks under this dye name, without giving the salt of the liquid [9]. Tolerances, density and the meaning of trade strengths such as "250%" are **OPEN**.

## Evidence of manufacture

| Evidence | What it shows | What it does not show |
| --- | --- | --- |
| US statistics for 1976 list two makers: GAF, and Mobay's Verona division [6, pp. 88, 111] | Reported or estimated US production or sales | Tonnage, salt, route |
| US statistics for 1984 list one maker, BASF Wyandotte [7, pp. 62, 82] | As above | As above |
| Hoechst calls the 40% acetate liquid commercially available [2, 2:48–50] | The salt and strength were on the market in the 1980s | Maker and route |
| A present supplier outlines the route: diazotised *p*-anisidine, coupling with Fischer's base, methylation with dimethyl sulfate [15] | The chemistry chosen here is the one offered today, by the supplier's own statement | Independent proof, solvent, plant, tonnage; its product is given as the methyl sulfate |
| The methyl sulfate is listed as REACH registered [4]; the acetate is on the ECHA and US TSCA lists shown by PubChem [5] | The substances are known to regulators | Present sales or tonnage |

Plant capacity, batch size and a present producer of the acetate are **OPEN**.

## Route selection

| Route to the same dye | Recipe evidence | Decision |
| --- | --- | --- |
| **A. One-pot coupling, methylation in 1,2-dichloropropane, change to acetate** | 123 g *p*-anisidine batch [1, Examples 20 and 24] | **Reference:** the only recipe read that ends in the acetate liquid |
| B. As A with chlorobenzene, solvent steamed off, dye salted out | Same batch [1, Example 20, 13:50–14:43] | Variant. Gives a solid drawn as the chloride, and a salt-laden filtrate |
| C. As B or A, but evaporated to dryness | [1, Examples 21 and 22, 15:26–47] | Variant. Gives methyl sulfate or mainly chloride powder |
| D. Dye base methylated in a water and dichloropropane mixture | 154 g dye base batch [3, Example 3, 6:54–7:17] | Used only as a yield check |
| E. Start from 2,3,3-trimethylindolenine and methylate twice | 123 g *p*-anisidine batch [1, Example 26, from 16:53] | Rejected for now: avoids Fischer's base but needs more dimethyl sulfate |

**Other dyes considered.** Basic Yellow 11 had five listed US makers in 1976 [6, p. 88], more than Basic Yellow 28, but no recipe with charges was read for it. Basic Yellow 21 is also sold as a liquid, with 20% dye chloride [2, Example 21], again without a recipe read. Quinophthalone disperse yellows belong to the same encyclopedia chapter but are a different, uncharged product; they stay unassigned.

## Boundary and sequence

**Inside:** coupling, phase separations, methylation, destruction of leftover dimethyl sulfate, change of anion, solvent evaporation and recovery, dilution to strength, vent treatment, collection of the three liquors.

**Outside:** making *p*-anisidine, Fischer's base and dimethyl sulfate; final effluent treatment; packing; dyeing.

1. **Couple.** Stir *p*-anisidine, acetic acid and water under nitrogen at 10 °C and add Fischer's base. Add sodium nitrite solution at 10 °C over 1 h, let the batch warm to 19 °C, then heat gently. The reaction then heats itself; the solvent is fed in from 33 °C and the peak is about 61–62 °C [1, 13:50–14:7].
2. **Separate.** Add the rest of the solvent, warm to at most 70 °C and draw off the water [1, 14:9–12 and 15:60–61].
3. **Methylate.** At 40 °C add magnesium oxide, then dimethyl sulfate over 1 h and a little water over the next hour. Stir for 6 h with a second, smaller charge of dimethyl sulfate. Less than 0.03% unmethylated dye remains [1, 14:12–21].
4. **Wash acid.** Add water, set the pH to 2.5–5 with hydrochloric acid and draw off the water [1, 14:21–23 and 15:61–62].
5. **Change the anion.** Add water and 45% caustic soda at 20 °C, stir for 3 h to pH 9–10 and draw off the water. The dye stays in the solvent as its hydroxide [1, 15:62–67 and 7:18–24].
6. **Form the acetate.** Add acetic acid and evaporate the solvent under vacuum [1, 15:67–16:27].
7. **Standardise.** Dilute with acetic acid and water to the sold strength [1, 7:27–30].

**A gap between the sources.** Example 24 finishes with a water-miscible solvent such as a glycol, an emulsifier, acetic acid and water [1, 16:27–38]. The brand in [2] names only dye, acetic acid and water. We use the brand composition; that this batch dissolves without glycol or emulsifier is **ASSUMED**. The brand may also have been made by another route.

## Reactions

B is the dye base, C19H21N3O (307.39 g/mol). D⁺ is the dye cation, C20H24N3O⁺.

1. C7H9NO + C12H15N + HNO2 → B + 2 H2O (nitrous acid from NaNO2 + CH3COOH → HNO2 + CH3COONa)
2. B + (CH3)2SO4 → D⁺ CH3SO4⁻
3. D⁺ CH3SO4⁻ + NaOH → D–OH + CH3SO4Na
4. D–OH + CH3COOH → D⁺ CH3COO⁻ + H2O

Side reactions in the balance: (CH3)2SO4 + H2O → CH3OH + CH3HSO4, and 2 CH3HSO4 + MgO → Mg(CH3SO4)2 + H2O.

## Screening balance

### Laboratory batch and yields

| Charge | g | mol, *calculated* | Source |
| --- | ---: | ---: | --- |
| *p*-Anisidine | 123 | 0.9988 | [1, 13:51–54] |
| Fischer's base, **limiting** | 173 | 0.9985 | as above |
| Sodium nitrite | 70 | 1.0146 | [1, 13:54–55] |
| Acetic acid, coupling | 120 | 1.998 | [1, 13:51–52] |
| Dimethyl sulfate | 134 + 20 = 154 | 1.2209 | [1, 14:14–19] |
| Magnesium oxide | 6 | 0.1489 | [1, 14:13] |
| Caustic soda, 100 g at 45% | 45 | 1.1251 | [1, 15:63–64] |
| Acetic acid, anion change | 150 | 2.498 | [1, 15:67] |

- **Coupling yield, laboratory.** The same charges with the dye base isolated gave 299 g at 97.6% purity, stated as 291.6 g pure [1, Example 13, 11:55–12:8]. That is 291.6 / 307.39 = 0.9486 mol, or 0.9486 / 0.9985 = **95.0%** on Fischer's base. A second recipe gave 295 g at 98.9% [1, 12:33–35], which is the same yield. Using this figure for Example 24, where the base is not isolated, is **ASSUMED**.
- **Later steps.** Example 24 states no product mass. We **ASSUME** that 97% of the dye survives the two washes and the anion change.
- **Check on methylation.** 154 g of dye base (0.5010 mol if pure) gave 186 g of dried dye with less than 4% moisture [3, 6:55 and 7:14–17]. At 4% moisture that is 178.6 g of solid: 99.6% of theory if it is all chloride (179.3 g), or 82.2% if all methyl sulfate (217.2 g). The salt was not analysed and may hold sodium chloride, so this does **not** confirm the 97%.

**Scaling to 1 t of liquid.** Dye in the batch: 0.9486 × 0.97 = 0.9202 mol, or 0.9202 × 381.47 = 351.0 g of acetate. The factor is 400 / 351.0 = **1.1395 kg per batch gram**. Example: *p*-anisidine 123 × 1.1395 = 140.2 kg.

### Feeds

| Feed | kg/t liquid | Arithmetic |
| --- | ---: | --- |
| *p*-Anisidine | 140.2 | 123 × 1.1395 |
| Fischer's base | 197.1 | 173 × 1.1395 |
| Sodium nitrite | 79.8 | 70 × 1.1395 |
| Acetic acid, coupling | 136.7 | 120 × 1.1395 |
| Dimethyl sulfate | 175.5 | 154 × 1.1395 |
| Magnesium oxide | 6.8 | 6 × 1.1395 |
| Hydrochloric acid, 100% | 1.1 | Only enough to dissolve the leftover MgO (**ASSUMED**; charge not stated) |
| Caustic soda, 100% | 51.3 | 45 × 1.1395 |
| Acetic acid, anion change | 170.9 | 150 × 1.1395 |
| Acetic acid, dilution | 42.0 | 62.97 bound in the dye + 150 free − 170.9 |
| Water, coupling | 558.4 | (400 + 90) × 1.1395 |
| Water, methylation and acid wash | 248.4 | (18 + 200) × 1.1395 |
| Water, caustic wash | 176.6 | (100 + 55) × 1.1395 |
| Water, dilution | 422.7 | 441.6 in the product − 18.9 formed in reaction 4 |
| **Total** | **2,407.5** | |

### Products and liquors

| Outlet | kg/t liquid | Contents, kg |
| --- | ---: | --- |
| **Liquid dye** | **1,000.0** | Dye acetate 400.0, acetic acid 150.0, water 441.6, organic impurity 8.4 |
| Liquor 1, coupling water | 771.5 | Water 599.4, sodium acetate 94.8, acetic acid 67.3, unrecovered organics 9.1, nitrous acid 0.9 |
| Liquor 2, acid wash | 309.5 | Water 245.9, magnesium methyl sulfate 38.3, dye 14.1 (as methyl sulfate), methanol 9.9, magnesium chloride 1.4 |
| Liquor 3, caustic wash | 326.6 | Water 176.6, sodium methyl sulfate 140.6, caustic soda not accounted for 9.3 |
| **Total** | **2,407.6** | |

**Residual: 0.1 kg on 2,407.5 kg, from rounding** (0.0 kg unrounded). The liquors and the product water are set by difference from balanced reactions, so closure checks our arithmetic and not a plant. The three liquors add up to **1,407.6 kg**; all of the 983 kg of process water in steps 1 to 5 ends there, with the water formed.

**ASSUMED to close the balance:**

- Water is 1.00 kg/L. Product strengths are taken as exact although the source says "about".
- The 5% coupling loss is booked as dye base equivalent: 7.4 g per batch, the impurity of the isolated base (299 − 291.6), goes with the solvent into the product, and 7.9 g goes to liquor 1. True identities and split are **OPEN**.
- All dye lost after coupling (3%) is booked in liquor 2. The patent calls this water largely free of dye [1, 6:56–63], so the real loss may lie elsewhere.
- All leftover dimethyl sulfate, 1.2209 − 0.9486 = 0.2723 mol, reacts with water. Its residue is **OPEN**.
- No acetic acid or water leaves with the solvent vapour. Any acetic acid that does must be replaced.

**What the recipe data say independently:**

- *Coupling pH.* Nitrite turns 1.0146 mol of the acetic acid into acetate and leaves 0.984 mol. With an **ASSUMED** pKa of 4.76 the pH is 4.76 + log(1.0146 / 0.984) = 4.8. The patent reports 4.9 after coupling with the same charges [1, 16:41–44].
- *Magnesium oxide.* 0.1489 mol neutralises 0.298 mol of methyl hydrogen sulfate, slightly more than the 0.272 mol formed.
- *Caustic soda.* The anion change needs 0.920 mol and the charge is 1.125 mol. The 0.205 mol difference (9.3 kg/t) would leave the water far above the reported pH 9–10 [1, 15:65–66], so part of it is consumed by something the balance does not show. **OPEN**.

**Sensitivity to the ASSUMED 97% recovery** (each case rescales the whole batch):

| Dye recovery after coupling | *p*-Anisidine | Fischer's base | Dimethyl sulfate |
| --- | ---: | ---: | ---: |
| 90% | 151.1 | 212.5 | 189.1 |
| **97%** | **140.2** | **197.1** | **175.5** |
| 100% | 136.0 | 191.2 | 170.2 |

### Solvent loop and energy

- **Circulation.** Example 24 swaps the solvent of Example 20, which used 50 + 450 = 500 ml [1, 14:1–10]. Equal volume is **ASSUMED**. At a density of 1.158 kg/L [8] this is 0.500 × 1.158 × 1,139.5 = **660 kg per tonne of liquid**. It is not in the tables above because it returns to step 1.
- **Losses.** No recovery figure was found. At an **ASSUMED** 2% loss the make-up is 13 kg/t. The split between vent, liquors and product is **OPEN**.
- **Evaporation.** With a latent heat of 122 Btu/lb, or 284 kJ/kg [8], evaporating the solvent takes 660 × 284 / 3,600,000 = 0.052 MWh, about **52 kWh/t**. Heating the batch, evaporated water and acetic acid, vacuum and condenser cooling are not included.
- Reaction heats, cooling at 10 °C, stirring power and metered plant energy are **OPEN**.

## Wastewater

- **Liquor 1** is a sodium acetate and acetic acid buffer. Acetate recovery is worth a check.
- **Liquors 2 and 3** carry the methyl sulfate ion, 34.5 + 116.5 = 151 kg/t (*calculated* from the two salts). It comes from the choice of the acetate salt and from the excess dimethyl sulfate. Selling the methyl sulfate would avoid most of liquor 3.
- Colour, chemical oxygen demand, dissolved chlorinated solvent and treatability are **OPEN**. Equipment cleaning water is not included. Discharged dye baths belong to [#958](958-textile-dye-wastewater.md).

## Hazards and restrictions

**Not a safety assessment.** Company notifications are not harmonised classifications.

| Substance | Finding | Source |
| --- | --- | --- |
| Basic Yellow 28 acetate | Most notifiers report harmful if swallowed, serious eye damage and very toxic to aquatic life with long-lasting effects | [5] |
| *p*-Anisidine | EU classification: fatal if swallowed, inhaled or in contact with skin; organ damage on repeated exposure; very toxic to aquatic life. US limit for the *o*- and *p*-isomers 0.5 mg/m³, with skin notation | [10], [11] |
| Fischer's base | Notified as harmful if swallowed, irritating to skin and very toxic to aquatic life | [12] |
| Dimethyl sulfate | US limit 1 ppm (5 mg/m³), with skin notation. Listed waste U103 when discarded | [11], [14] |
| 1,2-Dichloropropane | US EPA calls it likely to be carcinogenic to humans. Its 2026 **draft** evaluation finds unreasonable risk to workers under 11 conditions of use. Listed waste U083 when discarded | [13], [14] |

- **Solvent choice is a gate.** Do not carry 1,2-dichloropropane into a design without a substitution review. Chlorobenzene is the documented alternative for methylation [1, 14:9–21], but the acetate step in it has no worked example here: **OPEN**.
- **Residual dimethyl sulfate** can reach the liquid product, because the dye is never isolated. Set a limit and a test before design.
- **Heat.** Coupling heats itself from about 33 to 62 °C even at laboratory scale [1, 13:58–14:7]. Calorimetry, diazonium stability and nitrous gas release are **OPEN**.
- **US waste rule K181** covers azo, triarylmethane, perylene and anthraquinone dyes [14, § 261.32(b)–(c)]. Methine dyes are not named, although this dye is made by an azo-type coupling. *o*-Anisidine is on its list of constituents, so the isomer content of the *p*-anisidine matters. A specialist must confirm how the rule applies.

## Overlap with other work

| Work | Division |
| --- | --- |
| [Cationic dyes, #897](897-cationic-dyes.md) | Owns Basic Blue 41, an azo dye methylated in butyrolactone. It leaves Basic Yellow 28 to this issue. Shared: dimethyl sulfate handling |
| [Azo dyes, #863](863-azo-dyes.md) | Owns Acid Orange 7. Similar diazotisation, but an anionic dye with no methylation |
| [Disperse dyes, #953](953-disperse-dyes.md) | Owns Disperse Red 1, an uncharged dye for polyester |
| [Fluorescent dyes and pigments, #1001](1001-fluorescent-dyes-pigments.md) | Owns a daylight fluorescent pigment. No shared step |
| [#1333](https://github.com/ChemE-as-Code/process-library/issues/1333) sensitising dyes, [#1262](https://github.com/ChemE-as-Code/process-library/issues/1262) triarylmethane dyes | Photographic cyanines and triarylmethane dyes stay there |
| [Dialkyl sulfates, #949](949-dialkyl-sulfates.md) | Proposed supply of dimethyl sulfate |
| [Acrylic fibre, #994](994-acrylic-fibre.md) | The fibre this dye colours |
| `acetic-acid-1`, `sodium-nitrite-1`, `chlor-alkali-1` | Library processes for direct feeds |

The library has no process for *p*-anisidine, Fischer's base or 1,2-dichloropropane as a product.

## Open questions

**Keep P3** until these are answered:

1. A plant recipe, batch size or capacity for this dye, with the solvent and final salt of a present producer.
2. Measured dye recovery from coupling to finished acetate liquid.
3. A solvent that passes a substitution review and still allows the caustic wash and phase separation.
4. Analysis of a sold liquid: assay, salts, residual dimethyl sulfate, solvent, *p*-anisidine and density.
5. Analysis of the three liquors, including where the extra caustic soda goes.
6. Supply and inventory for *p*-anisidine and Fischer's base.
7. Solvent losses, reaction heats and metered energy.

## Source register

Only sources that were opened are listed. Facts are restated in our own words. Free access to a patent gives no freedom to operate. US patent text is typically free of copyright unless a notice in the patent says otherwise ([USPTO terms](https://www.uspto.gov/terms-use-uspto-websites)).

| No. | Source | Read | Access and terms |
| --- | --- | --- | --- |
| 1 | R. Raue, H.-P. Kühlthau (Bayer AG), [US 4,376,728](https://patents.google.com/patent/US4376728A/en), 15 March 1983 | Cols. 1–16 | US patent, facts only |
| 2 | M. Hähnke, S. Ong, K. Hohmann (Hoechst AG), [US 4,765,797](https://patents.google.com/patent/US4765797A/en), 23 August 1988 | Description, Examples 1–25 | As 1 |
| 3 | K.-F. Lehment, R. Raue, H. Gleinig (Bayer AG), [US 4,281,112](https://patents.google.com/patent/US4281112A/en), 28 July 1981, same family as [EP 0 023 671](https://patents.google.com/patent/EP0023671B1/en) | Cols. 1–7 | As 1 |
| 4 | PubChem, [CID 9570625](https://pubchem.ncbi.nlm.nih.gov/compound/9570625), Basic Yellow 28 | Identifiers, synonyms, regulatory section | Free to read; terms of the original contributors apply. Facts only |
| 5 | PubChem, [CID 162867](https://pubchem.ncbi.nlm.nih.gov/compound/162867), the acetate | Identifiers, synonyms, GHS section, source list | As 4 |
| 6 | US International Trade Commission, [Synthetic Organic Chemicals, 1976](https://archive.org/details/micro_IA41153510_0291) | Printed pp. 88 and 111 | US government report |
| 7 | US International Trade Commission, [Synthetic Organic Chemicals, 1984](https://archive.org/details/micro_IA41152806_0873) | Printed pp. 62 and 82 | As 6 |
| 8 | US Coast Guard CHRIS sheet, [1,2-dichloropropane](https://cameochemicals.noaa.gov/chris/DPP.pdf), on NOAA CAMEO Chemicals | Items 9.7 and 9.12 | US government data sheet |
| 9 | Emperor Chemical, [Basic Yellow 28](https://emperordye.com/tds/basic-yellow-28.html), undated | Appearance and packing | Supplier page, all rights reserved. Used only as evidence of an offer |
| 10 | PubChem, [CID 7732](https://pubchem.ncbi.nlm.nih.gov/compound/7732), *p*-anisidine | GHS section, entry from Regulation (EC) No 1272/2008 | As 4 |
| 11 | [29 CFR 1910.1000](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1000.xml), 2023 edition | Table Z-1, rows for anisidine and dimethyl sulfate | US regulation, public domain |
| 12 | PubChem, [CID 8351](https://pubchem.ncbi.nlm.nih.gov/compound/8351), Fischer's base | GHS section | As 4 |
| 13 | US EPA, [news release on the draft risk evaluation of 1,2-dichloropropane](https://www.epa.gov/chemicals-under-tsca/epa-releases-draft-risk-evaluation-12-dichloropropane-advances-review-under), 2026 | Full page | US government work |
| 14 | 40 CFR [261.32](https://www.ecfr.gov/current/title-40/section-261.32) and [261.33](https://www.ecfr.gov/current/title-40/section-261.33) | K181 entry with paragraphs (b) and (c); U083 and U103 | US regulation, public domain |
| 15 | Hengshui Bohai Chemical Technology, [C.I. Basic Yellow 28](https://www.basicdye.com/product/en/BasicYellow28.html), undated | Identity and manufacturing line | As 9 |

Molar masses are *calculated* with the atomic masses of the `chemicals` 1.5.2 package (MIT licence). The two encyclopedia articles named in the issue were not opened, and nothing was taken from them.
