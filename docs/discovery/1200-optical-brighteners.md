---
stage: design-brief/v1
issue: 1200
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: dyes and pigments
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Optical brighteners (fluorescent whitening agent FWA-1 for laundry powder)

[Issue #1200](https://github.com/ChemE-as-Code/process-library/issues/1200) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed*

Numbers in parentheses point to the source register. A figure is either cited, *calculated* from cited
figures, **ASSUMED** (our choice) or **OPEN** (not available to us).

## Answer

- **Product:** FWA-1, the disodium salt of
  4,4'-bis[(4-anilino-6-morpholino-1,3,5-triazin-2-yl)amino]stilbene-2,2'-disulfonic acid,
  **CAS 16090-02-1** (2, p. 6), sold as a **spray-dried powder in the white β crystal form with 67 wt% active
  on dry matter** (1, p. 19, l. 14).
- **Route:** cyanuric chloride is condensed in water with diaminostilbene-disulfonic acid (DAS), then
  aniline, then morpholine. The product is steam-stripped, standardised with salt and soda, and spray-dried.
- **Boundary:** DAS and cyanuric chloride are both **purchased**.
- **Main result per tonne of powder:** 283 kg DAS, 283 kg cyanuric chloride, 136 kg aniline and 126 kg
  morpholine (*calculated*, at an **ASSUMED** 91% yield on DAS). Out go **4.5 t of salt filtrate with
  149 kg of NaCl** and 2.8 t of strip condensate.
- **Evidence:** one patent gives every main charge of a batch in a 5 m³ reactor (1, pp. 18–19). It gives no
  product mass. **No yield is sourced for the aniline or the morpholine step on this product.**
- **Deployment:** several producers made FWA-1 in Europe in 2004 (2, p. 10). No plant is verified for the
  selected configuration, so the issue's "unverified" line stands.
- **Recommendation:** keep **P3** and do not open a process folder yet.

## Which brightener, and in which form

| Candidate | Decision |
| --- | --- |
| **FWA-1**, a DAS-triazine brightener | **Selected.** It is the most important member of the classical stilbene type in household detergents (2, p. 9), and the only one for which we found a full set of charges at plant size (1) |
| Dianilino analogue, same chemistry with aniline in both positions | Variant. A US patent gives a batch from 500 lb of DAS (3, col. 11, l. 26–67). Used below as a yield check |
| Water-soluble DAS types with extra sulfonic groups, sold as liquids | Variant. They are desalted by membrane instead of filtered (4, col. 6, l. 19–40) |
| Distyrylbiphenyl types | Not selected. A different chemistry without cyanuric chloride |
| Alkoxynaphthalimides | Minor class, passed here by the [#1099 brief](1099-naphthalimide-dyes.md). Not worked out |

More than 90% of FWA-1 goes into household detergents, at 0.05–0.15% of the detergent; the rest goes to
textiles and paper (2, p. 9). European use was about 2,100 t of active ingredient in 2001 (2, p. 10).

| Product form | Decision |
| --- | --- |
| Disodium salt, β crystals, spray-dried and standardised | **Selected.** The detergent maker doses a free-flowing solid of fixed strength |
| Disodium salt, α crystals | Rejected. The α form is yellow and discolours the detergent (5, col. 1, l. 32–35) |
| Free acid | Variant. Made by acidifying the finished slurry (6, col. 6, l. 26–52) |
| Unstandardised powder | Variant. The same patent spray-dries it without soda or added salt (1, p. 21, l. 12–16) |
| Aqueous dispersion | Variant. It avoids the dryer. A stable recipe is **OPEN** |

### Product specification

| Property | Value | Basis |
| --- | --- | --- |
| Active FWA-1 | 67 wt% of dry matter | (1, p. 19, l. 12–15) |
| Water | 4 wt% | **ASSUMED**; the patent gives none |
| Active FWA-1 as sold | **64.3 wt%** | *calculated*: 0.67 × 0.96. Trade products typically hold 60–70%, with under 1% by-products and the balance salt and water (2, p. 9) |
| Residual aniline / morpholine | 2.2 / 0.8 ppm | Measured on this batch (1, p. 19, l. 19–20) |
| Dispersant, soda | see balance | (1, p. 19, l. 12–13) |
| Particle size, bulk density, colour | **OPEN** | For cold washing the crystals can be wet-ground to 1–10 µm (5, col. 3, l. 5–20). That step is not included |

## Functional unit and boundary

**1,000 kg of FWA-1 powder at 64.3 wt% active, as it leaves the spray dryer.** Packing is outside.

```text
cyanuric chloride, ice, water, wetting agent
        |
        v
 [1: DAS condensation, <5 °C, pH 4.5-5] <--- DAS + caustic; soda ----> CO2
        |
        v
 [2: aniline, 30-35 then 85 °C, pH 7-8] <--- aniline, caustic
        |
        v
 [filter press] ---> filtrate: NaCl, organics ---> pretreatment, wastewater plant
        | wet cake
        v
 [3: morpholine, 85-98 °C, pH 9.5-10.5] <--- water, morpholine, caustic
        |
        v
 [water distillation, 5-6 h, alpha to beta] ---> condensate: traces of amines ---> wastewater plant
        |
        v
 [standardising, 24-28% solids] <--- dispersant, soda, salt, water
        |
        v
 [spray dryer] ---> vapour and dust to filter/scrubber
        |
        v
   FWA-1 powder
```

Conditions: (1, p. 18, l. 2 to p. 19, l. 18).

| Item | Decision | Library link |
| --- | --- | --- |
| Cyanuric chloride | **Purchased** | [#937 brief](937-cyanuric-acid-cyanuric-chloride.md) makes it. The [#1576 brief](1576-chlorinated-isocyanurates.md) does **not** supply it: its product is a chlorinated isocyanurate, a different triazine |
| DAS, free acid, CAS 81-11-8 (2, p. 9) | **Purchased** | **No library entry.** It is made from 4-nitrotoluene-2-sulfonic acid by oxidative coupling (hypochlorite or air) and reduction with iron (2, p. 9). That chain has its own salt and iron-sludge wastes, so it should be a separate candidate |
| Aniline, morpholine | Purchased | `aniline-1`, `morpholine-1` |
| Caustic soda, soda ash | Purchased | `chlor-alkali-1`, `soda-ash-1`. Salt has no process folder |
| Dispersant | Purchased | The [#1499 brief](1499-naphthalenesulfonate-formaldehyde-condensates.md) covers the same chemistry, a naphthalenesulfonate-formaldehyde condensate. Its product is a liquid concrete admixture; suitability here is **OPEN** |
| Wastewater treatment, dryer fuel, cooling and ice making | Outside, counted as demands | Treatment of this effluent is **OPEN** |
| Consumers | Outside | [Laundry powder, #1062](1062-laundry-detergent.md): that brief lists no brightener yet. [Paper, #1136](1136-paper-paperboard.md): that brief leaves the brightener type open, and FWA-1 is a minor paper grade |

## Reactions

Written for one mole of product. DAS is C₁₄H₁₄N₂O₆S₂.

| Step | Reaction |
| --- | --- |
| 0. Neutralise DAS | C₁₄H₁₄N₂O₆S₂ + 2 NaOH → C₁₄H₁₂N₂Na₂O₆S₂ + 2 H₂O |
| 1. First chlorine | C₁₄H₁₂N₂Na₂O₆S₂ + 2 C₃N₃Cl₃ + Na₂CO₃ → C₂₀H₁₀Cl₄N₈Na₂O₆S₂ + 2 NaCl + CO₂ + H₂O |
| 2. Second chlorine | C₂₀H₁₀Cl₄N₈Na₂O₆S₂ + 2 C₆H₇N + 2 NaOH → C₃₂H₂₂Cl₂N₁₀Na₂O₆S₂ + 2 NaCl + 2 H₂O |
| 3. Third chlorine | C₃₂H₂₂Cl₂N₁₀Na₂O₆S₂ + 2 C₄H₉NO + 2 NaOH → C₄₀H₃₈N₁₂Na₂O₈S₂ + 2 NaCl + 2 H₂O |
| **Overall** | C₁₄H₁₄N₂O₆S₂ + 2 C₃N₃Cl₃ + 2 C₆H₇N + 2 C₄H₉NO + 6 NaOH + Na₂CO₃ → C₄₀H₃₈N₁₂Na₂O₈S₂ + 6 NaCl + CO₂ + 7 H₂O |

Molar masses, kg/kmol (*calculated* with (8)): DAS 370.40, cyanuric chloride 184.41, aniline 93.13,
morpholine 87.12, FWA-1 924.91, NaCl 58.44. CO₂ release in step 1 follows from the pH of 4.5–5.

**Every mole of FWA-1 makes 6 moles of NaCl: 379 kg per tonne of active** (*calculated*). Four form
before the filter and two after it.

### Yield of each step

| Step | Best open evidence | Status for FWA-1 |
| --- | --- | --- |
| 1. DAS | DAS no longer detectable (1, p. 18, l. 13–14). A titration of cyanuric chloride with DAS stops at 99% of theory (4, col. 5, l. 58–63) | End point sourced. **Isolated yield OPEN** |
| 1 and 2, but with morpholine second | 251 g at 88.2% active from 1,041 g of 11% DAS salt (7, col. 11, l. 4–23): **98.7% on DAS** (*calculated*) | Sourced for the reverse order of amines |
| 2. Aniline | None | **No sourced yield** |
| 3. Morpholine on the anilino intermediate | None | **No sourced yield** |
| All three, dianilino analogue | 1,250 lb from 500 lb of DAS (3, col. 11, l. 26–67): 98.6% (*calculated*; dried weight, no assay) | Analogue only |
| All three, with 3-methoxypropylamine in place of morpholine | 91% of theory after crystallising, filtering and washing (9, col. 5, l. 52 to col. 6, l. 51) | Analogue only |

**Reference: 91% on DAS, ASSUMED** from the last row. We chose the lower analogue because it includes
the isolation losses. The charges set a ceiling: the batch holds 0.950 mol of morpholine and
0.955 mol of aniline per mole of position to fill, so **the yield on DAS cannot exceed 95.0%**
(*calculated* from the charges below). The patent holds the amines short on purpose, at 0.95–0.98 mol
per mole of cyanuric chloride (1, p. 8, l. 6–9), to leave little free amine in the product.

## Mass balance

Basis: (1, Example 5, p. 18, l. 1 to p. 19, l. 20). At 91% yield, one batch gives 0.3685 kmol of FWA-1, which is 340.8 kg of active and
**529.9 kg of powder** (*calculated*).

| In | kg/batch | kg/t powder | Basis |
| --- | ---: | ---: | --- |
| DAS | 150.0 | 283.1 | (1, p. 18, l. 8), taken as 100% pure (**ASSUMED**) |
| Cyanuric chloride | 150.0 | 283.1 | (1, p. 18, l. 4), as above |
| Aniline | 72.0 | 135.9 | (1, p. 18, l. 16) |
| Morpholine | 67.0 | 126.4 | (1, p. 19, l. 2) |
| Caustic soda, as NaOH | 91.4 | 172.4 | 32.4 kg to dissolve DAS (1, p. 18, l. 8); 59.0 kg *calculated* for steps 2 and 3 |
| Soda ash, step 1 | 39.1 | 73.7 | *calculated* from the reaction |
| Soda ash in the product | 25.0 | 47.2 | (1, p. 19, l. 13) |
| Salt added | 88.9 | 167.8 | *calculated*, to reach 67% active |
| Dispersant | 3.75 | 7.1 | (1, p. 19, l. 12), taken as dry (**ASSUMED**) |
| Wetting agent | 1.5 | 2.8 | (1, p. 18, l. 2–4) |
| Ice | 600.0 | 1,132.2 | (1, p. 18, l. 2) |
| Process water | 2,758.8 | 5,205.9 | 300 + 1,300 + 1,000 kg (1, p. 18, l. 2 and 8; p. 19, l. 1), plus 158.8 kg *calculated* to reach 26% solids |
| Water in 30% caustic and 25% soda solution | 330.4 | 623.4 | *calculated* |
| Water fed during distillation | 1,500.0 | 2,830.6 | (1, p. 19, l. 7), see the note |
| **Total in** | **5,877.7** | **11,091.5** | |

| Out | kg/batch | kg/t powder | Basis |
| --- | ---: | ---: | --- |
| **FWA-1 powder** | 529.9 | **1,000.0** | |
| Filtrate | 2,402.0 | 4,532.7 | *calculated* below |
| Strip condensate | 1,502.8 | 2,835.8 | 1,500 kg of water, plus all unreacted morpholine (**ASSUMED**) |
| Water evaporated in the dryer | 1,426.7 | 2,692.3 | *calculated* from 26% solids, the middle of 24–28% (1, p. 19, l. 15–16) |
| CO₂ from step 1 | 16.2 | 30.6 | *calculated* |
| **Total out** | **5,877.7** | **11,091.5** | Closes to 0.01 kg/t; printed rows are rounded |

The closure holds **by construction**: the filtrate, salt and make-up water are found by difference. It
checks our arithmetic, not the patent.

**Note on the distillation water.** The patent prints "1500g" fed at 300 L/h over 5 to 6 hours. That rate
needs 1,500–1,800 L, so we read it as 1,500 kg.

**Composition of the powder, kg/t** (*calculated*):

| Active | NaCl from step 3 | NaCl in the cake liquor | NaCl added | Soda | Dispersant | Water | Total |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 643.2 | 81.3 | 13.5 | 167.8 | 47.2 | 7.1 | 40.0 | 1,000.1 |

(The last 0.1 kg is rounding.)

**How the filtrate is found.** The cake is taken at 40 wt% moisture, the value of a laboratory run
(1, p. 15, l. 3), and with **no washing**, since the patent mentions none. The cake liquor has the salt
strength of the filtrate. The material short of 91% yield is counted as unreacted feed and all put in
the filtrate (**ASSUMED**; trade products hold under 1% by-products (2, p. 9)). Its real form is
**OPEN**: part of it will be hydrolysed or half-substituted.

### Checks against figures not used in the balance

| Check | Balance | Patent |
| --- | ---: | ---: |
| Caustic to dissolve DAS, mol per mol | 2.00 | 2 by reaction 0 |
| Solids after step 3 | 23.3 wt% | 22–26% preferred (1, p. 7, l. 25–26) |
| Condensate per kg of active | 4.4 | 6 down to 4 (1, p. 8, l. 23–24) |
| Active in dry powder without soda and added salt | 86.3% | 84.8%: 67% × 567 / 448, from the extinction values of the two powders (1, p. 19, l. 18; p. 21, l. 16) |

The last check assumes both extinction values were measured on the same basis, which the patent does not
say. These checks support the salt balance. They do not fix the yield: the solids figure changes little
between 85% and 95%.

### Sensitivity

The whole balance was rerun for each row.

| Case | Powder, kg/batch | DAS, kg/t | Cyanuric chloride, kg/t | NaCl in filtrate, kg/t | Filtrate, kg/t | Dryer water, kg/t |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Reference** | 529.9 | 283.1 | 283.1 | 149.1 | 4,533 | 2,692 |
| Yield 85% (**ASSUMED**) | 495.0 | 303.0 | 303.0 | 149.9 | 4,891 | 2,692 |
| Yield 94.9%, just under the amine limit | 552.6 | 271.4 | 271.4 | 148.5 | 4,324 | 2,692 |
| Cake at 58% moisture (**ASSUMED**, see below) | 529.9 | 283.1 | 283.1 | 133.9 | 4,078 | 2,692 |
| 24% solids to the dryer | 529.9 | 283.1 | 283.1 | 149.1 | 4,533 | 3,000 |
| 28% solids to the dryer | 529.9 | 283.1 | 283.1 | 149.1 | 4,533 | 2,429 |

The 58% case borrows from a finished-product cake with 42% active (5, col. 3, l. 6). That wetter cake brings so
much water that 26% solids is reached only if the 1,000 kg of re-slurry water is cut by 74 kg per batch.

## Salt and mother liquor

| Stream | kg/t powder | Contents | Route |
| --- | ---: | --- | --- |
| Filtrate after step 2 | 4,533 | 4,319 water; **149 NaCl (3.3 wt%)**; 61 unreacted feed (28 DAS salt, 27 cyanuric chloride, 6 aniline); 3 wetting agent | Pretreatment for organics, then the site wastewater plant (**ASSUMED**) |
| Strip condensate | 2,836 | Water, up to 5 morpholine, some aniline | Site wastewater plant (**ASSUMED**). Reuse as slurry water should be tested |
| Dryer exhaust | 2,692 water vapour | Dust | Bag filter or scrubber, solids returned (**ASSUMED**); dust loss **OPEN** |
| CO₂ | 31 | | Vent (**ASSUMED**) |

**Salt account, kg NaCl per t** (*calculated*): 243.9 formed + 167.8 added = 411.7 = 149.1 in the filtrate +
262.6 in the powder. If all the chlorine in the cyanuric chloride were released, 269.1 kg would form
instead of 243.9. The caustic for that extra hydrolysis is not in the balance and is **OPEN**.

- **The salt passes through a biological plant.** The route above treats the organics only. The saline
  discharge needs a permit and a receiving water, both **OPEN**.
- **Selling the salt in the product is the cheapest recovery on paper.** The powder needs 168 kg/t of added
  salt and the filtrate holds 149 kg/t. Using it means evaporating 4.3 t of water per tonne and accepting
  its organics in the powder, so the reference buys salt.
- **Leaving out the filter removes the filtrate.** The patent allows this (1, p. 9, l. 27 to p. 10, l. 3).
  All 6 moles of NaCl then stay in the powder. With the same yield and additives the active content
  falls to 64.0% of dry matter, or 67.1% without the soda (*calculated*). So the option can only just reach
  the 67% grade. All unreacted material would also stay in the powder.
- **Membranes are proven on a relative only.** Pressure permeation took a soluble DAS brightener from 3.5% to
  0.5% NaCl (4, col. 6, l. 19–37). FWA-1 is made as a slurry, so this does not transfer directly.

COD, toxicity and treatability of the filtrate are **OPEN**. No source we read gives a wastewater volume
measured at a plant.

## Energy

No source we read gives a plant's steam, fuel or power use. These are minimum evaporation duties only.

| Duty | Heat, GJ/t powder | Basis |
| --- | ---: | --- |
| Water distillation, 2,830.6 kg at 100 °C | **6.4** | *calculated* at 2,256.4 kJ/kg (8) |
| Spray dryer, 2,692.3 kg from slurry at 95 °C | **6.1** | *calculated* at 2,269.5 kJ/kg (8) |

- **Real dryer fuel is higher** and is **OPEN**: it includes the heat lost with the exhaust air. A patent on a
  related brightener used inlet air at 220–370 °C and kept the outlet below about 80 °C, preferably 75 °C, for a
  white powder (10, col. 5, l. 8–14). Whether FWA-1 needs that limit is **OPEN**.
- The distillation takes as much heat as the drying. Its condensate is the obvious source for heat
  recovery.
- Cooling: 1.13 t of ice per tonne of powder, plus chilled brine on the jacket (1, p. 18, l. 2 and 6).
  Ice-making power, brine duty, heating between steps, agitation and filtration are **OPEN**.

## Hazards

**Not assessed.** Points to resolve before any design:

- cyanuric chloride: heat and hydrogen chloride from hydrolysis if cooling is lost; dust when charging;
- CO₂ release and foaming in step 1;
- aniline handling, and aniline in the filtrate and condensate;
- morpholine: avoid any contact with nitrosating agents;
- explosibility of the organic powder in the dryer and bag filter;
- the fate of FWA-1 in water. The producers' draft assessment calls these brighteners poorly
  biodegradable in standard tests, and reports 85% adsorbed on sludge in one Swiss sewage works (2, p. 11).

## Open points

1. **Yield and product assay** of steps 2 and 3 for FWA-1, and the mass of powder per batch. This decides the feed
   use and the organic load.
2. **What the lost material becomes**, and how it splits between filtrate, condensate and powder.
3. **DAS supply:** open a candidate for 4-nitrotoluene to DAS. Its salt and iron waste may be larger than
   the waste shown here.
4. **Effluent:** COD, treatability, and a permitted outlet for the salt.
5. **Energy:** dryer fuel, steam, refrigeration and power from a real plant.
6. **Cake washing and moisture** at plant scale.
7. **Plant size and batch time.** One batch is 0.53 t of powder. The batch cycle and annual output are
   **OPEN**.

## Balance script

Reproduces the balance, the checks and the sensitivity table. Run it with
`uv run --no-project --with chemicals==1.5.2 python <file>`.

```python
from chemicals import iapws
from chemicals.elements import periodic_table as pt

mw = lambda **f: sum(pt[e].MW * n for e, n in f.items())
DAS, CC = mw(C=14, H=14, N=2, O=6, S=2), mw(C=3, N=3, Cl=3)
AN, MO = mw(C=6, H=7, N=1), mw(C=4, H=9, N=1, O=1)
NAOH, SODA, NACL = mw(Na=1, O=1, H=1), mw(Na=2, C=1, O=3), mw(Na=1, Cl=1)
CO2, W = mw(C=1, O=2), mw(H=2, O=1)
I2 = mw(C=32, H=22, Cl=2, N=10, Na=2, O=6, S=2)
FWA = mw(C=40, H=38, N=12, Na=2, O=8, S=2)


def case(y=.91, moist_cake=.40, tds=.26, active=.67, water=.04):
    das = 150 / DAS
    x = y * das                                       # kmol FWA-1 per batch
    act, step = x * FWA, 2 * x * NAOH                 # active; NaOH in each of steps 2 and 3
    soda, caustic_w = x * SODA, .7 / .3 * step
    liquor = 300 + 600 + 1300 + 108 * .7 + 2 * das * W + 3 * soda + x * W + caustic_w + 2 * x * W
    salt12, salt3 = 4 * x * NACL, 2 * x * NACL
    r, m = salt12 / liquor, moist_cake / (1 - moist_cake)
    cake_w = m * x * I2 / (1 - m * r)                 # water = m * (intermediate + salt)
    cake_s = r * cake_w
    das_salt = (das - x) * (DAS + 2 * (NAOH - W))
    short = das_salt + (150 - 2 * x * CC) + (72 - 2 * x * AN)
    filtrate = liquor - cake_w + salt12 - cake_s + short + 1.5
    dry = act / active
    added = dry - act - 25 - 3.75 - salt3 - cake_s
    powder = dry / (1 - water)
    slurry_w = dry * (1 - tds) / tds
    after3_w = cake_w + 1000 + caustic_w + 2 * x * W
    makeup = slurry_w - after3_w
    total_in = (150 + 150 + 72 + 67 + 32.4 + 2 * step + soda + 25 + added + 3.75 + 1.5 + 600
                + 2600 + makeup + 108 * .7 + 2 * caustic_w + 3 * soda + 1500)
    evap = slurry_w - (powder - dry)
    cond = 1500 + 67 - 2 * x * MO
    total_out = powder + filtrate + cond + evap + x * CO2
    solids3 = act + salt3 + cake_s
    k = 1000 / powder
    return dict(powder=powder, das=150 * k, cc=150 * k, aniline=72 * k, morpholine=67 * k, salt_added=added * k,
                filtrate=filtrate * k, filtrate_salt=(salt12 - cake_s) * k, filtrate_organics=short * k,
                condensate=cond * k, dryer=evap * k, salt_formed=6 * x * NACL * k, makeup=makeup * k,
                closure=(total_in - total_out) * k, solids3=solids3 / (solids3 + after3_w),
                condensate_ratio=1500 / act, unstandardised=act / (solids3 + 3.75),
                no_filter=act / (act + 6 * x * NACL + 25 + 3.75 + short + 1.5),
                no_filter_no_soda=act / (act + 6 * x * NACL + 3.75 + short + 1.5))


def latent(T):
    def h(rho):
        tau, d = 647.096 / T, rho / 322.
        return .46151805 * T * (1 + tau * (iapws.iapws95_dA0_dtau(tau, d) + iapws.iapws95_dAr_dtau(tau, d))
                                + d * iapws.iapws95_dAr_ddelta(tau, d))
    return h(iapws.iapws95_rhog_sat(T)) - h(iapws.iapws95_rhol_sat(T))


print("amine limits", 67 / MO / 2 / (150 / DAS), 72 / AN / 2 / (150 / DAS))
for kw in ({}, dict(y=.85), dict(y=.949), dict(moist_cake=.58), dict(tds=.24), dict(tds=.28)):
    print(kw, {n: round(v, 3) for n, v in case(**kw).items()})
r = case()
print("GJ/t", 1500 / r["powder"] * latent(373.15) / 1000, r["dryer"] * latent(368.15) / 1e6)
```

## Source register

Read on 30 December 2026, in the parts cited. Facts are restated in our own words; no text, table or
figure is copied. For patents, *col.* and *l.* are the printed column and line.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | [WO 2017/072788 A1](https://patents.google.com/patent/WO2017072788A1/en), *Improved optical brightening agent for detergent formulations and a process for preparing the same*, Deepak Nitrite Ltd, 4 May 2017. Printed pages and lines of the scan | Route, conditions, all batch charges, product strength | Published patent application. No open licence found for WIPO texts, so single facts only |
| 2 | HERA, [*Human & Environmental Risk Assessment: Fluorescent Brightener FWA-1*](https://heraproject.com/files/23-f-04-hera-fwa1(version%203_1%20).pdf), draft, October 2004. Printed pages 3–11 | Identity, trade strength, uses, tonnage, DAS route | No open licence found, so single facts only. Written by the producers' industry project |
| 3 | [US 3,951,960](https://patents.google.com/patent/US3951960A/en), *Novel crystalline forms of optical brighteners*, 1976. Example 7 | Yield of the dianilino analogue | US patent text: typically not under copyright, apart from marked notices |
| 4 | [US 6,121,444](https://patents.google.com/patent/US6121444A/en), *Process for preparing substituted 4,4'-diaminostilbene-2,2'-disulphonic acid salts*, 2000. Example 1 | End point of step 1, membrane desalting | As 3 |
| 5 | [US 4,326,982](https://patents.google.com/patent/US4326982A/en), *Process for the manufacture of fine-crystalline fluorescent brighteners of the bis-triazinylaminostilbene series in the β-crystal form*, Ciba-Geigy, 27 April 1982 | Crystal forms, grinding, cake strength | As 3 |
| 6 | [US 3,716,532](https://patents.google.com/patent/US3716532A/en), 1973. Example IV | Free-acid variant | As 3 |
| 7 | [US 7,585,333 B2](https://patents.google.com/patent/US7585333B2/en), *Triazinylaminostilbene disulphonic acid mixtures*, 2009. Preparative Example 1 | Yield of steps 1 and 2 in reverse amine order | As 3 |
| 8 | C. Bell et al., [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2: `elements.periodic_table` for atomic masses; `iapws` (IAPWS-95) for the heat of vaporisation | Molar masses, evaporation heat | MIT |
| 9 | [US 3,925,260](https://patents.google.com/patent/US3925260A/en), *Crystalline forms of 4,4'-bis-triazinylaminostilbene derivatives and processes for making same*, 1975. Example 1 | Yield of the methoxypropylamine analogue | As 3 |
| 10 | [US 4,549,980](https://patents.google.com/patent/US4549980A/en), *White modification of a bis-triazinyl amino stilbene optical brightener and a process for making the same*, 1985 | Spray-dryer temperatures | As 3 |

**Encyclopedia record, title only, no values used:** [Ullmann, *Optical Brighteners*](https://doi.org/10.1002/14356007.a18_153).
