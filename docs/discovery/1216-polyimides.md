---
stage: design-brief/v1
issue: 1216
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: web converting and coating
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
# Polyimides (PMDA–ODA film by thermal imidisation)

[Issue #1216](https://github.com/ChemE-as-Code/process-library/issues/1216) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed*

Numbers in parentheses point to the [source register](#source-register). A figure is either cited,
*calculated* from cited figures, **ASSUMED** (our choice) or **OPEN** (not available to us). For US patents, "col. 8:28–37" means column 8, lines 28 to 37.

## Answer

- **Gate product:** finished polyimide film, slit and wound. The soluble precursor is an intermediate inside the
  boundary. Bulk resin is a different product and is excluded.
- **Chemistry:** pyromellitic dianhydride (PMDA) and 4,4'-oxydianiline (ODA) in N,N-dimethylacetamide (DMAc), cast
  on a steel belt and closed to the imide by heat.
- **Solvent boundary:** condensers, scrubber, carbon beds **and the DMAc still are inside**, even where a contractor
  runs the still. Only make-up DMAc enters.
- **Main result:** 1 t of film takes 612 kg of PMDA and 562 kg of ODA, and moves about 3.5 t of DMAc round the loop.
- **Make-up DMAc is not settled.** The stage efficiencies of a planned plant (1) give 204 kg/t, our design case. The same report's
  overall figure gives 326 kg/t (both *calculated*). If only 80% were captured, make-up would be 843 kg/t. That 80% is **ASSUMED**,
  our own stress test: no source we read reports so low a capture efficiency.
- **The design case is optimistic.** The planned plant's condensers could not reach their stated 95% at the stated temperature
  and gas flow ([check below](#can-the-condensers-do-it)).
- **Deployment:** polyimide film is made commercially by DuPont and Kaneka (4, 5), but neither source says how the ring is
  closed. A review (3, p. 2) and a patent application (8, ¶[0004]) describe thermal closure as a common film route, without
  naming a plant. Our two plant documents are **plans** (1, 2). The issue's "unverified" line stands for this route with DMAc.
- **Recommendation:** keep **P3**. The balance is good enough to scope a concept process, but not to publish an
  inventory.

## Which product

| Form | What leaves the gate | Decision |
| --- | --- | --- |
| **Finished film** | Dry, imidised film on rolls | **Selected.** The only form with open plant-level figures (1, 2). All solvent stays on the maker's side of the gate |
| Soluble precursor: poly(amic acid) varnish | Polymer still dissolved in most of its solvent | Excluded as gate product. The buyer evaporates the solvent, so the largest flow would fall outside the boundary. It is stage 2 below, and it is traded: one film plant buys it (2, PDF p. 6) |
| Bulk or moulding resin | Powder, pellets or formed stock | Excluded. It needs its own steps (precipitation and sintering, or melt polymerisation), and no open balance was found. Polyetherimide has its own monomer chain and deserves a separate issue |

**Reference grade:** general-purpose film, 25 µm (**ASSUMED**). Density, residual solvent and
thickness mix are **OPEN**, so no area per tonne is given.

## Which route

| Choice | Decision |
| --- | --- |
| **Thermal ring closure** | **Selected.** Water is the only by-product, and the vapour holds only DMAc, water and air |
| Chemical ring closure (acetic anhydride and a tertiary amine) | Variant. It gives a self-supporting gel film quickly, and one film patent prefers it for stretching (6, col. 4:52–60). It adds acetic acid and amine to the solvent loop, see [below](#chemical-variant) |
| **DMAc** | **Selected**: used in (1, p. 60), (2, PDF p. 24) and (6, col. 8:28–29) |
| N-methyl-2-pyrrolidone (NMP) or dimethylformamide (DMF) | Variants. Both are named as suitable solvents (6, col. 3:35–38) |

The plant in (1) replaces part of the ODA with p-phenylenediamine (PDA). We use the plain PMDA–ODA polymer because its
recipe is exact (6, col. 8:28–37). Process losses and solvent figures are carried over from (1), which is **ASSUMED** to be valid.

## Chemistry

1. C₁₀H₂O₆ (PMDA) + C₁₂H₁₂N₂O (ODA) → poly(amic acid) unit, C₂₂H₁₄N₂O₇
2. C₂₂H₁₄N₂O₇ → C₂₂H₁₀N₂O₅ (polyimide unit) + 2 H₂O

| Per kmol of repeat unit (*calculated*, atomic masses from 13) | kg |
| --- | ---: |
| PMDA | 218.12 |
| ODA | 200.24 |
| Water of imidisation | 36.03 |
| **Polyimide** | **382.33** |

The monomers must be close to 1:1. Example 1 of (6) uses 0.1 kmol of each in 190.6 kg of dry DMAc (col. 8:28–31), which is 18.0 wt% solids
(*calculated*). Plant (1) works at 25.2 wt% (*calculated* from its yearly tonnages, p. 51). The review gives 10–20% as
common (3, p. 2).

## Functional unit and boundary

**1,000 kg of slit polyimide film on rolls at the plant gate.**

```text
PMDA, ODA            make-up DMAc
    |                     |
    v                     v
 [1: dissolve, polymerise] <-------------- recycled DMAc ------+
    |                                                          |
 [2: filter, adjust, degas]  poly(amic acid) solution          |
    |                                                          |
 [3: cast on belt, dry] --- DMAc vapour ---+                   |
    |                                      v                   |
 [4: imidise in oven] -- water, DMAc --> [6: condense, scrub]  |
    |                                      |        |          |
 [5: test, slit, wind]                crude DMAc  [carbon]     |
    |                                      |        |          |
    v                                      v        v          |
 film, 1,000 kg                       [7: vacuum still] -------+
                                           |        air
                                           v
                              water to treatment, residue to incineration
```

| Stage | Conditions | Decision |
| --- | --- | --- |
| 1 Polymerise | Diamine dissolved first, PMDA added in portions; 50–60 °C, 6–8 h, batch (1, pp. 60–61) | Inside |
| 2 Filter, adjust viscosity, degas | Vacuum of 3.3 kPa absolute, about 24 h standing (1, p. 61) | Inside |
| 3 Cast and dry | Steel belt, about 160 °C, 12–30 min per turn; about 99% of the DMAc leaves here (1, pp. 62, 69) | Inside |
| 4 Imidise | 280–380 °C in zones, 20–30 min, electric (1, p. 63) | Inside |
| 5 Test, slit, surface treatment | Corona treatment; ozone is destroyed over a catalyst (1, p. 64) | Inside |
| 6 Condense, scrub, adsorb | Four condensers in series to 50–60 °C, water scrubber, carbon (1, p. 65) | Inside |
| 7 DMAc still | Vacuum distillation; conditions **OPEN** | **Inside** |
| Water treatment, incineration, carbon regeneration | | Outside; linked as waste services |
| PMDA, ODA and DMAc production | | Outside; purchased |

**Why the still is inside.** Crude condensate is taken as a quarter water (1, p. 81), and the recipe calls for dry solvent (6, col. 8:29). If
the still were left out, crude DMAc would look like a saleable by-product and hide the energy and loss of cleaning it. Sites
do differ: plant (1) sends the crude to a contractor and takes it back (p. 98); plant (2) returns it to the varnish
supplier (PDF p. 24).

## Audit of the plant report

Source (1) is the environmental report of a **planned** 1,000 t/a plant with ten lines. Its yearly balance (p. 51) is the best open data
found, but it does not agree with itself. All checks are *calculated*.

| Check | Finding | What we do |
| --- | --- | --- |
| Monomer ratio | 600 t PMDA is 2.75 kmol per tonne of film; 525 t ODA and 90 t PDA are 3.45. The ratio is 0.80, but the text says about 1:1 (p. 60). A 1:1 ratio would need 753 t of PMDA | Do not use its monomer figures; use stoichiometry |
| Water of imidisation | About 99 t/a, not listed as a product | Calculate it |
| DMAc from the scrubber | Its own efficiencies give 158 t/a, but the 4,736 t/a of recovered liquid counts only the scrubber **water** | Add it. The liquid becomes 4,894 t/a at 73.1 wt% DMAc |
| Moisture from air | 883 t/a is listed as an input without a measurement | Treat as a balancing item |
| Output total | Lines add to 5,873.66 t/a; the table prints 5,874.11 | Rounding or a missing line |
| "Other losses" of 43.7 t/a | Exactly closes the solids: 1,215 − 99.1 = 1,115.9 t/a | Leave out; test as a sensitivity |
| Overall capture | Stage efficiencies (95% condensed, 88% of the rest scrubbed) give 99.4% to the liquid; p. 95 says 95.7% overall, and p. 97 says 99.83% with carbon | Use 99.4% as the design case; test 95.7%. The report calls it both a collection efficiency and an emission cut, so it may include carbon |
| Still | p. 69 describes one on site; p. 98 says there is none | Follow p. 98 for the site; keep the still in our boundary |

**The solvent-to-film ratio does have support.** Plant (1) uses 3.6 t of DMAc per tonne of film. Plant (2) plans to turn 150 t/a of
varnish into 30 t/a of film. At 70% DMAc, the top of its stated range, that is 3.5 t/t (*calculated*). Its own table then lists 99.675 t/a
of recovered solvent, which matches 95% condensation, while its text says 8.558 t/a (2, PDF pp. 27–28). We read the text figure as an
error.

### Can the condensers do it?

**Not at the stated conditions.** This check is *calculated* from the report's own figures.

| Quantity | DMAc in the gas, g/m³ | Basis |
| --- | ---: | --- |
| Entering the condensers | 10 | 3,600 t/a in five trains of 10,000 m³/h for 7,200 h (1, pp. 70–71) |
| Leaving, if 95% condenses | 0.5 | 5% of the line above |
| Saturated with pure DMAc at 50 °C | about 27 | Clausius–Clapeyron from 165.5 °C (1, p. 50) with 49 kJ/mol (9); ideal gas |
| Same, with the heat of vaporisation at its upper limit of 56 kJ/mol | about 14 | As above |

At 50 °C the gas can hold more DMAc than it carries, so pure DMAc would not condense at all. Water in the liquid lowers the
limit, but we have no vapour–liquid data to say how far. Water is even further from condensing: about 1,100 kg/t in this gas
is 3 g/m³, and saturation at 50 °C is about 83 g/m³ (13). A real plant needs a much
smaller gas flow, a much colder condenser, or a scrubber that does most of the work.

**The stated gas flow also looks too high for the electricity.** It is 360,000 m³ per tonne of film. Heating that much air from
20 to 160 °C once takes about 16,900 kWh/t (air at 1.2 kg/m³ and 1.006 kJ/(kg K), **ASSUMED**). The whole plant is said to use
8,000 kWh/t. Recirculating hot gas could explain both points, but the report does not describe it. The true gas flow is **OPEN**.

## Mass balance

Basis: polymer made is 1,072.2 kg, for 1,000 kg of film, 28 kg of rejects, 42 kg of trim and 2.2 kg of filter residue
(1, pp. 51, 78–79). That is 2.804 kmol of repeat units.

### Solvent loop in the design case, kg per t of film

| Item | kg | Basis |
| --- | ---: | --- |
| DMAc charged | 3,476 | 25.2 wt% solids, from (1) |
| Condensed | 3,302 | 95% (1, p. 65) |
| Scrubbed | 153 | 88% of the rest (1, p. 98) |
| Held on carbon | 15.6 | 75% of the rest (1, p. 70) |
| Emitted from stacks | 5.2 | By difference |
| **Captured, sent to the still** | **3,455** | 99.4% of the charge |
| Water in the same liquid | 1,277 | Condensate at 25 wt% water, plus 176 kg of scrubber water (1, p. 81) |
| Recycled | 3,272 | 94.7% still yield, **ASSUMED** |
| **Make-up DMAc** | **204** | Charge less recycle |

**The still yield is borrowed.** No open yield was found for DMAc from film condensate. A design study for NMP from polymer-precursor waste
gives 94.7% (7, p. 123); an example with 100 kg of polyimide film waste gives 94.6% for DMF (8, ¶[0060], ¶[0067]). Both
feeds hold other contaminants, so the yield here may differ in either direction.

### Whole system in the design case, kg per t of film

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| PMDA | 611.7 | **Film** | **1,000.0** |
| ODA | 561.5 | Rejected film | 28.0 |
| Make-up DMAc | 204.0 | Edge trim | 42.0 |
| Scrubber water | 176.0 | Filter residue | 2.2 |
| Moisture from air | 999.8 | Water from the still | 1,276.8 |
| | | DMAc lost in the still | 183.1 |
| | | DMAc on spent carbon | 15.6 |
| | | DMAc to air | 5.2 |
| **Total** | **2,553.0** | **Total** | **2,552.9** |

- The residual is −0.1 kg, from rounding. **The balance closes by construction**: air moisture is found by difference.
- The water leaving includes **101 kg of water of imidisation**. The rest is scrubber water and air moisture.
- **Air moisture is the weakest line.** The report chose 25% water in the condensate as a cautious design value (1, p. 81). If no air
  moisture were caught, still water would fall from 1,277 to 277 kg/t.
- Not included, all **OPEN**: solvent left in the film, solvent in the filter residue, diffuse losses beyond the 0.16 kg/t in (1, p. 51),
  still heavies, DMAc hydrolysis and wet carbon mass.

### Sensitivity

Three fractions set the make-up, and they must not be mixed up:

| Fraction | Meaning | Design case |
| --- | --- | --- |
| Routed to recovery, *R* | DMAc entering the condensers and scrubber / DMAc charged | 100%: the report has all DMAc evaporate and be collected (1, p. 69) |
| Capture efficiency, *C* | DMAc in the liquid sent to the still / DMAc entering the condensers and scrubber | 99.4%, from the stage efficiencies (1, pp. 65, 98) |
| Still yield, *Y* | DMAc recycled / DMAc sent to the still | 94.7%, **ASSUMED** |

Make-up = charge × (1 − *R* × *C* × *Y*). Each row below changes only what it names.

| Case | DMAc charged, kg/t | Make-up, kg/t |
| --- | ---: | ---: |
| **Design case** | **3,476** | **204** |
| *Y* = 99% (**ASSUMED**) | 3,476 | 55 |
| Solids 18.0 wt%, as in (6, col. 8:28–31) | 5,345 | 314 |
| Solids 10 wt%, the low end in (3, p. 2) | 10,559 | 620 |
| Including the 43.7 kg/t of "other losses" (1, p. 51) | 3,618 | 212 |
| *C* = 95.7%, reading the overall figure in (1, p. 95) as capture to liquid | 3,476 | 326 |
| *C* = 80% (**ASSUMED** stress test, no source) | 3,476 | 843 |
| *R* = 80%, close to the share in (3, p. 2); *C* stays at 99.4% (**ASSUMED** for this case) | 3,476 | 858 |
| No recovery | 3,476 | 3,476 |

**The review's figure is a routed share, not a capture efficiency.** It says that close to 80% of the solvent has to pass through
the recovery system (3, p. 2). It does not say how much of that is captured, or where the rest goes. Our design case routes all
of it, so the two sources differ on *R*. The *R* and *C* cases give similar make-up only because the two fractions multiply.

"Other losses" would also raise both monomers by 4.1%. The spread shows why **a metered solvent balance matters more than any
other missing number**.

## Energy

| Item | Per t of film | Basis |
| --- | ---: | --- |
| Electricity, film plant without a still | 8,000 kWh | Design figure; dryers and ovens are all electric (1, p. 95) |
| of which DMAc evaporation in the dryer | about 540 kWh | *Calculated*, latent heat only, 49 kJ/mol (9). Most of the rest is not itemised |
| Steam for the still | about 3.2 t | *Calculated*: 2.47 t of steam per tonne of water, a DMF–water column fed at 63% DMF (10, col. 4:19–33). Use for DMAc is **ASSUMED**. With no air moisture, about 0.7 t |
| Least heat to boil the crude once | 4.8 GJ | *Calculated*: 2.9 GJ for water and 1.9 GJ for DMAc, latent heat only (9, 13), no heat recovery |

In the design case, air moisture makes up most of the water in the still. Drying the oven air, or using nitrogen, would cut the steam but costs energy
elsewhere. That trade-off is **OPEN**.

## Chemical variant

Example 1 of (6) adds 2.5 mol of acetic anhydride and 2.0 mol of pyridine per mole of amic acid units (col. 8:34–37). We read a "unit" as one repeat
unit, since two moles of anhydride are then needed at least.

| kg per t of film (*calculated*, same film losses) | |
| --- | ---: |
| Acetic anhydride charged | 716 |
| Pyridine charged | 444 |
| Acetic acid formed | 674 |
| Anhydride left over | 143 |
| DMAc charged, at 18.0 wt% solids | 5,345 |

The acid cannot simply be distilled off. A recovery patent for DMF reports azeotropes that prevent simple fractional distillation, and
neutralises the acid first (8, ¶[0007], ¶[0011]). DMAc also forms a high-boiling azeotrope with acetic acid
(11, col. 4:42–47). This is the main reason for choosing
the thermal route first.

## Wastes

| Stream | kg/t | Route |
| --- | ---: | --- |
| Trim and rejects, solvent-free | 70 | Sold for reuse (1, pp. 78–79); the use is **OPEN** |
| Filter residue | 2.2 | Hazardous waste (1, p. 78) |
| Spent carbon | 108 | Hazardous waste (1, p. 80) |
| Still loss | 183 | Incineration (**ASSUMED**). Split between residue, vent and water **OPEN** |
| Still water | 1,277 | Wastewater plant. In the DMF column of (10, col. 4:25–26) it holds 0.07% solvent, which would be about 0.9 kg/t here |

## Rules on the solvent

The EU restricts DMAc at 0.3% or more (12, annex, entry 80). After **23 December 2026**, makers and users must keep worker
exposure below 13 mg/m³ (long-term, inhaled) and 1.8 mg/kg of body weight per day (skin). Suppliers must put these limits in their
safety data sheets and chemical safety reports. Solvent use for man-made fibres has until 23 June 2029; film is not named in that exception.
This is a reading of the text, not legal advice.

## Crosswalk to the library

| Repository item | What it supplies | What it does not |
| --- | --- | --- |
| `n-methyl-2-pyrrolidone-1` | NMP, for an NMP variant | DMAc. The library has **no DMAc process** |
| `phthalic-anhydride-1` | A related vapour-phase air oxidation | PMDA |
| `trimellitic-anhydride-1` | A design brief for the three-acid relative | PMDA; it has no flowsheet or inventory |
| [#1562](https://github.com/ChemE-as-Code/process-library/issues/1562) | The place for PMDA | Not yet a process |
| `acetic-anhydride-1`, `acetic-acid-recovery-1` | Reagent for the chemical variant; acid–water separation | Separation of acetic acid from DMAc |
| [#1029 high-performance fibres](1029-high-performance-fibres.md) | Lists polyimide fibre scale and points here | It models para-aramid yarn; no polyimide balance |
| [#996 polymer film](996-polymer-film.md) | A stretched film line | It is melt-cast polypropylene, with no solvent |
| [#992 elastane](992-elastane-fibre.md), [#994 acrylic fibre](994-acrylic-fibre.md) | Two other DMAc loops; one DMAc process would serve all three | A measured recovery for film |
| `utility-wwtp` | An outlet for still water | Not checked for DMAc load |

**ODA has no library entry** and is a new upstream candidate. Together, ODA and PMDA are 1.17 t per tonne of film, so a cradle-to-gate
result cannot be made until both exist.

## Hazards

**Not assessed.** Points to resolve before any design:

- DMAc exposure and vapour–air mixtures in heated dryers;
- ODA, listed as a suspected carcinogen, and PMDA, listed as a sensitiser, both handled as powders (1, p. 51);
- DMAc breaking down on long heating in the still.

## Open points

1. **A metered DMAc balance** from a running film plant: charge, make-up, share routed to recovery, capture efficiency,
   still yield, dryer gas flow and condenser temperature.
2. **An operating plant** confirmed to use thermal ring closure in DMAc, with its tonnage.
3. **Still design:** vapour–liquid data for DMAc and water, purity needed for recycle, heavies.
4. **Moisture caught with the solvent**, which sets the still's duty.
5. **Split of the 8,000 kWh** between dryer, oven, fans and pumps.
6. **PMDA and ODA** supply chains.
7. **Film data:** density, thickness mix, residual solvent.
8. A third planning notice, for a 600 t/a film plant in Pingjiang, China, could not be opened (connection timed out twice), so nothing
   from it is used.
9. **Freedom to operate** was not checked.

**Next step:** answer point 1 or 2. Then start one concept process for film with the still included, and open issues for ODA and
DMAc.

## Source register

Read on 30 December 2026, in the parts cited. Facts are restated in our own words; no text, table or figure is copied. For (1),
*p.* is the printed page, which is the PDF page less 12.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | [Environmental impact report](https://sthjj.ordos.gov.cn/ywgz_6642/hpyxpj_6651/jsxmbgbgs_161699/xmsl/202609/P020260903405509509064.pdf), first phase of a 3,300 t/a polyimide film project, published by the Ordos ecology and environment bureau, China, September 2026 (in Chinese). Pages 50–51, 60–66, 69–71, 78–82, 94–98 | Route, conditions, losses, solvent capture, electricity | No open licence found, so single facts only |
| 2 | [Environmental impact form](https://zjjcmspublic.oss-cn-hangzhou-zwynet-d01-a.internet.cloud.zj.gov.cn/jcms_files/jcms1/web3498/site/attach/0/d670e6eacd7d4047b7937694065b5cf7.pdf), 30 t/a polyimide film project, Ningbo, China (in Chinese). PDF pp. 6, 24, 26–28 | Cross-check of solvent ratio and condensation | As 1 |
| 3 | Li D. and others, *Application progress on green solvents in synthesis of polyimide and preparation of polyimide films*, Insulating Materials 57(10), 2024, 1–8, [doi:10.16790/j.cnki.1009-9239.im.2024.10.001](https://castjournals.cast.org.cn/joweb/jycl/CN/PDF/10.16790/j.cnki.1009-9239.im.2024.10.001), p. 2 (in Chinese) | Share of solvent routed to recovery (not capture efficiency), solids content, common route | As 1 |
| 4 | DuPont, [new production line in Circleville, Ohio](https://www.dupont.com/news/dupont-completes-new-production-line-circleville-ohio.html), 20 January 2022 | Commercial film production | Company copyright, facts only |
| 5 | Kaneka, [new polyimide film plant in Malaysia](https://kaneka.co.jp/en/topics/news/new-plant-to-be-constructed-in-malaysia-for-production-of-polyimide-film-capital-investment-of-approximately-8-billion-yen-designed-to-expand-and-enhance-competitiveness-of-business), 19 April 2012 | Commercial film production | As 4 |
| 6 | [US 5,460,890](https://patents.google.com/patent/US5460890A/en), *Biaxially stretched isotropic polyimide film having specific properties*. Cols. 3–4, 8 | Recipe, chemical ring closure, solvents | US patent text: typically not under copyright, apart from marked notices |
| 7 | B. M. Pastore and others, [*Life cycle assessment of N-methyl-2-pyrrolidone reduction strategies in the manufacture of resin precursors*](https://engineering.rowan.edu/_docs/faculty/slater-solvent-study.pdf), Clean Technologies and Environmental Policy, 2016, [doi:10.1007/s10098-016-1180-5](https://doi.org/10.1007/s10098-016-1180-5). Journal p. 123 | Still yield, by analogy | Publisher copyright, single facts only |
| 8 | [US 2024/0336557 A1](https://patents.google.com/patent/US20240336557A1/en), *Method for continuously recovering dimethylformamide from waste solution resulting from production of polyimide*. ¶[0004], ¶[0007], ¶[0011], ¶[0060]–[0067] | Still yield, by analogy; azeotropes; common route | As 6 |
| 9 | NIST Chemistry WebBook, [N,N-dimethylacetamide, phase change data](https://webbook.nist.gov/cgi/cbook.cgi?ID=C127195&Units=SI&Mask=4): 49 ± 7 kJ/mol, average of seven values | Heat of vaporisation | Single value cited |
| 10 | [US 4,177,111](https://patents.google.com/patent/US4177111A/en), *Process for the recovery of dimethylacylamides*. Col. 4 | Steam for the still, by analogy | As 6 |
| 11 | [US 7,547,378](https://patents.google.com/patent/US7547378B2/en), *Method for the purification of dimethylacetamide (DMAc)*. Col. 4 | DMAc and acetic acid azeotrope | As 6 |
| 12 | [Commission Regulation (EU) 2025/1090](https://eur-lex.europa.eu/eli/reg/2025/1090/oj), OJ L, 3 June 2025, annex. Read in the copy kept by the [Bulgarian environment ministry](https://www.moew.government.bg/static/media/ups/articles/attachments/OJ_L_202501090_EN_TXT13f743b5512b74945bd267ebbf6a3a31.pdf) | EU restriction | EU legal text, reuse under [Decision 2011/833/EU](https://eur-lex.europa.eu/eli/dec/2011/833/oj) |
| 13 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, modules `elements` (`periodic_table`) and `iapws` | Atomic masses; heat of vaporisation of water, 2,256.5 kJ/kg at 101.325 kPa; its vapour pressure at 50 °C, 12.35 kPa | MIT |

**Encyclopedia records, titles only, no values used:** Ullmann, *Polyimides*; Kirk-Othmer, *Polyimides*.
