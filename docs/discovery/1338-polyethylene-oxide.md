# Polyethylene oxide: water-soluble powder, 4 million g/mol

[Issue #1338](https://github.com/ChemE-as-Code/process-library/issues/1338) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Proposed brief, unreviewed.** No process ID is reserved. Maturity: not assessed. Sources were read on 2026-12-31.

**Recommendation: model a batch suspension polymerisation of ethylene oxide (EO) in isopentane, with a calcium-ammonia
catalyst.** The polymer does not dissolve in isopentane, so it forms as solid grains that are centrifuged and dried.

- **One tonne of powder takes about** 1,001 kg of EO, 1.4 kg of calcium, 5 kg of silica and 15 kg of make-up isopentane
  (*calculated*). The EO and isopentane losses rest on **ASSUMED** recovery rates.
- **The reaction releases about 2.1 GJ/t**, within a range of 2.0 to 2.6 (*calculated*). It runs near 31 °C, so this heat
  is hard to remove and hard to reuse.
- **The best evidence is a set of 15 plant runs** printed in a patent [1, col. 9]. Seven of them match this grade.
- **The largest gaps are isopentane losses, steam and electricity use, and plant capacity.**

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric.

## Product and grade

| Item | Reference case | Basis |
| --- | --- | --- |
| Product | Poly(ethylene oxide) homopolymer powder, CAS 25322-68-3 | [2, p. 2] |
| Molecular weight, nominal | About 4,000,000 g/mol | POLYOX WSR-301 [3, pp. 15, 16]. The maker's value comes from flow measurements; other methods may differ [3, p. 16; 4, p. 5] |
| Molecular weight range of this grade | **OPEN** | The sources we read give one approximate value for WSR-301, with no minimum, maximum or distribution |
| Viscosity, 1% in water at 25 °C | 1,650 to 5,500 mPa·s | [3, p. 15] |
| Anti-caking agent | 0.5% colloidal silica | Patent example [1, col. 5]. The safety sheet of a sister grade allows up to 3% fumed silica [2, p. 2] |
| Catalyst residue | At most 1.0% alkaline earth metals, counted as CaO | [3, p. 18] |
| Moisture as packed | Below 1% | [3, p. 18]. Set to zero in the balance (**ASSUMED**) |
| Stabiliser | 0.05% phenolic antioxidant | **ASSUMED**, type and dose. The safety sheet names none [2, p. 2] |
| Residual EO | **OPEN** | The safety sheet warns that EO may be present, without a number [2, p. 9] |

**Use:** pumping aid for concrete, binder and lubricant for ceramics, and thickener for denture adhesives
[3, pp. 8, 9, 11].

**The nominal 4,000,000 g/mol and the viscosity window together define the reference case.** With the grade's own range
OPEN, a powder counts as this grade if its 1% solution falls between 1,650 and 5,500 mPa·s at 25 °C. We do not convert
that window into a molecular-weight range, because the result would depend on the method and formula chosen. The
100,000 to 8,000,000 g/mol quoted below covers the whole product family, not WSR-301.

**Functional unit: 1,000 kg of dried, stabilised powder at the plant gate.** Compare it only with grades of similar
solution viscosity.

### How it differs from related products

| Product | Size | How it is made |
| --- | --- | --- |
| **This product** | Nominal 4,000,000 g/mol. The POLYOX family as a whole spans about 100,000 to 8,000,000 g/mol [3, p. 3] | Metal catalyst, solid grains in a hydrocarbon. No starter is dosed |
| Polyethylene glycol (PEG) | Much shorter chains of the same repeat unit. The upper limit of commercial grades is **OPEN** | EO is added to water or a glycol with a base catalyst. The starter sets the chain length (textbook chemistry, no plant source read) |
| Polyether polyol, [brief #1147](1147-polyether-polyols.md) | About 3,000 g/mol for its reference triol | Mostly propylene oxide, added to glycerol with potassium hydroxide |

**The PEG and polyol routes cannot simply be run for longer.** One chain of 4,000,000 g/mol holds about 90,800 EO units.
If each water molecule started one chain, only 4.5 ppm of water by weight would use up every chain of this size
(*calculated*). Feeds must therefore be very dry.

## Route screen

| Route | Conditions and result | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **Calcium-ammonia catalyst in isopentane**, modified with propylene oxide and acetonitrile | 31 °C, about 8% monomer, cooled by boiling diluent [1, col. 5] | **Commercial**, by two patents [1, col. 1; 5, col. 1]. Batches of 3.7 to 6.2 t (*calculated* below) | **Selected** |
| Calcium-ammonia catalyst with an organic dioxide, in n-hexane | About 28 °C, 725 kg of polymer per kg of calcium, 3,460,000 g/mol, 0.2% ash [6, Example V] | Patent example only. Commercial scale **OPEN** | Variant |
| Zinc alkoxide catalyst in n-hexane | 40 °C, 3 to 7 h, yields of 94 to 100% in the runs we read [7, examples] | 81 g of EO in a 1 L vessel [7, para. 52 to 54]. Patent held by Sumitomo Seika; plant scale **OPEN** | Best variant |

**Why calcium in isopentane:** it is the only route with a source for commercial use and with plant data. The zinc route
has the clearer laboratory balance, so it is the fallback if isopentane data stay out of reach.

### Deployment evidence

**A named producer and site are confirmed for the product:** Specialty Products US, LLC, at Institute, West Virginia.

- A river conservation group reports a state air permit renewal for the company's polyethylene oxide unit [8]. It gives
  the location as Dunbar, which we take to mean the same Institute site (**ASSUMED**).
- The state regulator lists the company at Institute among the sites that emit EO [9, slide 7]. The brand owner's
  brochure lists Institute as a production site [4, p. 7].
- The company's safety sheet for POLYOX WSR 308 lists calcium salts below 1% [2, p. 2]. **This fits a calcium catalyst,
  but does not prove the recipe or the diluent used today.**

Capacity, current output and the diluent at Institute are **OPEN**.

### Plant runs

The patent lists runs with catalyst treated at two temperatures. **Runs 9 to 15, treated at 96 to 97 °C, gave solution
viscosities of 2,825 to 3,708 mPa·s**, inside the window of our grade. The hotter treatment gave 6,960 to 11,920 mPa·s,
which suits heavier grades [1, col. 9].

- **Catalyst yield:** 543 to 971 kg of polymer per kg, mean 727 (*calculated*).
- **Batch size:** 3.7 to 6.2 t, mean 4.8 t (*calculated* as yield times catalyst weight).
- **Is that yield per kg of calcium or per kg of whole catalyst?** The patent says "catalyst". We read it as calcium
  (**ASSUMED**), because the yields imply 0.10 to 0.18% calcium in the polymer and the table's calcium column spans the
  same range. The laboratory examples also use a calcium basis.

## Gate-to-gate boundary

| Group | Items |
| --- | --- |
| **Purchased** | EO, isopentane, calcium metal, ammonia, propylene oxide, acetonitrile, carbon dioxide, silica, antioxidant, nitrogen, steam, chilled and cooling water, electricity, packaging |
| **Inside** | Feed drying, catalyst preparation with ammonia recovery, batch polymerisation, CO₂ treatment, centrifuge, dryer, diluent recovery, blending, screening, packing, vent treatment |
| **Product** | Powder. There is no co-product |
| **Leaving streams** | Unrecovered EO and isopentane to vent treatment, ammonia losses, off-specification powder and dust, heavy residue from diluent recovery, reactor cleaning waste, nitrogen |
| **Outside** | EO production, making the resin into tablets, films or solutions, use and disposal |

## Process chain

1. **Prepare the catalyst.** Dissolve calcium in liquid ammonia near −33 °C, add propylene oxide and acetonitrile, then
   evaporate the ammonia [1, cols. 2, 3 and 5]. The solid ignites in air [1, col. 2].
2. **Polymerise** in stirred isopentane at 31 °C. EO is fed on demand and boiling diluent removes the heat
   [1, col. 5]. Plant reaction time is **OPEN**.
3. **Treat with CO₂** to limit breakdown of the polymer, and add silica [1, col. 5]. The order relative to drying is
   **OPEN**.
4. **Centrifuge and dry** [1, col. 5]. Keep the dryer well below the crystal melting range of 62 to 67 °C [3, p. 18].
5. **Recover** isopentane and unreacted EO from the liquid and the dryer gas, and return them (**ASSUMED** layout).
6. **Blend, screen and pack** under nitrogen (**ASSUMED**). The product should be kept from air, moisture and sunlight
   [2, p. 5].

## Screening balance

**Basis: 1,000 kg of powder.** All results are *calculated* from these inputs:

| Input | Value | Basis |
| --- | --- | --- |
| Polymer per kg of calcium | 727 kg | Mean of plant runs 9 to 15 [1, col. 9] |
| Modifiers | 0.6 mol propylene oxide and 0.4 mol acetonitrile per mol of calcium | [1, col. 5, Example 1] |
| EO conversion per batch | 98% | **ASSUMED** for this route. The zinc examples gave 94 to 100% [7] |
| Recovery of unreacted EO | 95% | **ASSUMED** |
| Isopentane in the reactor | 3 kg per kg of polymer | **ASSUMED**. The variants span about 0.2 to 4.2 [6, Example V; 7, para. 53] |
| Isopentane recovery | 99.5% | **ASSUMED** |
| Off-specification powder and dust | 1% of powder made | **ASSUMED** |
| Catalyst residue | Calcium, both modifiers and 1 mol of CO₂ per mol of calcium all stay in the powder | **ASSUMED** |

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| EO, net of recycle | 1,000.92 | **Powder to sale** | **1,000.00** |
| Calcium | 1.38 | Off-specification powder and dust | 10.10 |
| Propylene oxide | 1.20 | EO to vent treatment | 1.02 |
| Acetonitrile | 0.56 | Isopentane lost | 15.00 |
| CO₂ | 1.51 | | |
| Silica | 5.05 | | |
| Antioxidant | 0.51 | | |
| Isopentane make-up | 15.00 | | |
| **Total** | **1,026.13** | **Total** | **1,026.12** |

**The residual is 0.00 kg before rounding; the 0.01 kg shown is rounding.** The balance closes by construction, so this
checks the arithmetic, not the assumptions. Nitrogen, ammonia losses and moisture are left out.

- **Polymer:** 999.9 kg is made in the reactor, and 10.1 kg of finished powder is lost. Silica and catalyst residue make
  up the difference.
- **Residue check:** the calcium equals 0.19% CaO in the powder, below the 1.0% limit [3, p. 18].
- **Recycles:** 19.4 kg of EO and about 2,985 kg of isopentane return per tonne.
- **Ammonia:** at 50 mol per mol of calcium [1, Example 2], about 29 kg circulates per tonne. Its loss is **OPEN**.

### What moves the result

| Change | EO, kg/t | EO to vent, kg/t | Isopentane lost, kg/t |
| --- | ---: | ---: | ---: |
| Reference | 1,000.9 | 1.0 | 15.0 |
| EO conversion 94% | 1,003.1 | 3.2 | 15.0 |
| No recovery of unreacted EO | 1,020.3 | 20.4 | 15.0 |
| Isopentane recovery 98% | 1,000.9 | 1.0 | 60.0 |
| Isopentane recovery 99.9% | 1,000.9 | 1.0 | 3.0 |
| Off-specification powder 5% | 1,043.1 | 1.1 | 15.6 |

**EO use is well bounded, but isopentane loss is not.** EO to vent is the flow before treatment, not an emission to air.

## Energy

| Item | GJ/t | Basis |
| --- | ---: | --- |
| Heat of polymerisation, reference | 2.1 | 94 kJ/mol: 88 for liquid EO in ethoxylation, as recorded in [brief #1147](1147-polyether-polyols.md) from [10], plus 6.1 for crystallisation, from a heat of fusion of 33 cal/g [3, p. 18] |
| Same, without crystallisation | 2.0 | 88 kJ/mol |
| Same, high case | 2.6 | 140 kJ/mol for gaseous EO to solid polymer [11, Table 1.1], less 25.5 for evaporating EO [12] |
| Evaporating isopentane from the wet cake | 0.15 | 30% isopentane in the cake (**ASSUMED**) and 25.0 kJ/mol [12] |
| Evaporating all isopentane once | 1.0 | Upper case if the whole recycle is distilled |

- **Adding full crystallisation is ASSUMED.** Real powder is only partly crystalline, so 2.1 may be slightly high.
- **Cooling:** a mean batch of 4.8 t over 6 h (**ASSUMED** time) needs about 470 kW on average. Peak load is **OPEN**.
- **Cooling level:** at 31 °C the margin to cooling-tower water is small. We assume chilled water.
- **Steam, electricity and nitrogen use are OPEN.** The evaporation rows are heat demands only, without dryer gas heating,
  reflux or losses.

## Main hazards

**This list is not a hazard review.**

- **EO can burn or explode without air.** Its flammable range is 3 to 100% [13]. Breakdown of the vapour to methane and
  carbon monoxide releases about 132 kJ/mol, or 3.0 MJ/kg (*calculated* from [12]).
- **Runaway polymerisation.** Loss of cooling or a build-up of unreacted EO can release the reaction heat quickly. At 8%
  monomer, the reactor holds a large reserve of heat.
- **EO is toxic, and a potential occupational carcinogen** according to NIOSH [13]. The US workplace limit is 1 ppm over
  8 hours, with 5 ppm over 15 minutes [13].
- **Residual EO in the powder** can be released in drying, silos and packing. Its level is **OPEN**.
- **The catalyst ignites in air** [1, col. 2]. Isopentane is highly flammable and ammonia is toxic (general knowledge, not sourced here).
- **The powder can form explosive dust clouds** [2, p. 1]. It also becomes slippery when wet [2, p. 3].

## Library interfaces

Checked against `processes/`, `lci/mappings.yaml`, `lci/open/` and `chemicals/chemicals.yaml`.

| Flow | Library entry | Status |
| --- | --- | --- |
| EO | `ethylene-oxide-1` | Available, concept maturity, unreviewed. It carries almost all of the feed mass |
| Isopentane | Chemical record `isopentane` only | **Gap:** no producer, mapping or open activity. It is listed as uncovered in `lci/open/coverage/candidates.yaml` |
| Stand-in diluent | `n-hexane` mapping, open activity `n-hexane-from-btx-raffinate` | Available for the hexane variants, or as an **ASSUMED** proxy |
| Calcium metal | None found | **Gap** |
| Acetonitrile | `acrylonitrile-1`, as a co-product | Available, about 0.6 kg/t |
| Propylene oxide | `propylene-oxide-1` | Available |
| Ammonia | `ammonia` mapping | Available |
| CO₂ | `carbon-dioxide` mapping | Available |
| Silica | Open activity for precipitated silica; [brief #1236](1236-synthetic-amorphous-silica.md) | Partial: fumed silica is made differently |
| Antioxidant | `specialty-organic-additive` mapping | Generic average only, about 0.5 kg/t |
| Nitrogen | `nitrogen` mapping, supplied by `asu-1` | Available |
| Chilled and cooling water | `utility-chiller`, `utility-cooling-tower` | Available |
| Steam and electricity | `steam` and `electricity` mappings | Available |
| Waste powder and residue | `waste-incineration-1` | Candidate route, fit not checked |
| The product | No chemical record found under a polyethylene oxide name | **Gap** |

No existing process makes this polymer. [Brief #1147](1147-polyether-polyols.md) covers EO addition to polyols, but its
liquid work-up does not carry over.

## Recommendation

**Keep priority P3.** The chemistry is simple and the EO demand is well bounded, but the plant's energy use and diluent loss
are not known. A process entry today would mostly repeat the footprint of `ethylene-oxide-1`.

**Needed before a process entry:**

1. **The Institute air permit file:** diluent, equipment list, capacity, and EO and organic vapour emissions.
2. **Isopentane:** slurry concentration, recovery and losses, plus a supply dataset.
3. **Steam, electricity and nitrogen** per tonne, from a plant or an equipment calculation.
4. **Batch data:** reaction time, conversion, peak cooling load and catalyst induction time.
5. **Product specification:** molecular-weight range and distribution, with the test method, plus residual EO, moisture, stabiliser and silica for the 4,000,000 g/mol grade.
6. **Catalyst supply:** calcium metal data, ammonia recovery and the calcium basis of the plant yields.
7. **Heat of polymerisation** in a hydrocarbon slurry, to narrow the 2.0 to 2.6 GJ/t range.
8. **A hazard review** by qualified people.

## Source register

Facts are restated in our own words. No table, figure or passage is reproduced.

| No. | Source | Read | Reuse and limits |
| --- | --- | --- | --- |
| 1 | [US 4,267,309](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4267309) (1981), olefin oxide polymerisation catalysts | Cols. 1 to 10. Plant table checked on the page image | Patent; single facts only. Plant not named, data from the 1970s |
| 2 | Specialty Products US, LLC (2018), [safety data sheet, POLYOX WSR 308](https://www.chempoint.com/products/download?grade=5357&type=msds) | Composition, stability and regulatory sections | Company copyright; single facts only. A heavier sister grade, not WSR-301 |
| 3 | Dow (March 2002), [POLYOX Water-Soluble Resins brochure](https://cms.chempoint.com/ic/getattachment/784dc4c2-9358-4db9-a1c9-2588fbb0854e/attachment.aspx) | PDF pp. 3, 8, 9, 11, 15, 16, 18 | Company copyright; single facts only. Typical values, not a specification |
| 4 | DuPont, [POLYOX industrial brochure](https://cms.chempoint.com/ic/getattachment/813d5b2d-a040-4f3f-9745-50e421058833/attachment.aspx), undated | PDF pp. 2 to 7 | Company copyright; single facts only |
| 5 | [US 9,598,536](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9598536) (2017), high molecular weight epoxide polymers | Background and the polymer recovery passage | Patent; single facts only. Read by text recognition |
| 6 | [US 3,624,008](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3624008) (1971), catalyst and method for EO polymerisation | Cols. 1 to 8, on page images | Patent; single facts only. Example V's stated EO feed rate and time give more EO than the polymer made, so we take no conversion from it |
| 7 | [EP 3 127 935 B1](https://data.epo.org/publication-server/rest/v1.0/publication-dates/20200527/patents/EP3127935NWB1/document.html) (2020), alkylene oxide polymer production, Sumitomo Seika | Paras. 14 to 15 and 36 to 58, and the yields of further examples | Patent; single facts only. Laboratory scale |
| 8 | West Virginia Rivers Coalition (March 2024), [public hearing notice](https://wvrivers.org/2024/03/public-hearing/) | Whole page | Copyright of the group; fact only. An advocacy group, not the permit itself |
| 9 | West Virginia Department of Environmental Protection (30 September 2022), [ethylene oxide presentation](https://cleanairact.org/wp-content/uploads/2022/10/30_Egnor_APPCA-WV-ETO-Presentation-September-30-2022.pdf) | Slide 7 | No open licence seen; fact only |
| 10 | Zahnd and others (2026), [fatty alcohol ethoxylation in a flow calorimeter](https://doi.org/10.1021/acs.oprd.5c00362) | **Not reread here.** Value taken from brief #1147, which cites p. 9 | CC BY 4.0, as recorded in that brief. Measured on ethoxylation, not on this polymer |
| 11 | Duda and Kowalski, [chapter 1 of *Handbook of Ring-Opening Polymerization*](https://application.wiley-vch.de/books/sample/3527319530_c01.pdf), publisher's free sample | Table 1.1, EO row, and its phase notes | Copyright Wiley-VCH; one value only |
| 12 | NIST Chemistry WebBook: [EO](https://webbook.nist.gov/cgi/cbook.cgi?ID=C75218&Units=SI), [isopentane](https://webbook.nist.gov/cgi/cbook.cgi?ID=C78784&Units=SI&Mask=4), [CO](https://webbook.nist.gov/cgi/cbook.cgi?ID=C630080&Units=SI&Mask=1), [methane](https://webbook.nist.gov/cgi/cbook.cgi?ID=C74828&Units=SI&Mask=1) | Heats of formation and evaporation | NIST Standard Reference Data, copyright reserved; single values only |
| 13 | NIOSH, [Pocket Guide: ethylene oxide](https://www.cdc.gov/niosh/npg/npgd0275.html) | Whole entry | US Government work |

**Not reached, no value used:**

- **West Virginia permit R30-03900682 for the Institute unit** (application, fact sheet and response to comments). The
  state's document server timed out on every request. Search results suggest that these files describe the unit and its
  emissions, so they are the best lead for item 1.
- *Ethylene Oxide Polymers*, Kirk-Othmer Encyclopedia ([collection DOI](https://doi.org/10.1002/0471238961)), and
  [*Polyoxyalkylenes*, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.a21_579). Neither chapter was opened. The
  Ullmann notes in the issue only pointed to topics.
- A molecular-weight range or distribution for WSR-301. Two web searches on 2026-12-31 found only the nominal value.
- Plant capacities of Sumitomo Seika and Meisei Chemical Works, two Japanese suppliers. Our web searches found none.
