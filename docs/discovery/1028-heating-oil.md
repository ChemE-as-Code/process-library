---
stage: design-brief/v1
issue: 1028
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
    document: 1028-heating-oil.md
    issue: 1028
    author: claude
  sha256: a3fa2d056e05f4d69b1b73899c2785a4b3725e1bd2a217e03030a8ef7acff2a1
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Boundary and functional unit sets 1 t of dyed and marked low-sulfur heating oil loaded
          at the refinery gate. No plant capacity is given and blend rate is open.
      feeds:
        state: present
        evidence: Components and Blend balance give 782.9 kg of hydrotreated straight-run gas oil and
          217.0 kg of hydrotreated light cycle oil per tonne, with measured properties, plus dye, marker
          and flow improver doses.
      product_grade_state:
        state: present
        evidence: 'Grade and limits fixes the German extra-light low-sulfur grade: at most 50 mg/kg sulfur,
          815-860 kg/m³, at least 45.4 MJ/kg and flash point above 55 °C. Standard limits are second-hand.'
      route:
        state: present
        evidence: Route comparison selects blending of the two hydrotreated stocks, in-line into a product
          tank. The 80/20 volume recipe is assumed, not a plant record.
      boundary:
        state: present
        evidence: Boundary starts at finished components in rundown tanks and ends at tanker loading.
          Hydrotreating, cracking, retail depots and combustion are outside.
      assumptions:
        state: present
        evidence: 'Labelled: recipe, in-line blending, separately treated stocks, dyeing at the refinery,
          150 mg/kg flow improver, and pump head and efficiency.'
      comparison:
        state: present
        evidence: Checks against the limits tests the blend against named limits (8.9 against 50 mg/kg
          sulfur, 847 against 860 kg/m³). Sensitivity repeats this for nine recipes.
      target:
        state: absent
        evidence: Checked the whole brief. Missing data ranks gaps in two tiers and no section names a
          next output such as a BFD, stream table or measured blend record.
    consistency:
      confirmed: true
      evidence: Recomputed blend density, component masses, sulfur, heating value by both formulas, viscosity
        index, LCO recipe cases, the 34.4 and 17.8 vol% density limits, pumping energy and vapour loss.
        All agree. The 21.8 wt% LCO share follows from fcc-1 (2.0 Mt/a feed at 20.6%) and hydrotreating-1
        (1.5 Mt/a). The brief openly says cold properties, flash point and lubricity are not shown to
        meet the grade.
    sources:
      confirmed: false
      evidence: 'Confirmed: [A], [B] and [C] legal limits, dye, marker and the 20 % tolerance; [D] 2024
        limits and grades; [E] remaining limits, heating value formula, viscosity pairs, flow improver
        practice; [F] US grade; [G] production and deliveries for 2023 and 2024; [H] every component value
        used in the recipe; [K] and [M] equations and constants; [L] kerosene data; [P] hazard classes
        and UN number. Not read: [I] (excluded by robots.txt); [J] (host not reachable); [N], only the
        landing page, without the two factors; [O] and [Q], where metadata and no legal text came back.
        Paid standards and the Ullmann chapter are declared unread.'
    open:
    - 'Unread sources: [J] (host not reachable) carries the viscosity and flash point blending indices;
      [I] (excluded by robots.txt) carries the flow improver dose and the cold-filter response used as
      an analogue; [N] (landing page only) carries the two emission factors; [O] and [Q] (no legal text
      returned) carry the carcinogenicity class and the 2,500 and 25,000 t thresholds. Needed: a person
      reads the cited locators.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Flash point, cloud point, CFPP response and lubricity of a measured blend are needed before the
      product can be called saleable.
    - The current DIN 51603-1 limits need checking by someone with access before design use.
    - LCO hydrotreating with hydrogen use and yield is an upstream gap for the linked inventory.
---
# Heating oil: low-sulfur extra-light grade by refinery blending

[Issue #1028](https://github.com/ChemE-as-Code/process-library/issues/1028) ·
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Maturity is not assessed and no process ID is reserved.
The reference product is German low-sulfur extra-light heating oil (*Heizöl EL schwefelarm*), dyed and marked,
blended in a refinery from hydrotreated straight-run gas oil and hydrotreated light cycle oil (LCO).

Letters in brackets refer to the source register at the end. OPEN means no usable source was found.

**Not covered:** residual fuel oil, which is a different product with heated storage, and marine fuels
([#1078](https://github.com/ChemE-as-Code/process-library/issues/1078)). Road diesel belongs to
[#1397](https://github.com/ChemE-as-Code/process-library/issues/1397).

## Grade and limits

Only some limits are law. The others are requirements of DIN 51603-1, a paid standard that was **not consulted**.
They are known here second-hand from two trade publications: [D] for the 2024 edition, [E] for the state of March 2017.
Check them against the current standard before design use.

| Property | Limit | Source |
| --- | --- | --- |
| Sulfur, to be called low-sulfur | at most 50 mg/kg | Law: [A], § 13(4) no. 1 |
| Sulfur, any light heating oil | at most 1.0 g/kg | Law: [A], § 10(1) |
| Nitrogen, only to be called low-nitrogen as well | at most 140 mg/kg | Law: [A], § 13(4) no. 2 |
| Distilled at 350 °C | at least 85 vol% (or at least 95 vol% at 360 °C) | Law: [A], § 1(9) |
| Distilled at 250 °C | at most 65 vol%, for the tax class | [E], p. 16 |
| Red dye | 4.1, 5.3 or 6.1 g per 1,000 L, depending on the dye, or an equivalent mixture | Law: [B], § 2(1) |
| Marker (Accutrace Plus) | 12.5 g per 1,000 L | Law: [B], § 2(1) |
| Density at 15 °C | 815 to 860 kg/m³ | [D], Table 1, p. 8 |
| Gross heating value | at least 45.4 MJ/kg, referred to 860 kg/m³ | [D], Table 1, p. 8 |
| Flash point | above 55 °C | [E], pp. 11 and 13 |
| Viscosity at 20 °C | at most 6.00 mm²/s | [E], pp. 11 and 14 |
| Cloud point | at most 3 °C | [E], pp. 11 and 17 |
| Cold filter plugging point (CFPP) | at most −12, −11 or −10 °C for a cloud point of 3, 2 or at most 1 °C | [E], pp. 11 and 17 |
| Water | at most 200 mg/kg | [D], Table 1, p. 8 |
| Lubricity, wear scar | at most 460 µm, a recommendation | [D], Table 1, p. 8 |
| Fatty acid methyl ester (FAME) | not to be added, up to 0.5 vol% tolerated from logistics | [D], Table 1, p. 8 |

Dye and marker may exceed the stated dose by at most 20 % ([B], § 7(1)). They make the oil eligible for the lower
heating tax rate, which also depends on the 50 mg/kg sulfur step ([C], § 2(3) no. 1).

**US variant.** The fungible 15 ppm heating oil of the US Northeast reserve has at most 11 ppm sulfur at receipt, at least
30 °API, a flash point of at least 130 °F and a cetane number or index of at least 40 ([F], Exhibit B). It is close to
road diesel. The German grade is the reference because its density limit makes it a product of its own.

## Scale evidence

- **Germany, 2024.** Gross refinery production of light heating oil was 9,426,863 t ([G], p. 7) and domestic deliveries were
  10,665,936 t ([G], p. 14). In 2023 they were 9,190,855 t and 11,481,501 t (same pages).
- **All of it is low-sulfur, by one trade source.** German refineries produce only the low-sulfur grade ([E], p. 19, June 2018).
  An industry sheet of January 2026 calls that grade almost the only one on the market ([D], p. 4).
  The official statistics do not split light heating oil by sulfur content in the tables read.
- **Route.** Heating oils are mixed from several components, analysed in the laboratory and then released ([E], p. 9).
  The production figure therefore demonstrates blending at multi-million-tonne scale.
- **Recipe, blend rate and batch size of a named refinery: OPEN.** The split between straight-run, cracked and
  hydrocracked stocks in German heating oil is also OPEN.

## Route comparison

| Route | Evidence | Assessment |
| --- | --- | --- |
| Hydrotreated straight-run gas oil only | Meets sulfur and density alone (calculated below). Scale of the pure recipe OPEN | Simplest variant, but the same oil can be sold as road diesel |
| Hydrotreated straight-run gas oil with hydrotreated LCO | Component data from refinery feeds ([H]). Share in practice OPEN | **Selected.** The 860 kg/m³ limit takes more aromatic stock than diesel's 845 kg/m³ ([H], Table 4, p. 91) |
| Untreated gas oil or LCO as a component | Sulfur of both measured in [H], Table 1, p. 90 | Only as traces, see the sulfur check |
| Coker gas oils | 1.30 wt% sulfur in `delayed-coking-1`, calculated. No blend evidence found | Need hydrotreating first. Properties after treatment OPEN |
| Hydrotreated or synthetic paraffinic oils | Allowed under DIN 51603-1 as grade EL A "X", density down to 765 kg/m³ ([D], pp. 5 and 8). Volume OPEN | Variant with its own grade name |
| FAME | Separate standard, DIN 51603-6, 3 to 20.9 vol%, grade EL B "X" ([D], pp. 5 and 8). Volume OPEN | Excluded, a different product |

## Boundary and functional unit

- **Functional unit:** 1 t of dyed and marked low-sulfur heating oil, loaded at the refinery gate.
- **Start:** finished components in their rundown tanks, purchased or transferred.
- **Inside:** component pumps, metering and header, additive, dye and marker dosing, product tank and its mixing, settling,
  laboratory release, and loading of road or rail tankers.
- **Outside, upstream:** crude distillation, catalytic cracking, coking, hydrotreating and its hydrogen.
- **Outside, downstream:** transport, retail depots, premium additives dosed at the delivery truck ([E], p. 20), and
  **combustion in the boiler** with its CO₂, SO₂, NOₓ and ash. A user of the fuel has to add the combustion.
- **Mode:** in-line blending into a product tank, **ASSUMED** as in [brief 858](858-motor-gasoline-blending.md).
- **Where the dye goes in:** a licensed marking plant, before first delivery ([B], § 2(1)). That this plant is at the
  refinery is **ASSUMED**. It can also be a terminal.
- **Off-spec batches:** hold, correct with straight-run component if density fails or with flow improver if the
  CFPP fails, retest (**ASSUMED**). Frequency is OPEN.

## Components

Measured by [H], Tables 1 and 4, pp. 90–91. Both feeds came from one Czech refinery. They were hydrotreated **separately in a
laboratory reactor**, and compounds boiling below 150 °C were distilled off. Refineries usually treat LCO together with
the other middle distillates ([H], p. 89), so two separate treated tanks are a simplification (**ASSUMED**).

| Property | Straight-run gas oil, raw / treated | LCO, raw / treated |
| --- | ---: | ---: |
| Density at 15 °C, kg/m³ | 832 / 829 | 956 / 919 |
| Sulfur, mg/kg | 1,300 / 5 | 4,700 / 23 |
| Nitrogen, mg/kg | 102 / 16 | 290 / 25 |
| Viscosity at 40 °C, mm²/s | 2.53 / 3.16 | 2.37 / 2.55 |
| CFPP, °C | −7 / −5 | −24 / −25 |
| Water, mg/kg | 117 / 19 | 234 / 22 |
| Distilled at 250 °C, vol% | 20 / 20 | 13 / 25 |
| Distilled at 350 °C, vol% | 94 / 93 | above 98 / 98 |

Flash point, cloud point and lubricity are not reported for any of the four oils and are OPEN. The viscosity of the straight-run
oil rises by a quarter on treatment although its distillation hardly changes. [H] does not explain this, so the
viscosity check below is weak.

### Additives

One tonne of the reference blend is 1,180.6 L.

| Additive | Dose | g per t of product, calculated |
| --- | --- | ---: |
| Red dye | 5.3 g per 1,000 L, the middle of the three legal options (choice ASSUMED) | 6.3 (4.8 to 7.2 over the options) |
| Marker | 12.5 g per 1,000 L ([B], § 2(1)) | 14.8, at most 17.7 with the 20 % tolerance |
| Flow improver | 150 mg/kg (**ASSUMED**). [I] gives about 50 to 500 ppm as usual, col. 1, l. 50–53 | 150 |
| Lubricity improver | Added when needed ([E], p. 19) | OPEN |
| Stabiliser, metal deactivator, odour mask | Usual in low-sulfur and premium oil ([E], pp. 19–21) | OPEN |

Additives that form ash are not allowed ([D], Table 1, p. 8). Solvents in the dye and flow improver packages are not counted.

## Blend balance per tonne

**Recipe: 80 vol% treated straight-run gas oil and 20 vol% treated LCO, ASSUMED.** The LCO share is 21.7 wt%. For comparison, the library's
`fcc-1` makes 412 kt/a of LCO and `hydrotreating-1` 1,478 kt/a of diesel, so LCO would be 21.8 wt% of the two together
(calculated before any LCO treating loss). The recipe is a plausible refinery proportion and **not a plant record**.

Blend density, linear by volume: 0.8 × 829 + 0.2 × 919 = 847.0 kg/m³.

| Stream | vol% | kg per t product | Sulfur, g per t product |
| --- | ---: | ---: | ---: |
| In: treated straight-run gas oil | 80.0 | 782.869 | 3.914 |
| In: treated LCO | 20.0 | 216.965 | 4.990 |
| In: flow improver | – | 0.150 | 0, ASSUMED |
| In: dye and marker | – | 0.021 | 0, ASSUMED |
| **Total in** | | **1,000.006** | **8.904** |
| Out: heating oil | | 1,000.000 | 8.904 |
| Out: vapour to air, calculated below | | 0.006 | 0, ASSUMED |
| **Total out** | | **1,000.006** | **8.904** |

Entries are rounded one by one, so the last digit of a sum can differ by one. The mass residual is **0.000 kg by construction**, because the oil total is set from the outputs. The product sulfur is
likewise obtained from the inputs. Neither is evidence of plant performance. Line fill, tank water, samples, filter waste and
interface losses are OPEN.

### Checks against the limits

| Property | Rule | Blend | Limit | Outcome |
| --- | --- | ---: | ---: | --- |
| Sulfur, mg/kg | linear by mass | 8.9 | 50 | passes |
| Density, kg/m³ | linear by volume, no volume change (ASSUMED) | 847.0 | 815–860 | passes |
| Gross heating value, MJ/kg | density formula of [E], p. 13 | 45.63 | 45.4 | passes |
| Nitrogen, mg/kg | linear by mass | 18 | 140 | passes, optional |
| Distilled at 250 °C, vol% | linear by volume, ASSUMED | 21 | at most 65 | passes |
| Distilled at 350 °C, vol% | linear by volume, ASSUMED | 94 | at least 85 | passes |
| Viscosity at 20 °C, mm²/s | index of [J], then a temperature estimate | about 4.7 to 5.0 | 6.00 | passes, weak basis |
| Water, mg/kg | linear by mass, before tank storage | 20 | 200 | passes at the header only |
| CFPP, °C | no rule used, see below | −5 (ASSUMED) without additive | −10 to −12 | **fails without flow improver** |
| Cloud point, °C | – | OPEN | 3 | **OPEN** |
| Flash point, °C | index of [J], below | OPEN | above 55 | **OPEN** |
| Lubricity, µm | – | OPEN | 460 | **OPEN** |
| Red dye, g per 1,000 L | set by the dose | 5.3 | 5.3 for the dye assumed | met by dosing |
| Marker, g per 1,000 L | set by the dose | 12.5 | 12.5 | met by dosing |
| FAME, vol% | none added | 0 at the header | 0.5 | passes at the header, pick-up in logistics OPEN |

**The recipe is therefore not shown to be saleable heating oil.** Sulfur, density and heating value pass. The cold
properties and the flash point still need measurements.

**Heating value.** H = 59 − 15.78 × 0.8470 − 0.337 × 0.00089 = 45.63 MJ/kg, with density in t/m³ and sulfur in wt% ([E], p. 13).
The older equation of the US National Bureau of Standards, 12,400 − 2,100 d² cal/g ([K], Table 20, p. 47), gives
45.58 MJ/kg at 4.184 J/cal (sulfur ignored), within its stated 1 %. At 860 kg/m³ and 0.10 wt% sulfur the first formula gives the limit itself, 45.40.
"Referred to 860 kg/m³" is read here as naming the density at which the limit was set, not as a correction of the result.
The 45.4 MJ/kg is therefore applied unchanged to every blend (our reading, to be checked in the standard).

**Viscosity.** Each component gets the index I = log ν / (log ν + 3), averaged by volume ([J], p. 55; log to base 10):
0.8 × 0.1428 + 0.2 × 0.1193 = 0.1381, so ν = 3.02 mm²/s at 40 °C. The limit applies at 20 °C. [E], p. 14, gives two typical
pairs for heating oil: 6.0 at 20 °C with 3.0 at 50 °C, and 4.0 with 2.1. The Walther equation, log log(ν + 0.7) linear in log T
with T in K, puts an oil at the limit at 3.68 mm²/s at 40 °C. With the slopes of the two pairs, the blend is at 4.7 or 5.0 mm²/s at 20 °C.

**CFPP.** No open blending rule for the CFPP was found. The blend is given the −5 °C of its worse component (ASSUMED). It
then misses the limit by 5 to 7 °C, depending on the cloud point. That is normal: flow improver is usually added at the refinery ([E], p. 22),
and it lowers the CFPP but not the cloud point ([E], p. 17). As an analogue, a German diesel with the same −5 °C and a cloud point of −3.3 °C
reached −16 to −21 °C with 150 ppm of various polymers ([I], Table 8, col. 15). A Belgian sample labelled LHO, read here as light heating oil,
started from −1 °C and was dosed with 350 ppm ([I], Example e, col. 15). The response of this blend is OPEN.

**Flash point.** The rule is F = exp(−0.03 × flash point in °C), averaged by volume ([J], p. 55). The blend lies between its
components, so it passes if both exceed 55 °C. The laboratory cut at 150 °C is not a refinery stripper, so no value is inferred.

### Sensitivity

Every case is a full balance per tonne with the same doses. Total in and out agree within 0.001 kg in each. All limits that depend
on the recipe are checked, with the rules of the table above. OPEN means that a component value is missing, so the case is
**neither passed nor failed** on that property.

| Case, vol% | Straight-run / other components, kg per t | Result |
| --- | --- | --- |
| 100 % straight-run, no LCO | 999.8 / 0 | no failure except CFPP before additive |
| 10 % treated LCO | 890.2 / 109.6 | as above |
| **20 % treated LCO (reference)** | **782.9 / 217.0** | **as above** |
| 30 % treated LCO | 677.8 / 322.0 | as above, 4 kg/m³ of density margin |
| 34.4 % treated LCO | 631.8 / 368.0 | as above, at the density limit |
| 40 % treated LCO | 574.9 / 424.9 | **fails density and heating value**, and CFPP before additive |
| 20 % **raw** LCO | 776.1 / 223.7 | **fails sulfur**, even the 1,000 mg/kg of any light heating oil, and CFPP before additive |
| 20 % treated LCO, 2 % raw gas oil | 763.2 / 217.0 treated LCO and 19.6 raw | no failure except CFPP before additive |
| 20 % treated LCO, 10 % hydrotreated kerosene | 686.3 / 217.4 treated LCO and 96.2 kerosene | no failure in the calculated properties. CFPP is OPEN even before additive, as are more properties |

No case is shown to be saleable, because cloud point, flash point and lubricity are OPEN in all of them.

Properties with a calculated value (failures in bold):

| Case | Density, kg/m³ | Sulfur, mg/kg | Heating value, MJ/kg | Nitrogen, mg/kg (optional) | Water at the header, mg/kg | Distilled at 250 / 350 °C, vol% | Viscosity at 20 °C, mm²/s (weak basis) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Limit** | 815–860 | 50 | at least 45.4 | 140 | 200 | at most 65 / at least 85 | 6.00 |
| No LCO | 829.0 | 5.0 | 45.92 | 16 | 19 | 20 / 93 | 5.0 to 5.2 |
| 10 % LCO | 838.0 | 7.0 | 45.78 | 17 | 19 | 21 / 94 | 4.9 to 5.1 |
| 20 % LCO (reference) | 847.0 | 8.9 | 45.63 | 18 | 20 | 21 / 94 | 4.7 to 5.0 |
| 30 % LCO | 856.0 | 10.8 | 45.49 | 19 | 20 | 22 / 95 | 4.6 to 4.8 |
| 34.4 % LCO | 860.0 | 11.6 | 45.43 | 19 | 20 | 22 / 95 | 4.6 to 4.8 |
| 40 % LCO | **865.0** | 12.6 | **45.35** | 20 | 20 | 22 / 95 | 4.5 to 4.7 |
| 20 % raw LCO | 854.4 | **1,055** | 45.48 | 77 | 67 | 19 / at least 94 | 4.7 to 4.9 |
| 2 % raw gas oil | 847.1 | 34 | 45.63 | 20 | 22 | 21 / 94 | 4.7 to 4.9 |
| 10 % kerosene | 845.4 | at most 9.4 | 45.66 | OPEN | OPEN | at most 29 / at least 94 | OPEN |

Properties that no case resolves:

| Property | Limit | Outcome in the nine cases |
| --- | --- | --- |
| CFPP without flow improver, °C | −10 to −12 | Eight cases without kerosene: **fails**, −5 as the worst component (ASSUMED), since each contains treated straight-run oil. Kerosene case: **OPEN**, no CFPP of the kerosene found |
| CFPP with flow improver, °C | −10 to −12 | OPEN, response not measured |
| Cloud point, °C | 3 | OPEN, no component data |
| Flash point, °C | above 55 | OPEN, no component data. Raw oils keep the light ends below 150 °C and kerosene adds more, so those three cases need the check most |
| Lubricity, µm | 460 | OPEN, no component data |

Dye, marker and FAME do not depend on the recipe: dye and marker are dosed alike, and no case adds FAME.

- **Heating value at 40 % LCO:** 59 − 15.78 × 0.8650 − 0.337 × 0.00126 = 45.35 MJ/kg, 0.05 below the limit. By this formula the blend
  reaches 45.4 MJ/kg at 861.8 kg/m³ or 36.5 vol% LCO, just after the density limit at 34.4 vol%. Density thus binds first, and every
  recipe above 36.5 vol% fails both. The shortfall is smaller than the 1 % accuracy stated for the older equation of [K], so a
  measured value could differ. The density failure does not depend on it.
- **Density, not sulfur, limits the LCO.** The greatest share is (860 − 829) / (919 − 829) = 34.4 vol%. Against diesel's 845 kg/m³ it
  would be 17.8 vol%. The reference blend is 2 kg/m³ too dense for diesel, which is the reason to sell it as heating oil.
- **Raw gas oil:** the 50 mg/kg limit is reached with 3.2 vol% of the 1,300 mg/kg oil, in place of treated oil. With the 0.49 wt% sulfur of
  `refinery-distillation-1` it is 0.85 vol% (at an ASSUMED 832 kg/m³). A leak of raw feed into the treated tank therefore matters.
- **Library diesel instead of the treated oil of [H]:** with the 9.9 mg/kg of `hydrotreating-1` and an ASSUMED 829 kg/m³, the blend has 12.7 mg/kg.
  That entry predicts neither density nor cold flow, so every other property of this variant is OPEN.
- **Kerosene:** 813.1 kg/m³ and below 10 mg/kg, the hydrotreated kerosene of sample set 2 in [L], pp. 70–71, also listed in
  [brief 956](956-aviation-turbine-fuel-blending.md). Set 2 is used because the study measured distillation curves for that set only.
    - **Distilled at 350 °C:** the two gas oils contribute only 0.7 × 93 + 0.2 × 98 = 84.7 vol%, just below the 85 vol% minimum, so
      **the result depends on the kerosene**. This sample boils from 176 to 287 °C (p. 71) and meets a minimum of 95 vol% at 340 °C
      (Table 2, p. 72). It therefore adds at least 9.5 vol%, which gives at least 94 vol%. Any kerosene with at least 3 vol% distilled
      at 350 °C would be enough, but the figure holds for this sample only.
    - **Distilled at 250 °C:** the kerosene is counted as fully distilled, the worst case.
    - **CFPP: OPEN.** The study gives a freezing point of −38.3 °C (p. 70) and no CFPP. The freezing point does not establish the CFPP,
      so neither the kerosene nor this blend is compared with the limit. Kerosene is a means to improve the cold properties
      of diesel ([L], p. 68), but the effect here has to be measured.
    - **Flash point, nitrogen, water and viscosity:** not found, OPEN. A lower flash point is the first thing to check.

## Energy and vapour loss

**Electricity: 0.76 kWh/t, a screening value.** Energy per movement is V × Δp / η, with V = 1.1806 m³/t, Δp = 5 bar and an
overall efficiency of 0.65 (both ASSUMED): 1.1806 × 5×10⁵ / 0.65 / 3.6×10⁶ = 0.252 kWh/t. Three movements are counted
(ASSUMED): components to the header, one tank volume of recirculation, and loading. With 3 or 8 bar the total is 0.45 or
1.21 kWh/t. Dosing pumps, analysers, lighting and vapour treatment are OPEN.

**Heating: zero, ASSUMED.** Flow improver allows storage below the cloud point. Trace heating of additive tanks is OPEN. This would not hold for
residual fuel oil.

**Vapour: 0.006 kg/t.** Two fillings are counted, the fixed-roof product tank and the road or rail tanker (ASSUMED). Each is
calculated with EPA's working loss method ([M], Equations 1-24 and 1-37) with all factors set to 1 (ASSUMED; for the tanker this
applies the tank method to a vessel it was not written for). For No. 2 fuel oil, Table 7.1-2 gives a vapour molar mass of 130 and ln P(psia) = 12.101 − 8907 / T(°R).

- At 60 °F (15.6 °C): P = 0.0065 psia, vapour density 0.0024 kg/m³, times 1.1806 m³/t = 0.0029 kg/t per filling.
- At 86 °F (30 °C): 0.0062 kg/t per filling, or 0.012 kg/t.

Standing losses need the tank size, climate and turnover and are OPEN, as are the vapour composition and any vapour recovery.
The filling of the component tanks belongs to their producers.

## Links to the library

[coverage.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no heating oil entry, and the chemical registry
has no slug for light heating oil.

| Entry | Interface |
| --- | --- |
| [refinery-distillation-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/refinery-distillation-1) | 227 kg of gas oil per t of crude at 0.49 wt% sulfur. Raw, so it needs the next entry |
| [hydrotreating-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrotreating-1) | 985 kg of product per t of gas oil, 9.9 mg/kg sulfur. **The straight-run component.** Slug `diesel`; density and cold flow are not predicted |
| [fcc-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/fcc-1) | 206 kg of raw LCO per t of feed, slug `light-cycle-oil`, 1.18 wt% sulfur (calculated from its design file) |
| LCO hydrotreating, alone or mixed with gas oil | **Missing.** `hydrotreating-1` treats straight-run oil only. Hydrogen use and yield are the main upstream gap |
| [delayed-coking-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/delayed-coking-1) | 187 kg of light and 308 kg of heavy coker gas oil per t of residue. Raw, not used here |
| [hydrocracking-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrocracking-1), [biodiesel-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/biodiesel-1) | Possible component, and the FAME of grade EL B. Neither is used here |
| [Brief 858](858-motor-gasoline-blending.md), [brief 859](859-aviation-fuels.md), [brief 956](956-aviation-turbine-fuel-blending.md) | Petrol and jet fuel. Same boundary logic for blending; a kerosene hydrotreater exists only as brief 859 |

**The open activity `fuel-oil-supply` does not represent this product.** It carries the UK government's 2026 well-to-tank factor for
"Fuel oil", 714.87 kg CO₂e/t, and the mapping that uses it is named heavy fuel oil. The same table has a separate "Gas oil" row at
743.84 kg CO₂e/t, 4 % higher ([N]), which is the closer proxy for a middle distillate. Neither row describes a German low-sulfur blend, and both are
whole supply chains that must not be added to the library's own upstream entries. `lci/open/coverage/candidates.yaml` lists light heating oil
(`fuel-oil-light`) as covered by `fuel-oil-supply`. That deserves a separate review and is not changed here.

## Hazards

**Not assessed** for a design. What the sources show:

- The EU list classifies fuel oil no. 2 (CAS 68476-30-2) and diesel fuels (CAS 68334-30-5) as Carcinogenicity 2, H351 ([O], Annex VI).
  Classification of a blend that contains LCO is OPEN.
- A supplier's safety data sheet for this grade adds flammable liquid 3, aspiration hazard 1, skin irritation 2, harmful if inhaled, organ
  damage on repeated exposure, reproductive toxicity 1B and chronic aquatic toxicity 2. It gives the transport number UN 1202 ([P]).
- Home heating oils count as petroleum products under the EU major-accident directive, with thresholds of 2,500 t (lower tier) and
  25,000 t (upper tier) ([Q], Annex I, part 2, entry 34). At 847 kg/m³ the upper value is 29,500 m³, so a refinery tank farm can exceed it.
- **OPEN:** ignition control and static charge in fast loading of deeply desulfurised oil, switch loading after petrol, tank overfill
  protection, bunds and groundwater protection, exposure to dye and additive concentrates, and treatment of tank water.

## Missing data

**Tier 1**

1. A component split of light heating oil from one refinery, or a published national average.
2. Flash point, cloud point and CFPP of treated components and of a measured blend, with and without flow improver.
3. A hydrotreating case with LCO in the feed, with its hydrogen use and yield.
4. The current DIN 51603-1 limits, checked by someone with access to the standard.
5. Metered electricity and tank losses of a blending and loading site.

**Tier 2**

1. Additive packages, with solvents, doses and their own production.
2. Lubricity and storage stability of the blend. LCO share may be limited by stability before density.
3. Batch size, blend rate, tank turnover, mixing and settling time.
4. Rework frequency, and the split between refinery and terminal dyeing.

## Source register

All sources were opened on 2026-12-29. Facts are cited, calculations are our own, and no text, table or figure is
reproduced.

| Source | Locator used | Reuse position |
| --- | --- | --- |
| **A** Germany, [10. BImSchV](https://www.gesetze-im-internet.de/bimschv_10_2010/BJNR184900010.html), regulation on the quality of fuels | § 1(9), § 10(1), § 13(4) | German legal text, official work without copyright (§ 5 UrhG) |
| **B** Germany, [EnergieStV](https://www.gesetze-im-internet.de/energiestv/__2.html), energy tax regulation | § 2(1), [§ 7(1)](https://www.gesetze-im-internet.de/energiestv/__7.html) | As A |
| **C** Germany, [EnergieStG](https://www.gesetze-im-internet.de/energiestg/__2.html), energy tax act | § 2(3) no. 1 | As A |
| **D** BDH, [Informationsblatt 50, Flüssige Brennstoffe (Heizöle)](https://www.bdh-industrie.de/fileadmin/user_upload/Downloads/Infoblaetter/Infoblatt_Nr_50_Januar_2026_Fluessige_Brennstoffe_Heizoele.pdf), January 2026 | pp. 4–5; Table 1, p. 8 | No open licence found. Single limits as facts |
| **E** Institut für Wärme und Oeltechnik, [brochure on Heizöl EL](https://www.bbs-gt.de/fileadmin/user_upload/IWO_Broschuere_Heizoel_EL.pdf), June 2018, copy hosted by a school | pp. 9, 11, 13–14, 16–17, 19–22 | No open licence found. Single facts, heating value formula restated |
| **F** US Department of Energy, [Northeast Home Heating Oil Reserve, Petroleum Distillate Sales Provisions](https://www.energy.gov/sites/default/files/2025-11/NEHHOR%20Petroleum%20Distillate%20Sales%20Provisions.pdf), 2025 | Provision B.14; Exhibit B, specification for grade 164 (page numbered 26) | US government publication; the exhibit is a pipeline operator's specification. Single limits as facts |
| **G** BAFA, [Amtliche Mineralöldaten, December 2024](https://www.bafa.de/SharedDocs/Downloads/DE/Energie/Mineraloel/moel_amtliche_daten_2024_12.pdf?__blob=publicationFile&v=3), report of 16 July 2025 | Section 4.1, p. 7; section 5.3, p. 14; row "Heizöl, leicht", cumulated January to December | German federal statistics. Licence not stated in the file, single figures as facts |
| **H** Blažek and Maxa, [Comparison of raw materials and products from hydrotreating of straight run gas oil and light cycle oil](https://doi.org/10.35933/paliva.2012.03.05), Paliva 4 (2012) 3, 88–93 (in Czech) | p. 89; Table 1, p. 90; Table 4, p. 91 | The journal site states CC BY 4.0 for its articles; this 2012 file carries no notice. Values restated |
| **I** Ahlers and others, BASF, [US 8,642,521 B2](https://patentimages.storage.googleapis.com/b7/3e/07/b820fc30f37eb3/US8642521.pdf), 4 February 2014 | Col. 1, l. 50–53; col. 15, Examples d and e, Table 8 | US patent text, typically free of copyright under the USPTO terms. Facts only |
| **J** Bowden and Erwin, Southwest Research Institute, [Investigation of sources, properties, and preparation of distillate test fuels](https://ntrs.nasa.gov/citations/19840005264), NASA CR-168227, 1983 | Appendix A, p. 55, viscosity and flash point indices | NASA record: public use permitted. Equations restated. Written for jet fuel, used here for gas oil |
| **K** Cragoe, [Thermal properties of petroleum products](https://nvlpubs.nist.gov/nistpubs/Legacy/MP/nbsmiscellaneouspub97.pdf), NBS Miscellaneous Publication 97, 1929 | Table 20, p. 47 | US government publication |
| **L** Kittel and Kadleček, [Synergy of blending hydrotreated and hydrocracked kerosene in the production of jet fuel](https://doi.org/10.35933/paliva.2022.02.01), Paliva 14 (2022) 2, 68–73 | Hydrotreated kerosene of set 2: pp. 70–71, sulfur, freezing point, density and distillation range; Table 2, p. 72, distillation limits met. P. 68, use of kerosene in diesel | CC BY 4.0 |
| **M** US EPA, [AP-42 Section 7.1, Liquid Storage Tanks](https://www.epa.gov/sites/default/files/2020-10/documents/ch07s01.pdf), October 2024 | Equation 1-24, p. 7.1-23; Equation 1-37, pp. 7.1-28 to 7.1-29; Table 7.1-2, p. 7.1-100 | US government document |
| **N** DESNZ and DEFRA, [UK Government GHG conversion factors 2026](https://www.gov.uk/government/publications/greenhouse-gas-reporting-conversion-factors-2026), revised flat file | "WTT- fuels", tonnes, ids 11_101_1013_15_1 and 11_101_1014_15_1 | Open Government Licence v3.0 |
| **O** European Union, [Regulation (EC) No 1272/2008, consolidated 1 September 2025](http://publications.europa.eu/resource/celex/02008R1272-20250901) | Annex VI, Table 3, index numbers 649-224-00-6 and 649-225-00-1 | EU legal text, reuse under Decision 2011/833/EU |
| **P** EBV, [safety data sheet H001, Heizöl EL and Heizöl EL schwefelarm](https://www.ebv-oil.org/cms/pdf/Sicherheitsdatenblatt_H001_(de-DE).pdf) (in German) | Sections 2, 14 and 16 | No open licence. Classification as facts |
| **Q** European Union, [Directive 2012/18/EU](http://publications.europa.eu/resource/celex/32012L0018) | Annex I, part 2, entry 34 | As O |

Not consulted: DIN 51603-1 and -6, EN 590 and ASTM D396 (paid), and the Ullmann chapter
[Heating Oil](https://doi.org/10.1002/14356007.a12_617.pub2), which an issue comment describes. No values from them are used
directly. The DIN limits come through [D] and [E], and the diesel density limit through [H]. A study of the same two components hydrotreated
as mixtures was set aside because its licence (CC BY-NC-ND) does not fit; no values from it are used.
