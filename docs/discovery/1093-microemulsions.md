---
stage: design-brief/v1
issue: 1093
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
    document: 1093-microemulsions.md
    issue: 1093
    author: claude
  sha256: cd1678c717999b46612630780430a1e1632704562eff5b2b775960474e75797f
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Functional unit is 1 t of concentrate as sold, filled at the plant gate with packaging
          excluded; the batch is 5.04 t (a 6,300 L tank at 80 % and 1.0 t/m3, both ASSUMED) occupying
          the line 7.2 h at the sourced 0.7 t/h.
      feeds:
        state: present
        evidence: 'Recipe per tonne: 109.0 kg technical cypermethrin, 153.4 kg tristyrylphenol ethoxylate,
          82.6 kg of its triethanolamine phosphate salt, 118.0 kg isobutanol and 537.0 kg water, with
          fresh water raised to 549.1 kg in the loss balance.'
      product_grade_state:
        state: present
        evidence: Aqueous microemulsion concentrate (code ME), nominal 100 g/kg cypermethrin (101.4 g/kg
          calculated at the 930 g/kg technical minimum), transparent with no sediment, clear through a
          -5 to +45 C cycle; the FAO/WHO storage tests are OPEN.
      route:
        state: present
        evidence: Two routes are screened and the ready-made aqueous ME in a stirred tank is selected;
          the water-free concentrate that forms a microemulsion in the spray tank is rejected as a different
          product. There is no reaction and no high-shear step.
      boundary:
        state: present
        evidence: 'Batch boundary: receipt and warming of drums, blending, checks, filtration, filling,
          rinsing and rinse return inside; manufacture of cypermethrin, surfactants, isobutanol and containers,
          transport, dilution and spraying outside.'
      assumptions:
        state: present
        evidence: 'ASSUMED: ''cypermethrin'' read as technical grade at 930 g/kg, isobutanol read as 2-methylpropan-1-ol
          where the patent equates it with butan-2-ol, 80 % fill, 1.0 t/m3, the hold-up figures, the equal
          EC/ME split of the rinse water and 12 kg/t treated as evaporated.'
      comparison:
        state: present
        evidence: The Dongyang plant's ME recipe is recomputed to 200 kg actives, 180 kg solvent, 190
          kg surfactant and 430 kg water per tonne and set against this recipe as the same order of magnitude;
          Example 3 with cyclohexanol is compared at 94 g/kg (87 g/kg on technical grade) and 165 kg/t
          of co-surfactant against Example 1.
      target:
        state: absent
        evidence: Header agrees. The brief closes with 'Keep P3. The blending step is simple and well
          bounded. The value of a process depends on point 5' and six open points; no next work output
          (diagram, balance, batch record) is named.
    consistency:
      confirmed: true
      evidence: 'Recomputed: the recipe sums to 100.00 g and x10 gives 1,000.0 kg/t; 109.0 x 0.930 = 101.4
        g/kg active, and 109/0.93 = 117.2 kg if the patent meant pure active. Batch 6,300 L x 0.8 = 5.04
        t, 7.2 h at 0.7 t/h. Hold-up: wetted wall plus base at h = d = 2.0 m and 80 % full is 13.2 m2,
        x 0.1 mm = 1.3 L; 20 m of 50 mm bore = 39.3 L; filter 10 L; total 50.6 kg = 1.00 % of the charge,
        and an undrained filter would be 9.9 %. Filter waste 0.65 t/a over 5,000 t/a = 0.13 kg/t; flush
        60 kg/t used, 48 returned, 12 evaporated. The balance closes at 1,012.1 kg both ways, and the
        internal charge of 1,010.3 kg, the 10.1 kg heel and its 1.0 kg of cypermethrin in 48 kg of returned
        rinse all reproduce. Energy: 200,000 kWh over 5,000 t = 40 kWh/t; warming 109 kg by 30 K at 1.5
        kJ/(kg K) = 1.4 kWh. The eight items agree; the isobutanol / sec-butanol ambiguity is disclosed
        and leaves the mass unchanged.'
    sources:
      confirmed: false
      evidence: 'Confirmed in the text: [2] the 930 g/kg minimum and viscous liquid; [3] the microemulsion
        definition and both storage tests; [5] the 2.0% product, 2.08% active and the November 2013 letter;
        [6] 1,000 and 4,000 t/a, the 3,000 and 6,300 L tanks, 0.5 m3 filters, 0.7 t/h, the recipe inputs,
        430 t/a of water with 240 returned, 300 t/a of wash water, the 0.6 and 0.05 t/a wastes, 0.1% off-spec
        and 200,000 kWh/a. Not read: [1], [7] and [8] (host rate limit), [4] (robots rule), [9] and [10]
        (browser check). The recipe rests only on [1], so it is unverified. No mismatch found.'
    open:
    - 'Sources that could not be read: [1] the patent that carries the whole recipe, its temperature cycle
      and the co-surfactant naming, [7] the mixing order, times and density and [8] the water-free variant
      (all host rate limit); [4] the 2008 approval of a 5% product (robots rule); [9] and [10] the 28
      and 68 °C flash points (browser check). Needed: readable copies, first of [1], since no other source
      supports the feeds.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Measured heel, filter hold-up, rinse volume and electricity for one ME campaign, and how often rinse
      water can be reused, are later measurement work.
    - Flash point, density, viscosity and the clear temperature range of the recipe at plant scale belong
      to a later release plan.
    - Supply data for cypermethrin and both tristyrylphenol surfactants, which the brief says carry most
      of the footprint, are deferred to the inventory phase.
---
# Microemulsions: cypermethrin 100 g/kg insecticide concentrate

[Issue #1093](https://github.com/ChemE-as-Code/process-library/issues/1093) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Proposed, unreviewed · P3**

**Recommendation: model a stirred-tank batch blend of an aqueous cypermethrin microemulsion (formulation code ME).**
One tonne needs 109 kg of technical cypermethrin, 236 kg of surfactants, 118 kg of isobutanol
(identity ASSUMED, see [the recipe](#recipe-per-tonne)) and 537 kg of water.
There is no reaction and no high-shear step. Cypermethrin MEs have been registered or approved for production at 2 % and 5 %. A sold product at the
10 % strength of the recipe was not found and is **OPEN**.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
our arithmetic, **OPEN** what we could not source.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| **Functional unit** | **1 t of concentrate as sold**, filled at the plant gate, packaging excluded | – |
| Active content | Nominal 100 g/kg cypermethrin. The recipe gives 101.4 g/kg (*calculated*, 109.0 × 0.930) | Recipe [1]; technical grade at its 930 g/kg minimum [2, p. 7], ASSUMED |
| Appearance | Transparent, no visible matter or sediment | ME guideline, clause 7.23.1 [3, p. 165] |
| Storage | 0 °C for 7 days, at most 0.3 ml separated; 54 °C for 14 days, active content limit to be set | Clauses 7.23.5.1–2 [3, p. 166] |
| Stability shown by the recipe | Clear and fluid through a −5 to +45 °C cycle | [1, col. 5 l. 60–62]. The two storage tests above are **OPEN** |

**Why this is a microemulsion, and not a second [emulsions brief (#967)](967-emulsions.md).** Brief 967 covers a
bitumen macroemulsion: opaque, with droplets of about 5 µm, made by a mill and only kinetically stable. An ME is a
transparent, thermodynamically stable mixture, though often only within a limited temperature range [3, p. 164]. It
forms on simple mixing [1, col. 5 l. 11–14], so composition replaces mill power as the main design variable. The cost
is surfactant: 236 kg/t here against 3.5 kg/t of emulsifier in brief 967. The two share only tanks, pumps and filling.
Milky oil-in-water insecticides (code EW) and water-free emulsifiable concentrates (EC) are outside this brief.

## Evidence of commercial manufacture

| Evidence | What it shows | Limit |
| --- | --- | --- |
| Shenzhen Noposion Agrochemicals (深圳诺普信农化), 5 % cypermethrin ME, production approval HNP 44036-A4912 [4, p. 9, no. 287] | Named producer approved to make this active in this form. The same list approves its 10 % ME of a related pyrethroid, fenpropathrin (no. 286) | Approval ran to 8 September 2011. Tonnage and present production **OPEN** |
| Syngenta, Cypermethrin ME 2.0 % Concentrate, EPA Reg. No. 100-1302, 2.08 % active [5, pp. 1, 4] | Registered product, label accepted November 2013 | Weaker home-use grade. Making site and status in 2026 **OPEN** |
| Zhejiang Aisen Chemical (浙江埃森化学), Dongyang: 1,000 t/a of ME beside 4,000 t/a of EC [6, p. 25] | Industrial equipment, water, waste and power for an ME line | Planning report of January 2025, for herbicides. Start-up **OPEN** |

Deployment is **verified for cypermethrin ME as a product type**, and **unverified for this recipe and strength**.

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| Ready-made aqueous ME, stirred tank | Recipe: 100 g [1]. Similar pyrethroid ME: a 1,000 L recipe [7, col. 5 l. 28–43]. Planned line: 3,000 and 6,300 L tanks [6, p. 26] | **Reference** |
| Water-free concentrate that forms a microemulsion in the spray tank | 100 g laboratory batches [8, col. 4 l. 9–17] | Rejected. It is sold without water, so it is a different product |

## Recipe per tonne

Example 1 of US 5,334,585 [1, col. 5 l. 51–62] gives grams per 100 g. Multiplying by 10 gives kg/t.

| Component | Role | Patent, g | kg/t |
| --- | --- | ---: | ---: |
| Technical cypermethrin | Oil phase and active | 10.90 | 109.0 |
| Tristyrylphenol ethoxylate, 16 EO | Nonionic surfactant | 15.34 | 153.4 |
| Phosphate of the same ethoxylate, triethanolamine salt | Anionic surfactant | 8.26 | 82.6 |
| Isobutanol, read as 2-methylpropan-1-ol (ASSUMED) | Co-surfactant | 11.80 | 118.0 |
| Water | Continuous phase, ASSUMED | 53.70 | 537.0 |
| **Total** | | **100.00** | **1,000.0** |

**Unassigned remainder: 0.0 kg.** The patent sets water to make up 100 g, so closure is by construction. It says
"cypermethrin" without a purity. We read it as technical material (**ASSUMED**). If it means pure active, the product
holds 109 g/kg and needs 117.2 kg of technical grade (*calculated*). Antifoam, antifreeze and preservative are optional
[1, col. 5 l. 3–10] and left out.

**Which butanol?** The patent contradicts itself. Its list of co-surfactants gives "isobutanol (butan-2-ol)"
[1, col. 4 l. 31–32], but butan-2-ol is *sec*-butanol, a different compound. We read it as isobutanol,
2-methylpropan-1-ol (**ASSUMED**), because Example 1 and claim 12 say "isobutanol" with no second name. The
identity of the 118 kg/t, the link to `oxo-butanols-1` and the 28 °C flash point all rest on this reading. If
*sec*-butanol was meant, the mass stays the same, but the supplier and the flash point change.

**Neutralise the phosphate.** With the acid form, a similar 28 % recipe was clear at 20 °C but failed the temperature
cycle [1, col. 8 l. 57–68].

**Industrial cross-check.** The Dongyang ME inputs [6, pp. 26–27] add up to exactly 1,000 t for 1,000 t/a, so the
report's recipe also leaves no room for losses. Per tonne (*calculated*): 200 kg of herbicide actives, 180 kg of aromatic
solvent, 190 kg of surfactants and 430 kg of water. It lists no alcohol. Surfactant and water are of the same order as
here, but this does not validate our recipe.

## Batch boundary and operations

**Inside:** receipt and warming of drums, blending, checks, filtration, filling, rinsing and rinse return.
**Outside:** making cypermethrin, surfactants, isobutanol and containers; transport; dilution and spraying.

One batch is 5.04 t: a 6,300 L tank [6, p. 26] filled to 80 % (ASSUMED) at a density of 1.0 t/m³ (ASSUMED; 1.00 g/mL was
measured on a much weaker pyrethroid ME [7, col. 5 l. 44]). At the line rate of 0.7 t/h [6, p. 28] it occupies the line
for 7.2 h (*calculated*).

| Step | Reference case | Basis |
| --- | --- | --- |
| 1. Warm the cypermethrin | To 50 °C in a hot cabinet, so that it pumps | ASSUMED. The technical grade is a viscous liquid [2, p. 7] |
| 2. Charge | 70 % of the water, then both surfactants, then isobutanol | 60–75 % of the water first for strong products [7, col. 4 l. 3–6]. Order within the step ASSUMED; [1, col. 5 l. 11–14] calls the preparation not critical |
| 3. Add cypermethrin, stir | 1 h, closed tank, about 20 °C | 0.25–1 h [7, col. 4 l. 7–8]. Temperature ASSUMED; [1] gives none |
| 4. Add the remaining water | Stir until uniform | [7, col. 4 l. 9–11] |
| 5. Check | Clear by eye at 20 °C, and after cooling and warming a sample to −5 and +45 °C; active content; pH | Temperatures from [1]; release plan ASSUMED. A cloudy batch is corrected in the tank |
| 6. Filter | Basket filter, 0.5 m³ | [6, p. 26]. Mesh **OPEN** |
| 7. Fill | Automatic line into plastic containers | [6, pp. 26–27] |
| 8. Rinse | Water rinse kept for the next batch of the same product | The Dongyang line returns its rinse water [6, p. 102] |

## Losses

**Heel and lines** (*calculated*, for one rinse after every batch):

| Hold-up after draining | Arithmetic, all inputs ASSUMED except the tank and filter volumes | Litres |
| --- | --- | ---: |
| Tank wall film | 13.2 m² wetted (height = diameter = 2.0 m, 80 % full) × 0.1 mm | 1.3 |
| Lines | 20 m of 50 mm bore, left full | 39.3 |
| Filter | 2 % of 500 L after blowing down | 10.0 |
| **Total** | 50.6 kg / 5,040 kg = **1.0 % of the charge** | **50.6** |

An undrained filter would hold 500 L, or 9.9 % of the batch, so **draining the filter matters more than the tank heel**.

**Filter waste:** 0.6 t/a of residue and 0.05 t/a of spent cartridges for 5,000 t/a [6, p. 113], or 0.13 kg/t
(*calculated*). The report describes the residue as debris from the raw materials. We count it all as lost product.

**Off-spec product:** 0.1 %, returned to production [6, p. 113], so 1 kg/t is reworked and not lost.

**Flush:** 300 t/a of wash water, of which 240 t/a returns to production [6, p. 102]. Over 5,000 t/a this is 60 kg/t
used and 48 kg/t returned (*calculated*, shared equally by mass between EC and ME). The missing 12 kg/t is the report's
80 % wastewater factor. We treat it as evaporated (ASSUMED).

The equal split is a simplification. The report returns all 240 t/a to the ME recipe, as part of its 430 t/a of water
[6, p. 27], and its EC inputs list no water [6, p. 26]. The ME line therefore takes up 240 kg of rinse water per tonne of
ME (*calculated*), most of it probably from rinsing after EC. Our plant makes only ME, so it returns only its own rinse.

| Balance per tonne filled, kg | In | Out |
| --- | ---: | ---: |
| Fresh cypermethrin, technical | 109.0 | |
| Fresh surfactants, 153.4 + 82.6 | 236.0 | |
| Fresh isobutanol | 118.0 | |
| Fresh water, 537.1 + 12.0 | 549.1 | |
| Product filled | | 1,000.0 |
| Filter waste | | 0.1 |
| Rinse water evaporated | | 12.0 |
| **Total** | **1,012.1** | **1,012.1** |

**Closure residual: 0.0 kg**, at steady state with full rinse return. Inside the loop the tank is charged with
1,010.3 kg per tonne filled (1,000.13 / (1 − 0.01004)). The 10.1 kg heel holds 1.0 kg of cypermethrin and returns in
48 kg of rinse water. That 58.1 kg fits easily into the recipe's 537 kg of water. Without rinse return, the heel and
its active become hazardous waste. How often rinse can be reused before clarity or assay suffers is **OPEN**.

## Energy

| Item | kWh/t | Status |
| --- | ---: | --- |
| **Whole EC and ME project**, 200,000 kWh/a / 5,000 t/a [6, pp. 25, 27] | **40** | *Calculated* from a planned figure. The report does not split it by use |
| Mixing only, 1 kW/m³ for 1 h at 1.0 t/m³ | 1 | ASSUMED, not a measurement |
| Warming 109 kg of cypermethrin from 20 to 50 °C at 1.5 kJ/(kg K) | 1.4 | *Calculated*, heat capacity and temperatures ASSUMED, no cabinet losses |

Use 40 kWh/t for screening. Mixing and warming explain little of it. The rest may be ventilation (fans of 4,000 and
10,000 m³/h run 7,200 h/a [6, p. 96]), pumping and filling, but the split is **OPEN**.

## Hazards

**Not assessed.** Points for a later design:

- **Isobutanol is flammable**, with a closed-cup flash point of 28 °C [9]. Ventilate, earth and inert the tank as the
  area study requires, and keep the batch below that temperature. The flash point of the mixture is **OPEN**.
- **The patent prefers co-surfactants with a flash point above 50 °C** [1, col. 4 l. 47–48]. Isobutanol does not meet
  this. The higher-flash variant is Example 3 [1, col. 6], with cyclohexanol, closed-cup flash point 68 °C [10]. Per 100 g
  it has 9.40 g of cypermethrin, 14.26 g and 7.68 g of the same two surfactants, 16.46 g of cyclohexanol and 52.20 g of
  water, and it passed the same temperature cycle. We keep isobutanol because Example 1 meets the nominal 100 g/kg, while
  Example 3 gives only 94 g/kg, or 87 g/kg with 930 g/kg technical grade (*calculated*). It also needs 165 kg/t of
  co-surfactant instead of 118. Compare both recipes before any design.
- **Isobutanol vapour** from charging and filling is not in the balance. The Dongyang report does not quantify its
  solvent vapour either [6, p. 96], and its solvent is much less volatile.
- **Cypermethrin** is an insecticide. Contain spills, rinse water and firewater, and segregate it from herbicide lines.

## Library overlap

| Entry | Relation |
| --- | --- |
| `oxo-butanols-1` | Supplies isobutanol, if the co-surfactant is 2-methylpropan-1-ol (ASSUMED) |
| `ethanolamines-1` | Supplies triethanolamine for the phosphate salt |
| `fatty-alcohol-ethoxylates-1` | Same ethoxylation chemistry on another alcohol. Not a substitute without new phase tests |
| [Foam control agents, #1008](1008-foam-control-agents.md) | Silicone emulsion, a possible additive here |
| Cypermethrin, tristyrylphenol ethoxylate and its phosphate | **No library producer found.** They probably carry most of the footprint (ASSUMED) |

The review linked in the issue concerns microemulsions for treating produced water. That is a use, not a sold grade
with a recipe, so it was not chosen and no value from it is used.

## Open points

1. A sold 10 % cypermethrin ME with a public label, or a full recipe for the registered 2 % or 5 % grade.
2. Clear temperature range, storage tests, density, viscosity and flash point of the recipe at plant scale.
3. Technical cypermethrin purity behind the patent recipe.
4. Measured heel, filter hold-up, rinse volume and electricity for one ME campaign.
5. Supply data for cypermethrin and both tristyrylphenol surfactants.
6. Identity of the co-surfactant: isobutanol (2-methylpropan-1-ol, ASSUMED here) or *sec*-butanol (butan-2-ol), since the
   patent equates the two. A phase test with each alcohol would show which one gives the reported clear range.

**Keep P3.** The blending step is simple and well bounded. The value of a process depends on point 5.

## Source register

Read on 30 December 2026. Facts only, in our own words. No text, table or figure is copied. PDF page numbers are used.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Rhône-Poulenc Chimie, [US 5,334,585](https://patents.google.com/patent/US5334585A/en), col. 4 l. 31–32 and 47–48, col. 5 l. 1–62, col. 6 (Example 3), col. 8 l. 57–68, claim 12 | Recipe, co-surfactants, stability, mixing | US patent, facts only. No licence to practise implied |
| 2 | WHO, [specification 332/TC, cypermethrin](https://extranet.who.int/prequal/sites/default/files/doc_parts/WHOVC-SP_Cypermethrin_2024.pdf), December 2024, clauses 1 and 2.2, p. 7 | Technical grade | No open licence checked, facts only |
| 3 | FAO and WHO, [Manual on development and use of specifications for chemical pesticides](https://www.fao.org/3/cb8401en/cb8401en.pdf), 2nd ed., section 7.23, pp. 164–166 (printed 150–152) | Definition and tests for ME | CC BY-NC-SA 3.0 IGO (PDF p. 4), which does not allow reuse of its text here. Only facts, in our own words, are used |
| 4 | China NDRC, [pesticide production approvals, 2008, batch 7](https://www.ndrc.gov.cn/xxgk/zcfb/gg/200809/W020190905487876399017.pdf), p. 9, nos. 286–287 | Named producer | Government notice, facts only |
| 5 | US EPA, [stamped label, Reg. No. 100-1302](https://www3.epa.gov/pesticides/chem_search/ppls/000100-01302-20131114.pdf), 14 November 2013, pp. 1 and 4 | Registered product | EPA letter; the label is the registrant's text, facts only |
| 6 | Zhejiang Aisen Chemical, [environmental impact report, 5,000 t/a EC and ME line](https://zjjcmspublic.oss-cn-hangzhou-zwynet-d01-a.internet.cloud.zj.gov.cn/jcms_files/jcms1/web3557/site/attach/0/78833a82d4b646b8b137818122f74404.pdf), January 2025, pp. 25–28, 96, 102, 112–113 (printed page + 2) | Equipment, rate, water, waste, power | Published on a provincial government server. No open licence found, facts only |
| 7 | American Cyanamid, [US 4,904,695](https://patents.google.com/patent/US4904695A/en), col. 4 l. 1–11 and Example 14, col. 5 l. 25–44 | Mixing order and time, 1,000 L recipe, density | US patent, facts only |
| 8 | ISP Investments, [US 6,045,816](https://patents.google.com/patent/US6045816A/en), Example 1, col. 4 l. 9–24 | Water-free variant | US patent, facts only |
| 9 | PubChem, [isobutanol, CID 6560](https://pubchem.ncbi.nlm.nih.gov/compound/6560#section=Flash-Point), Flash Point, entry from the ILO–WHO safety cards | Flash point | Contributor terms apply, fact only |
| 10 | PubChem, [cyclohexanol, CID 7966](https://pubchem.ncbi.nlm.nih.gov/compound/7966#section=Flash-Point), Flash Point, entry from the ILO–WHO safety cards | Flash point | Contributor terms apply, fact only |

**Not used:** the Ullmann and Kirk-Othmer chapters were not read.
