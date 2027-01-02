---
stage: design-brief/v1
issue: 1006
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
  target: absent
acceptance:
  brief:
    document: 1006-foamed-plastics.md
    issue: 1006
    author: claude
  sha256: 622b91ce45dfce140b9027f66e755b235f987c08c48c9662731ee9d615feeb5d
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and boundary gives 1 t of unpackaged board at the gate at 49 kg/m3 (20.4 m3);
          the reference line rate is the patent example's 855 kg/h, and Mass balance works per tonne.
      feeds:
        state: present
        evidence: 'Formulation lists parts per 100 of virgin polystyrene with kg/t: two polystyrene grades
          882.35 and 98.04, flame retardant 12.75, talc 2.94, pyrophosphate 0.98, colorant 2.94, plus
          49.01 CO2 and 3.69 isobutane.'
      product_grade_state:
        state: present
        evidence: Extruded board, 49 kg/m3 at 75 mm, unpackaged at the plant gate, gas in the cells reported
          separately; strength, conductivity and fire class are marked OPEN.
      route:
        state: present
        evidence: Routes table selects continuous extrusion blown with 93/7 CO2/isobutane at 4.3 wt% on
          polymer, against four other blowing-agent cases, on the grounds of the highest documented rate.
      boundary:
        state: present
        evidence: Inside runs melting and mixing, gas injection, melt cooling, slot die, expansion, skin
          removal, trim regranulation and storage; resin and gas manufacture, packaging, conversion and
          post-dispatch gas release are outside.
      assumptions:
        state: present
        evidence: 'ASSUMED list in Formulation: recycled foam is 25 parts on 100 of virgin resin and is
          the line''s own trim at steady state, the 4.3% charge applies to all 125 parts, and the replacement
          flame retardant takes HBCD''s mass.'
      comparison:
        state: present
        evidence: Product and boundary compares the example with Sundolitt XPS 700, sold at 46-51 kg/m3
          for 60-80 mm, against the selected 49 kg/m3 and 75 mm.
      target:
        state: absent
        evidence: The closing section 'Before building the process' lists five things to find (retardant
          dose, retained gas, line electricity, resin stand-in, trim rate). No next output such as a diagram,
          stream table or model is named anywhere.
    consistency:
      confirmed: true
      evidence: Recomputed the 1000/102 = 9.804 kg/t conversion and every formulation row, the 5.375-part
        charge and its 93/7 split (49.01 and 3.69 kg/t), the 1,052.70 kg/t closure, the gas check 4.00/44.01
        + 0.30/58.12 = 0.096 mol, the throughput 0.687 x 0.091 x 4.6 x 60 x 49 = 845 kg/h against 820
        kg/h of solids (3%), the trim shares 16/91 and 25/127, the 28% width case, net output 659 kg/h,
        the isobutane split 0.26/0.68/2.75 and both audit conversions (24 and 42 kWh/m3). All agree; the
        HBCD figure prints 12,700 mg/kg where 12.75 kg/t gives 12,750, which is rounding only.
    sources:
      confirmed: false
      evidence: 'Source 1 confirmed for the whole recipe, the 4.3 wt% charge of 93/7 CO2 and isobutane,
        0.10 mol per 100 g, 855 kg/h and Table 1''s 687 mm, 75 mm and 49 kg/m3, and the 8 mm skins; source
        2 for 46-51 kg/m3 at 60-80 mm; sources 3 and 5 for the alternative charges and rates; source 6
        for 261 kg of blowing agent on 3,740 t; source 11 for the 7% and 100% factors; source 12 for both
        audit lines. Unreachable: sources 8, 9 and 10 (no content returned) carrying the F-gas, ozone
        and HBCD screen including the 75 mg/kg limit, source 4 (robots rule) for the CO2-only row and
        source 7 (robots rule), already declared not found.'
    open:
    - The recipe's flame retardant may not be used in the EU above 75 mg/kg and the brief carries HBCD
      at about 12,750 mg/kg only to close the balance; a permitted retardant with a sourced dose is needed
      before the feed list is buildable.
    - The EU restriction that forces the flame retardant out of the recipe rests on three legislative
      texts that could not be read, so the 75 mg/kg limit behind the open feed question is unverified;
      a readable copy of the persistent organic pollutants regulation is needed.
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Measured gas retention at dispatch, for CO2 and isobutane separately, and the emission split behind
      it (LCI work).
    - Line electricity and external heat metered against saleable output, which the brief leaves OPEN
      with only two screening audits.
    - Freedom to operate on the selected patent, flammable-gas safety and site permits, all explicitly
      not assessed.
---
# Foamed plastics: extruded polystyrene (XPS) insulation board

[Issue #1006](https://github.com/ChemE-as-Code/process-library/issues/1006) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Discovery only: no process ID is reserved.

**Recommendation: model a continuous XPS line at 49 kg/m³ and 75 mm, blown with carbon dioxide and a little
isobutane.** The reference is a patent example run at 855 kg/h with its full charge [1, 9:26-27]. One tonne of
board takes 980 kg of polystyrene, 19.6 kg of additives and 52.7 kg of blowing agent, calculated below.

**Three things limit a model today.**

- The recipe's flame retardant can no longer be used in the EU. Its replacement and dose are **OPEN**.
- The share of blowing agent still in the board at dispatch is **OPEN**.
- Line electricity per tonne is **OPEN**. Two plant audits give only a screening range per cubic metre.

Patent locations are written column:line, so 9:26-27 is column 9, lines 26 to 27.

## Product and boundary

**Functional unit:** 1 t of unpackaged board at the plant gate, density 49 kg/m³ [1, Table 1], so
1000 / 49 = 20.4 m³. The tonne counts polymer and additives. Any gas left in the cells is reported separately.

**Market comparison.** Sundolitt XPS 700 is sold at 46–51 kg/m³ for 60–80 mm thickness [2, p. 5]. The example
matches that density and thickness only. Its compressive strength, thermal conductivity and fire class are
**OPEN**, and the recipe is not attributed to Sundolitt.

**Inside:** melting and mixing, gas injection, melt cooling, extrusion through a slot die, expansion between
plates, skin removal, trimming, regranulation of trim, and storage to dispatch.

**Outside:** making polystyrene, additives and gases; packaging; conversion into finished articles; installation;
gas release after dispatch.

**Clash check.** `expandable-polystyrene-1` stops at expandable beads. `polystyrene-1` and
`high-impact-polystyrene-1` stop at solid resin, and `polystyrene-1` is the candidate feed. No library process
makes foam board. Polyurethane foam stays with #1149.

## Routes and demonstrated scale

| Blowing agent | Charge | Largest scale found | Decision |
| --- | --- | --- | --- |
| CO₂ 93 wt%, isobutane 7 wt% | 4.3 wt% on polymer [1, 9:2-8] | 855 kg/h, board 687 mm × 75 mm, 49 kg/m³ [1, 9:26-27 and Table 1] | **Selected.** Highest documented rate, full charge, sold density range |
| CO₂ and ethanol | 3.0 and 4.1 parts per 100 of mixture [3, 7:37-41] | 400 kg/h, 630 mm × 60 mm at the die, about 40 kg/m³ [3, 7:24-33 and Table 1] | Alternative without a hydrocarbon. Lower rate, and ethanol vapour to manage |
| CO₂ alone | 4.25 parts per 100 of resin [4, p. 4, para. 0033] | 53 mm and 90 mm extruders, 172 mm × 63 mm, 49.5 kg/m³ [4, p. 4, paras. 0028–0029; p. 5, Table 2, run b]. Rate **OPEN** | Simplest gas, but needs a special anionic polystyrene and has no rate |
| Isobutane, dimethyl ether and CO₂ | 3.31, 1.34 and 0.95 wt% of board [5, Table 1-1, Ex. 1] | 50 kg/h [5, Table 1-1] | Mostly flammable gas, low rate |
| CO₂, HFC-152a and dimethyl ether | Not usable, see note | One Dubai plant, 3,740 t of board in 2025 [6, p. 9] | Shows annual plant output, but contains an F-gas |
| CO₂ and methyl formate | **OPEN** | Line conversion at Feininger, Nanjing: equipment installed December 2012, trial run then pending [7, pp. 3–4] | Result of the trial not found |

**Note on the Dubai plant.** Its declaration gives 261 kg of blowing agent for 3,740,000 kg of board, or 0.007%
[6, p. 9]. The recipes above use roughly 4 to 7%. The unit may be wrong, so no charge is taken from it.

**Commercial status.** The selected example does not say whether it ran on a production line. Sale of this exact
formulation is **OPEN**, as is its annual output. The patent is listed as active [1]; freedom to operate was not
assessed.

## Regulatory status in the EU

| Substance | Status | Effect here |
| --- | --- | --- |
| HFCs with a warming potential of 150 or more | Banned in XPS placed on the market since 1 January 2020, unless national safety standards require them [8, Annex IV, item 17(a)] | Rules out HFC-134a, listed at 1,430 [8, Annex I] |
| Any fluorinated greenhouse gas in foam | Banned from 1 January 2033, unless safety requires it [8, Annex IV, item 17(c)] | Sets an end date for HFC-152a, listed at 124 [8, Annex I] |
| HCFC-142b, formerly used in XPS [7, p. 2] | Listed ozone-depleting substance [9, Annex I] | Not considered |
| CO₂ and isobutane | Neither is listed as a fluorinated gas [8, Annexes I–III] or an ozone-depleting substance [9, Annexes I–II] | These two foam restrictions do not apply to the selected gases |
| Hexabromocyclododecane (HBCD) | Listed persistent organic pollutant. The trace exemption ends at 75 mg/kg [10, Annex I] | The recipe would leave about 12,700 mg/kg in the board, so it **must be replaced** |

This screen does not cover other additives, flammable-gas safety or site permits. **Not assessed.**

## Formulation

All parts are per 100 parts of virgin polystyrene.

| Charge | Parts | Source | kg per t of board |
| --- | ---: | --- | ---: |
| Polystyrene, Mw 155,000 g/mol | 90 | [1, 8:54-57] | 882.35 |
| Polystyrene, Mw 195,000 g/mol | 10 | [1, 8:57-61] | 98.04 |
| Flame retardant (HBCD in the source) | 1.3 | [1, 8:66-67] | 12.75 |
| Talc | 0.3 | [1, 8:67] | 2.94 |
| Tetrasodium pyrophosphate | 0.1 | [1, 8:67 to 9:1] | 0.98 |
| Colorant | 0.3 | [1, 9:1-2] | 2.94 |
| **Fresh solids** | **102.0** | sum | **1,000.00** |
| CO₂ | 4.999 | 93% of 5.375 | 49.01 |
| Isobutane | 0.376 | 7% of 5.375 | 3.69 |
| **Blowing agent** | **5.375** | 4.3% of 125 [1, 9:2-8] | **52.70** |
| Regranulated trim (internal loop) | 25 | [1, 8:61-65] | 245.10 |

**Conversion.** Each part becomes 1000 / 102 = 9.804 kg/t. For example, 90 × 9.804 = 882.35 kg.

**ASSUMED** in the conversion:

- The 25 wt% of recycled foam means 25 parts on 100 parts of virgin polystyrene.
- That recycled foam is the line's own trim at steady state, so it adds no net feed.
- The blowing agent charge applies to all 125 parts of polymer, virgin and recycled. On 100 parts of virgin resin
  alone it would be 4.3 × 9.804 = 42.2 kg/t.
- The replacement flame retardant takes HBCD's place at the same mass. This only keeps the balance closed; it is
  not a dose recommendation.

**Conditions.** Melt blending at 185 °C [1, 8:53-54], gas injection at 193 bar [1, 9:2-4], heat exchanger at 113 °C
[1, 9:9-12], die at 113 °C with the melt at about 115 °C [1, 9:21-23].

## Mass balance

Reference case, with **all blowing agent ASSUMED emitted** to air before dispatch:

| Stream | In, kg/t | Out, kg/t |
| --- | ---: | ---: |
| Polystyrene and additives | 1,000.00 | – |
| CO₂ and isobutane | 52.70 | – |
| Board, gas-free | – | 1,000.00 |
| CO₂ to air | – | 49.01 |
| Isobutane to air | – | 3.69 |
| **Total** | **1,052.70** | **1,052.70** |

**Residual: 0.00 kg/t, by construction.** The outputs are set equal to the inputs, so this is not evidence that a
plant closes. Resin fines, waste board and air drawn into the cells are left out and **OPEN**.

### Emitted or retained

The split is **OPEN** for both gases. If a fraction r stays in the board, the plant emits 52.70 × (1 − r) kg/t and
the board carries 52.70 × r kg/t on top of its tonne.

A permit for another polystyrene foam board plant, blown with isobutane, gives factors [11, p. 5]: 7% of the
blowing agent escapes at the extruder and all the gas in reclaimed scrap is lost. Applied to isobutane here, as an
**ASSUMED illustration**:

| Step | Calculation | kg/t |
| --- | --- | ---: |
| Lost at the extruder | 0.07 × 3.69 | 0.26 |
| Lost in trim regranulation | (3.69 − 0.26) × 25 / 127 | 0.68 |
| Left in the board | 3.69 − 0.26 − 0.68 | 2.75 |

The three rows add to 3.69 kg/t. The real split may lie on either side. Do not apply
these factors to CO₂, which that permit does not cover.

### Independent checks

These use line data that did not enter the balance.

- **Gas charge.** 4.3 g holds 4.00 / 44.01 + 0.30 / 58.12 = 0.096 mol, against the stated 0.10 mol per 100 g of
  polymer [1, 9:7-8].
- **Throughput.** About 8 mm of skin is removed from each side [1, 9:45-47]. If the listed 75 mm is the thickness
  after that, the foam was 91 mm thick. At a puller speed of 4.6 m/min [1, 9:42-43], 0.687 × 0.091 × 4.6 × 60 × 49 =
  845 kg/h. The stated rate is 855 kg/h including gas, or 820 kg/h of solids, so the two differ by 3%.
  Uniform density across the skin is **ASSUMED**.
- **Trim loop.** Skins are 16 / 91 = 17.6% of the foam. The recipe returns 25 / 127 = 19.7% of the solids. That
  leaves about 2% for edge trim.
- **Limit of the recipe.** Cutting the 687 mm foam to an **ASSUMED** 600 mm width would raise trim to
  1 − (75 / 91) × (600 / 687) = 28%. The recipe's 25 parts would then not absorb it all.

**Net output.** 855 × 102 / (127 + 5.375) = 659 kg/h of board.

## Energy

**Electricity per tonne: OPEN.** The patent reports none. Two anonymous US audits of polystyrene foam plants that
make insulation board give annual totals:

| Audit | Electricity | Reported output | Calculated |
| --- | ---: | --- | ---: |
| Illinois, 2011 [12, IC0187] | 12,203,939 kWh | 215,000,000 "pieces" | 24 kWh/m³ |
| Ohio, 2010 [12, UM0379] | 16,985,048 kWh | 170,000,000 "thousand feet" | 42 kWh/m³ |

The printed units look wrong for plants of this size. Both outputs are **ASSUMED** to be board feet
(1 ft × 1 ft × 1 in, or 0.00236 m³). The audits name neither the foaming route nor the density. They are a check on
scale, not a design value, and are not converted to kWh/t.

**External heat per tonne: OPEN.** Barrel heating, melt cooling, regranulation and gas compression need metering
against saleable output.

## Before building the process

1. Choose a flame retardant that is allowed today, with a sourced dose.
2. Find a measured gas content at dispatch, for CO₂ and isobutane separately.
3. Find line electricity with output in kilograms and a known density.
4. Confirm that `polystyrene-1` can stand for both resin grades.
5. Confirm the trim rate at a sold board width.

## Source register

Only facts and calculated values are used. No text, table or figure is copied.

1. [US 9,228,070 B2](https://patents.google.com/patent/US9228070B2/en), *High strength extruded thermoplastic
   polymer foam*, Example 1. Read from the USPTO page scan. US patent text is generally free of copyright.
2. [DIBt, ETA-17/0912](https://www.dibt.de/pdf_storage/2019/ETA-17%210912%288.12.01-34%2119%29e.pdf#page=5),
   26 November 2019. No open licence stated. Grade comparison only.
3. [US 6,572,800 B1](https://patents.google.com/patent/US6572800B1/en), *Process and apparatus for producing foam*,
   Experiments 1 and 2. Status as source 1.
4. [EP 0 909 782 A2](https://patentimages.storage.googleapis.com/00/ee/4e/3c90dcd43f2838/EP0909782A2.pdf), BASF,
   21 April 1999, in German, Example 2. No open licence stated. Route comparison only.
5. [US 7,008,578 B2](https://patents.google.com/patent/US7008578B2/en), *Method for production of extruded,
   polystyrene-based resin foam plate*, column 13. Status as source 1.
6. [Emirates Extruded Polystyrene, environmental product declaration](https://huellaambiental.org/declarations/EEP_260401EPD.pdf),
   7 April 2026. No open licence stated. Annual output only; no impact results used, since they rest on a licensed
   database.
7. [UNDP, annual project report, XPS demonstration at Feininger](https://info.undp.org/docs/pdc/Documents/CHN/2012%20Annual%20Project%20Report-XPS%20Demo.pdf),
   dated 16 January 2013, read from a web.archive.org copy. No open licence stated. Project status only.
8. [Regulation (EU) 2024/573](https://eur-lex.europa.eu/eli/reg/2024/573/oj) on fluorinated greenhouse gases, as
   published. Reuse allowed with acknowledgement under Decision 2011/833/EU.
9. [Regulation (EU) 2024/590](https://eur-lex.europa.eu/eli/reg/2024/590/oj) on ozone-depleting substances, as
   published. Reuse as source 8.
10. [Regulation (EU) 2019/1021](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02019R1021-20261216) on
    persistent organic pollutants, consolidated to 16 December 2026. Reuse as source 8.
11. [Connecticut DEEP, permit 013-0007, Gilman Brothers](https://portal.ct.gov/-/media/deep/air/permits/titlev/gilman_brothers/p0130007pdf.pdf).
    State document, no open licence stated. Two emission factors only.
12. Industrial assessment database, funded by the US Department of Energy:
    [IC0187](https://itac.university/assessment/IC0187) and [UM0379](https://itac.university/assessment/UM0379). No
    licence stated. Screening only.
