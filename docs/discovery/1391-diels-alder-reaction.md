# Diels-Alder reaction: tetrahydrophthalic anhydride from butadiene and maleic anhydride

[Issue #1391](https://github.com/ChemE-as-Code/process-library/issues/1391) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · P3

**Unreviewed discovery brief.** No process ID is reserved. Calculation maturity is not assessed.

**Recommendation: qualify the route for a concept-stage entry.** The Diels-Alder reaction is a
reaction class, so the brief selects one product: **tetrahydrophthalic anhydride (THPA)**.
An operator describes an operating 30 kt/a plant in public documents, both feeds already have library
processes, and the stoichiometry is one-to-one with no by-product. The plant's yield, distillation
residue and utilities are not public, so an inventory would rest on assumptions until a person
obtains them.

## Product

| Item | Decision |
| --- | --- |
| Substance | *cis*-1,2,3,6-Tetrahydrophthalic anhydride, C₈H₈O₃, the Δ⁴ isomer (ring double bond opposite the anhydride). NIST lists it as CAS 935-79-5 and the entry without stereochemistry as 85-43-8, with "butadiene-maleic anhydride adduct" among the latter's names [1, 2]. Suppliers sell under 85-43-8, so an entry should carry both numbers. |
| Not this product | 3,4,5,6-Tetrahydrophthalic anhydride (Δ¹) and liquid isomer mixtures, which need a further isomerisation; methyl-THPA (from isoprene or piperylene); hexahydrophthalic anhydride (from hydrogenating THPA). |
| Reference grade | The published limits of one commercial grade, THPA-d4: purity at least 99.5 %, maleic anhydride at most 0.05 %, acid at most 1.0 %, solidification point at least 100.5 °C, melt colour at most 50 Hazen, iron at most 1 ppm [3]. The sheet gives no assay methods and names no plant; that the Ravenna plant below meets the same limits is **ASSUMED**. |
| Functional unit | **1 t of molten THPA, 99.5 wt%, in the plant's product tank.** Flaking and bagging are an optional extra step. |

The same data sheet names epoxy hardening and polyester resins as main uses, with alkyd resins,
plasticisers and pesticide intermediates among the others [3].

### Why this product

- **Dicyclopentadiene** is also a Diels-Alder product, but its
  [own brief](1321-cyclopentadiene-dicyclopentadiene.md) covers it.
- **Ethylidene norbornene** starts from cyclopentadiene and butadiene and needs an isomerisation
  after the cycloaddition. Its deployment and balance were not researched here (**OPEN**).
- **THPA** isolates the reaction in one step from two purchased chemicals.

## Deployment evidence

| Evidence | What it shows | What it does not show |
| --- | --- | --- |
| Polynt, Ravenna (Italy), environmental statement 2025-2028 [4], §7.5.1, pp. 39-40 | THPA made since 1999 from pure maleic anhydride and 1,3-butadiene without a catalyst, purified by batch distillation. Capacity 30 000 t/a: 16 000 t/a liquid and 14 000 t/a solid | THPA output, yield, unit consumption. The statement reports energy for the whole site only |
| Same site, Seveso notification printed 2026-03-13 [5], section H, p. 8 | Two stirred reactors (first and second conversion), batch distillation at reduced pressure, flaking of part of the product, two 300 m³ stainless steel tanks | Temperatures, pressures, residence times |
| Puyang Huicheng (China), draft share prospectus [6], PDF pp. 61, 63 and 101 | Production at scale since 2003; 5 284 t of THPA made in 2014. Its scheme adds a mixed C4 stream (butadiene) to maleic anhydride, then cools and forms the product | Purity of its product. The scheme shows no distillation for THPA |
| The same prospectus, PDF p. 73 | World THPA demand of 54 000 t in 2011, a figure of the company's market section | Present demand (**OPEN**) |

**Commercial deployment is therefore verified for the selected route at company-statement level:**
non-catalytic addition in stirred reactors followed by batch vacuum distillation. No independent
measurement of the plant was found. The patents below are examples, not evidence of deployment.

## Route

C₄H₆ + C₄H₂O₃ → C₈H₈O₃

The addition is suprafacial, so the *cis* geometry of maleic anhydride is kept in the product.

| Variant | Source | Decision |
| --- | --- | --- |
| Butadiene gas into molten maleic anhydride, vacuum distillation | Ravenna plant [4, 5] | **Selected** |
| Same reaction, melt cleaned over porous packing against nitrogen instead of distilled | EP 0 004 405 B1 (Hüls) [7], claim and example 1 | Variant. Avoids distillation energy; spent packing needs a solvent wash. Industrial use **OPEN** |
| Mixed C4 stream as the butadiene source | Prospectus [6], PDF p. 63 | Variant. Couples THPA to a C4 raffinate co-product and needs an allocation |
| Reaction in a solvent | Prior art described in [7] | Excluded: the solvent must be dried out of the product |

**Reaction conditions.** The Hüls patent claims 60-160 °C, 1-10 bar and 1 to 1.3 mol of butadiene
per mol of anhydride. Its example 1 feeds butadiene to the melt over about 8 h while the temperature
rises from 60 to 120 °C, then holds for half an hour and strips with nitrogen [7]. The final
temperature must exceed the melting point of the product, which solidifies above 100 °C.
More butadiene and higher temperature both favour sticky polymeric by-products. Using these
conditions for the Ravenna sequence is **ASSUMED**.

**Side reactions.** Butadiene polymerises, alone or with maleic anhydride [7]. Water opens either
anhydride to its diacid. Both consume feed and end in the distillation residue or the product's
acid number.

## Process boundary

```text
maleic anhydride (molten) ─┐
butadiene (liquefied) ─────┼─> two stirred reactors ─> crude tank ─> batch vacuum still ─> THPA melt tank ─> product
nitrogen ──────────────────┘          │                                 │        │              └─> flaking, bagging (option)
                                      └─> vent gas ─> oxidiser <────────┘        └─> residue ─> incineration
                                                                        └─> ejector condensate ─> wastewater treatment
```

| Stream or step | Treatment |
| --- | --- |
| **Purchased feeds** | Molten maleic anhydride; 1,3-butadiene (polymer grade **ASSUMED**), whose storage inhibitor needs removal or tolerance (the patent example uses destabilised, dry butadiene [7]) |
| **Reaction** | Inside. Two stirred reactors in series, cooled; no catalyst |
| **Separation** | Inside. Batch distillation under steam-ejector vacuum [4]. Maleic anhydride boils first; the fore-cut returning to the reactor is **ASSUMED** |
| **Finishing** | Melt storage inside. Flaking and bagging optional, reported separately |
| **Recycle** | The caption of the operator's block diagram says recycle flows are in bold, but none is drawn so [4, p. 39]. Which streams recycle is **OPEN** |
| **Vents** | Reaction and distillation vents go to the site's thermal oxidiser [4] |
| **Wastewater** | Ejector condensate goes to an external treatment plant [4]; load **OPEN** |
| **Residue** | High-boiling organics are blended with waste water of the maleic anhydride unit and burnt on site, with heat recovery [4]. Treat as waste; no credit |
| **Co-products** | None sold from this route |
| **Upstream, outside** | Butane oxidation, butadiene extraction, nitrogen and steam supply |
| **Downstream, outside** | Everything after the THPA tank or bag. **Resin manufacture begins where THPA is charged to a kettle** with glycols, polyols or other acids, or is mixed with epoxy resin. Hydrogenation and isomerisation of THPA are also outside |

### Relation to library processes

| Library process | Link | Check before linking |
| --- | --- | --- |
| [maleic-anhydride-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/maleic-anhydride-1) (25 kt/a) | Supplies the anhydride. Its boundary ends at molten product, so no remelting is needed | A 30 kt/a THPA plant needs at least 19.3 kt/a, 77 % of that process's capacity |
| [butadiene-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/butadiene-1) (100 kt/a) | Supplies the butadiene, inhibited with 100 mg/kg of TBC | The same plant needs at least 10.7 kt/a, 11 % of that capacity |
| [butadiene-dehydrogenation-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/butadiene-dehydrogenation-1) | Alternative butadiene source | Choose one source; do not mix |

At Ravenna the anhydride is made next door and butadiene arrives by rail tank car [5]. The THPA unit
shares the oxidiser, incinerator and steam network with the anhydride unit. An entry must stop at
the THPA unit's own duties, or the burdens of `maleic-anhydride-1` would be counted twice.

A search found no process, `coverage.yaml` entry or `chemicals/` record for THPA. The
[alkyd](742-alkyd-resins.md) and
[unsaturated polyester](1165-unsaturated-polyester-resin.md) briefs both use phthalic
anhydride, so neither yet creates demand for this product inside the library.

## Mass balance

### Theoretical requirement

Molar masses (kg/kmol) from standard atomic weights: butadiene 54.090, maleic anhydride 98.057,
THPA 152.147, tetrahydrophthalic acid 170.162, water 18.015. The adduct holds every feed atom, so
the theoretical yield is 100 % by mass.

| kg | Per t of pure THPA | Per t of product at 99.5 wt% |
| --- | ---: | ---: |
| Maleic anhydride | 644.49 | 644.15 |
| 1,3-Butadiene | 355.51 | 355.32 |
| Water (forms the acid impurity) | – | 0.53 |
| **Total** | **1000.00** | **1000.00** |

The second column takes the 5 kg of non-THPA as tetrahydrophthalic acid (**ASSUMED**), within the
grade's 1.0 % acid limit. These are minimum feeds, not purchases.

### Screening case with losses

| Parameter | Value | Status |
| --- | --- | --- |
| Butadiene per mol of maleic anhydride | 1.0097 | Calculated from example 1 of [7]: 3 620 parts to 6 500 parts. The patent prints 1.02 for the same charge, which would need 3 657 parts. The masses are used here |
| Conversion of maleic anhydride to THPA | 100 % | **ASSUMED**. The 0.05 % limit in the product allows little to remain |
| THPA lost to distillation residue | 2 % of THPA formed | **ASSUMED**. No sourced value; range below |
| Excess butadiene | All to the vent, none recovered | **ASSUMED** |
| Feed impurities, polymer, dissolved losses to condensate | Not counted | **OPEN** |

| kg per t of product at 99.5 wt% | In | Out |
| --- | ---: | ---: |
| Maleic anhydride | 657.29 | – |
| 1,3-Butadiene | 366.06 | – |
| Water | 0.53 | – |
| THPA product (995 THPA, 5 acid) | – | 1000.00 |
| Distillation residue, counted as THPA | – | 20.40 |
| Butadiene to the oxidiser | – | 3.49 |
| **Total** | **1023.88** | **1023.88** |

Totals are rounded after summing. Nitrogen and motive steam pass through and are left out. The residue loss drives the result:

| Residue loss | Maleic anhydride | Butadiene | Residue |
| ---: | ---: | ---: | ---: |
| 1 % | 650.65 | 362.36 | 10.10 |
| 2 % | 657.29 | 366.06 | 20.40 |
| 5 % | 678.05 | 377.62 | 52.60 |

This script reproduces both balances:

```python
BD, MA, H2O = 54.090, 98.057, 18.015
THPA, ACID = BD + MA, BD + MA + H2O
n = 995 / THPA + 5 / ACID            # kmol of adduct in 1 t of product
water = 5 / ACID * H2O
print("minimum", round(n * MA, 2), round(n * BD, 2), round(water, 2))
excess = (3620 / BD) / (6500 / MA)   # EP 0004405 B1, example 1
for loss in (0.01, 0.02, 0.05):
    formed = n / (1 - loss)
    ma, bd = formed * MA, formed * BD * excess
    residue, vent = formed * loss * THPA, formed * BD * (excess - 1)
    assert abs(ma + bd + water - 1000 - residue - vent) < 1e-6
    print(loss, *(round(x, 2) for x in (ma, bd, residue, vent)))
```

### What the sources give for yield and excess

- **Yield: OPEN.** Example 1 of [7] gives charges but no product mass. Search results mentioned
  conversions and a yield from other patents, but their text could not be read, so none is used.
- **Vent flow: one plant figure.** The previous Ravenna statement gives about 40 kg/h of THPA off-gas
  [8, p. 44]; the current one omits the number. Over 8 000 h (**ASSUMED**) at the full 30 000 t/a
  that is about 11 kg per t. Its composition is not given and probably includes nitrogen, so
  it does not confirm the 3.5 kg of butadiene above.

## Energy

- **Reaction heat: use only as an estimate.** The addition turns two π bonds into two σ bonds. The parent
  reaction, butadiene and ethylene to cyclohexene, releases 165.6 kJ/mol from the gas-phase enthalpies
  of formation in the NIST WebBook (−4.32, 108.8 and 52.47 kJ/mol) [9]. Taken over to THPA
  (**ASSUMED**), that is about **1.1 GJ per t**.
- **The direct data disagree.** NIST lists a calorimetric −283.62 kJ/mol for this reaction [10]. Its
  formation enthalpies for solid THPA (−772 kJ/mol), solid maleic anhydride (−470 kJ/mol) and gaseous
  butadiene give about −411 kJ/mol [1, 9, 10]. Neither fits the parent reaction, and phase changes are too
  small to explain the gaps. Relief and cooling design needs a measured value.
- **Distillation heat.** NIST's 53.1 kJ/mol enthalpy of vaporisation [1] gives 0.35 GJ per t for one
  evaporation without reflux, feed heating or losses. It is a floor, not a duty.
- **Utilities: OPEN.** No source gives steam, power, cooling or nitrogen for the THPA unit. The
  Ravenna indices per tonne cover both anhydrides and the site's exported power, so they must not be
  assigned to THPA.

## Emissions, wastes and hazards

- **Butadiene** is flammable and hazardous to health; the operator handles it in closed systems [4].
  Vent destruction efficiency and fugitive losses are **OPEN**.
- **Runaway and polymerisation.** An exothermic reaction, a melt that freezes near 100 °C and a
  polymerising feed need dosing control and heat tracing. No open hazard study was found.
- **THPA and maleic anhydride dust and vapour** call for enclosed flaking and extraction. Check the
  current harmonised classification of both before writing any hazard statement (**OPEN**).
- **Combustion products** of vent and residue are fossil CO₂ if both feeds are fossil. Full oxidation
  of the screening case's losses gives 20.40 × 8 × 44.009 / 152.147 + 3.49 × 4 × 44.009 / 54.090 =
  **58.5 kg CO₂ per t**, before any auxiliary fuel.

## Qualification

**Qualify for a concept-stage entry, keep P3.** Product, route, boundary and theoretical feeds are
sourced. The following block anything beyond concept, in this order:

1. **Yield and residue** per tonne from the operator, or a permit file with unit consumptions. The
   regional permit (AIA) of the Ravenna site was searched for and not found.
2. **Utilities of the THPA unit**: still reboiler steam, vacuum steam, cooling, power, nitrogen, and
   flaking duties if solid product is chosen.
3. **Reaction conditions** of the two-reactor plant and which streams recycle.
4. **A reliable reaction enthalpy** in the melt.
5. **Vent and condensate composition**, inhibitor fate and treatment efficiencies.
6. **Present market size** and other operating producers.

LCI links wanted: maleic anhydride and butadiene from the library, steam, electricity, cooling water,
nitrogen, incineration of organic residue and industrial wastewater treatment. With no co-product,
no allocation is needed for the selected variant.

## Sources

All pages were read on 2026-12-31. Values are restated, not copied.

1. NIST Chemistry WebBook, SRD 69, [cis-1,2,3,6-tetrahydrophthalic anhydride, 935-79-5](https://webbook.nist.gov/cgi/cbook.cgi?ID=C935795): condensed-phase thermochemistry and phase-change data.
2. NIST Chemistry WebBook, [1,3-isobenzofurandione, 3a,4,7,7a-tetrahydro-, 85-43-8](https://webbook.nist.gov/cgi/cbook.cgi?ID=C85438): identity and other names.
3. Broadview Technologies, [THPA-d4 data sheet](https://www.broadview-tech.com/wp-content/uploads/THPA.pdf), one page, undated.
4. Polynt S.p.A., [Dichiarazione Ambientale 2025-2028, Stabilimento di Ravenna](https://www.polynt.com/media/mhohsw42/dichiarazione-ambientale-ravenna-2025.pdf), rev. 00, 2025-11-10: §7.5.1 (pp. 39-40), §7.6 (p. 44), energy indices (p. 76).
5. Polynt S.p.A., [public Seveso notification, Ravenna, code NH022, notification 5235](https://comune.ravenna.it/wp-content/uploads/2026/03/POLYNT.pdf), Comune di Ravenna, section H (p. 8).
6. Puyang Huicheng Electronic Material Co., [draft prospectus](http://pdf.dfcfw.com/pdf/H2_AN201504030009087689_1.pdf) (Chinese), 2015. PDF pages are one higher than the printed ones.
7. Chemische Werke Hüls AG, [EP 0 004 405 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP0004405NWB1/document.pdf) (German), granted 1981-11-25: description, example 1 and claim.
8. Polynt S.p.A., [Dichiarazione Ambientale 2022-2025, Stabilimento di Ravenna](https://www.polynt.com/media/jziliynj/dichiarazione-ambientale-ravenna-2025.pdf), rev. 00, 2024-11-15: p. 44.
9. NIST Chemistry WebBook, gas-phase thermochemistry of [cyclohexene](https://webbook.nist.gov/cgi/cbook.cgi?ID=C110838&Mask=1&Units=SI), [1,3-butadiene](https://webbook.nist.gov/cgi/cbook.cgi?ID=C106990&Mask=1&Units=SI) and [ethylene](https://webbook.nist.gov/cgi/cbook.cgi?ID=C74851&Mask=1&Units=SI).
10. NIST Chemistry WebBook, maleic anhydride: [reaction thermochemistry](https://webbook.nist.gov/cgi/cbook.cgi?ID=C108316&Mask=8) (citing Ghitau, Ciopec et al., 1983) and [condensed-phase data](https://webbook.nist.gov/cgi/cbook.cgi?ID=C108316&Mask=2&Units=SI).

**Not reached (OPEN).** Google Patents refused automated requests, so HU 197321 B (continuous
THPA from a C4 fraction), CN 1660831 A and CN 108586398 A remain unread leads. The Kirk-Othmer
chapter *Diels-Alder Reaction* ([encyclopedia DOI](https://doi.org/10.1002/0471238961)) supplied only
its title; chapter edition, chapter DOI and sections are unchecked.
