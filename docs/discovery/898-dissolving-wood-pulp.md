# Dissolving wood pulp by prehydrolysis kraft pulping

[Issue #898](https://github.com/ChemE-as-Code/process-library/issues/898) · [Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · Priority P3 · **Unreviewed discovery brief.** Maturity is not assessed and no process ID is reserved.

**Proposed reference case.** Eucalyptus roundwood is debarked, chipped, prehydrolysed,
kraft cooked, delignified with oxygen, bleached without chlorine compounds and dried to
viscose-grade dissolving pulp. This is cellulose as a traded product, and it is the feed
that `viscose-staple-1` and the library's cellulose-derivative briefs buy.

Numbers in brackets refer to the [source register](#source-register). Page numbers are
those printed on the page unless marked "PDF p.". **ASSUMED** marks our own choices,
**calculated** marks arithmetic on sourced values, and **OPEN** marks what we could not source.
ADt is an air-dry tonne: 900 kg dry pulp and 100 kg water [1, list of abbreviations].

## What is new here

| Existing entry | What it covers | Relation to this brief |
| --- | --- | --- |
| `kraft-pulp-1` | Bleached softwood paper pulp, 1000 ADt/d, with full chemical recovery | No prehydrolysis, and a paper grade. Its recovery, causticizing and power blocks can be reused with new flows |
| `pulp-dissolving` in `lci/open/pulp-paper.yaml` | Open estimate: 1.35 × `kraft-pulp-1`, a factor marked ASSUMED there | **To be replaced.** It implies 2.76 t dry wood per tonne (calculated from the 4.09 kg of chips at 50% moisture per kg in `kraft-pulp-1`). This brief finds 2.52 t |
| `viscose-staple-1` | Design brief that buys dissolving pulp | **First customer.** Its pulp assay is still open |
| Briefs [719](719-carboxymethylcellulose.md), [720](720-methylcellulose-ethers.md), [723](723-ethylcellulose.md), [1469](1469-cellulose-nitrate.md) | Carboxymethylcellulose, methylcellulose ethers, ethylcellulose, cellulose nitrate | Possible customers. None fixes a buyer's assay for wood pulp, so suitability is OPEN |
| Briefs [721](721-hydroxyethylcellulose.md), [722](722-hydroxypropylcellulose.md), [731](731-cellulose-acetate.md) | Hydroxyethylcellulose, hydroxypropylcellulose, cellulose acetate | Ask for 95%, 98% and 95% alpha-cellulose. The grade below guarantees only 94%, so **it does not qualify without further purification** |
| Issue #1132 | Named beside #898 as a pulp source in `viscose-staple-1/DESIGN.md` | Its scope must be settled so that the same mill is not modelled twice |

`coverage.yaml` lists kraft pulp but has no dissolving pulp entry. New in this brief are the
grade, the two-route comparison with mill scales, and a wood-to-pulp balance with a hardwood feed.

## Product, feed and outlet

| Item | Definition | Basis |
| --- | --- | --- |
| Product | Bleached hardwood dissolving pulp, viscose grade, in bales | Specification reported for a commercial prehydrolysis kraft pulp [1, Table 2, p. 13] |
| Alpha-cellulose | At least 94% | [1, Table 2]. The dry basis is **ASSUMED**; the table does not state it |
| Moisture | 10% of the mass as sold, i.e. 1 ADt | Accounting basis of [1]. The LD Celulose mill dries to about 8% [2, step 4] |
| Other limits that shape the design | Pentosans at most 3.6%, ash at most 0.1%, intrinsic viscosity 400–500 mL/g, brightness at least 90% ISO | [1, Table 2], which holds the full list |
| Feed | Eucalyptus roundwood with bark, a 50/50 mix of *E. grandis* and *E. urophylla*. Moisture 50%, 500 kg dry wood per m³ under bark, 10 vol% bark | [1, Table 12, p. 48] |
| Outlet | Baled pulp at the mill gate | **ASSUMED** gate |
| Functional unit | 1 ADt at the mill gate | **ASSUMED** |
| Capacity | 500,000 ADt/a over 350 days, 1,429 ADt/d | Study design basis [1, Table 13, p. 50], the same size as the LD Celulose project [3, p. 1] |

**Why this grade.** Powdered and microcrystalline cellulose are also saleable, but both start
from purchased pulp. The library has no process for that pulp, so it comes first.

## Routes compared

Both routes remove hemicellulose and lignin. Prehydrolysis kraft does it in two steps, with
steam or hot water before an alkaline cook. Acid sulfite does both in one acidic cook.

| | Prehydrolysis kraft | Acid sulfite |
| --- | --- | --- |
| **Demonstrated scale** | LD Celulose, Brazil. 500,000 t/a nominal, started up in April 2022 [4; 9, PDF p. 4]. The live company website gives 600,000 t/a [2, introduction and "Our Business"]; see the note below. The permit study describes prehydrolysis followed by a kraft cook in 14 batch digesters [5, pp. 33–34] | Sappi Saiccor, South Africa. Expansion to 890,000 t/a [6]. An acid magnesium bisulfite cook in batch digesters [7, pp. 51–52] |
| Status of that figure | Company and supplier statements of capacity; actual output **OPEN** | Company statement of capacity; actual output **OPEN** |
| Alpha-cellulose | 94–96% in general [1, p. 3] | 90–92% in general [1, p. 3]; above 91% at Lenzing, Austria, from beech [8, p. 372] |
| Dry wood per ADt | 2.52 t at the gate, without bark (calculated from [1], below) | About 2.6 t for viscose pulp in one mill [8, p. 391] |
| Dry pulp per dry wood | 35.7% [1, App. IV] | 34.6% (calculated, 0.9 / 2.6) |
| Process heat and power per ADt | 19.0 GJ [1, p. 58] and 888 kWh [1, App. X], design study | 16.5 GJ and 900 kWh, viscose and chemical grades, dried [8, Table 4.6, p. 393] |
| Wood species | Broad | Narrower; some softwoods and tannin-rich woods cook badly [1, pp. 6–7] |
| Chemical recovery | Recovery boiler, causticizing and lime kiln return sodium and sulfur | With a magnesium base, burning the spent liquor returns the chemicals to new cooking liquor [7, p. 52] |
| Hemicellulose outlet | Prehydrolysate, difficult to use because of sticky lignin and, in steam processes, neutralisation [1, p. 43] | Acetic acid and furfural are sold from the condensates at one mill [8, p. 372] |

**LD Celulose capacity.** The company's own figures disagree. Its English web page stated
500,000 t/a in an [archived copy of 13 June 2024](https://web.archive.org/web/20240613004117/https://ldcelulose.com.br/en/about-us),
and the live page read on 2026-12-29 states 600,000 t/a [2]. The 2025 green bond report states
a nominal 500,000 t/a [9, PDF p. 4]. No source found explains the increase, so this brief uses
500,000 t/a and leaves the higher figure **OPEN**.

**Selected: prehydrolysis kraft**, for four reasons:

1. It is demonstrated in a 500,000 t/a mill with eucalyptus, the feed chosen here.
2. Its usual purity covers the 94% specification. The sulfite figures found do not.
3. An open study gives a complete mill balance. No equally complete open balance was found for sulfite.
4. `kraft-pulp-1` already contains the recovery cycle.

Scale is not a reason: the largest single mill found uses acid sulfite. Global shares of the
two routes are **OPEN**; [1, p. 24] only says that the kraft share is growing.

**Wood use does not separate the routes.** The two figures differ by about 3%, and the
sulfite source does not say whether its wood is counted at the gate or at the digester.

## Boundary and main steps

```text
roundwood -> debark, chip, screen -> prehydrolysis -> kraft cook -> wash, screen
                 |                        |              |  ^            |
              bark, fines            prehydrolysate      |  |            v
                 |                        |              |  |     O2 delignification
                 v                        v              v  |            |
            biomass boiler          evaporation <- black liquor          v
                 |                        |                 |     bleaching A-Z-P -> effluent
                 v                        v                 |            |
              turbines <- steam - recovery boiler           |            v
                 |                        |                 |     sheet dryer, bales
                 v                        v                 |            |
          surplus power       causticizing, lime kiln - white liquor     v
                                                                   dissolving pulp
```

1. **Wood.** Debark, chip and screen. Bark and fines go to the biomass boiler.
2. **Prehydrolysis.** Steam or hot water at 140–170 °C releases acids from the wood, which dissolve hemicellulose [1, pp. 26–27].
3. **Kraft cook.** Effective alkali is 26% on dry wood as NaOH, sulfidity 30% and the kappa number after cooking 10.5 [1, App. III].
4. **Oxygen delignification** to kappa 2.5 [1, App. III].
5. **Bleaching** in three stages: acid, ozone, peroxide (A-Z-P). The LD Celulose mill uses the same sequence [2; 5, p. 34].
6. **Drying**, cutting and baling.
7. **Recovery.** Evaporate to 80% solids, burn, dissolve the smelt, causticize and reburn the lime [1, App. III–IV].

**Inside:** these steps, on-site oxygen and ozone, both boilers, turbines, water and effluent treatment.
**Outside:** forestry, transport, purchased chemicals and kiln fuel, and fibre making.

**A difference to settle.** The balance in [1] assumes *continuous water* prehydrolysis. The
permit study for the LD Celulose mill describes *batch steam* prehydrolysis [5, pp. 33–34]. We use [1] for the flows
and LD Celulose as proof of scale; it is not proof of this exact cooking system.

### Co-products and wastes

| Stream | Treatment in the first model |
| --- | --- |
| Surplus electricity | Co-product, 770 kWh/ADt [1, App. X]. Allocation should follow `kraft-pulp-1` D-014 or say why not |
| Bark, chip fines, knots | Burnt on site. No co-product |
| Prehydrolysate | Evaporated and burnt with the black liquor, as in [1, p. 49]. Furfural, xylose or acetic acid would be a separate variant |
| Dregs, grits, lime mud, ash, sludges | Waste. The permit study lists volumes that add up to 109,600 m³/a, or 0.20 m³ per tonne (calculated from [5, Table 11, p. 74]). Its own printed total is 102,400 m³/a. Dry masses are **OPEN** |
| Effluent | 24 m³/ADt from an intake of 27 m³/ADt [1, p. 70]. The LD Celulose review gives an intake of 32 m³/ADt [3, p. 13] |
| Stack gases | Mostly biogenic CO₂ from liquor and bark, plus CO₂ from the kiln fuel. Sulfur compounds, NOx and dust are **OPEN** |

### Chemical recovery

Recovery stays inside the boundary, so white liquor is an internal loop and only make-up
crosses the gate. The loop is large: 949 kg of white liquor solids per ADt go to the cook
[1, App. IV]. Purchased sodium is small by comparison. The black liquor and prehydrolysate
get no credit as fuels, because their heat already appears as steam and power.

## Screening mass balance per air-dry tonne

**Basis:** 1 ADt with 900 kg dry pulp. All masses are dry. The yields and losses are the inputs
of Case 2 in [1, App. III, PDF p. 104]. Everything else is calculated, working back from the product.

| Step | Loss or yield [1] | Arithmetic | Dry mass in, kg |
| --- | --- | --- | ---: |
| Dryer and cleaning | 0.2% reject | 900 / 0.998 | 901.8 |
| Bleaching | 1.5% loss | 901.8 / 0.985 | 915.5 |
| Oxygen delignification | 2.0% loss | 915.5 / 0.980 | 934.2 |
| Screening | 0.5% reject | 934.2 / 0.995 | 938.9 |
| Knot removal | 0.7% knots | 938.9 / 0.993 | 945.5 |
| Prehydrolysis and cook | 39.0% yield | 945.5 / 0.390 | 2,424.4 chips |
| Chips without bark | 0.5% bark in chips | 2,424.4 × 0.995 | 2,412.3 wood |
| Wood handling | 4.4% loss | 2,412.3 / 0.956 | 2,523.4 wood |

The roundwood is 2,523.4 / 500 = 5.05 m³ under bark, or 5.05 / 0.90 = 5.61 m³ over bark.
The bark is (5.61 − 5.05) × 320 kg/m³ = 179.4 kg.

| Dry wood substance | In, kg | Out, kg |
| --- | ---: | ---: |
| Wood under bark | 2,523.4 | |
| Bark | 179.4 | |
| Pulp | | 900.0 |
| Dissolved in prehydrolysis and cook | | 1,478.9 |
| Dissolved in oxygen delignification | | 18.7 |
| Lost to bleaching effluent | | 13.7 |
| Knots, screen and cleaner rejects | | 13.1 |
| Wood fines and yard losses | | 111.0 |
| Bark to the boiler | | 167.3 |
| **Total** | **2,702.8** | **2,702.8** |

**Closure residual: 0.0 kg, by construction**, since each loss is a difference. It checks the
arithmetic only. Water, bleaching chemicals and the inorganic loop are not in this table.

### Checks against separate figures

| Check | This balance | Source | Difference |
| --- | ---: | ---: | ---: |
| Dry chips to the digester, kg/ADt | 2,424.4 | 2,424 [1, App. IV] | 0.0% |
| Pulp yield on wood at the gate | 35.7% | 35.7% [1, App. IV] | None at this precision |
| Roundwood over bark, m³/ADt | 5.61 | 5.60 [1, App. IV] | 0.1% |
| The same against the LD Celulose review | 5.61 | 5.8, from 2.9 million m³ for 500,000 t [3, p. 1] | −3% |
| The same against the 2018 permit study | 5.61 | 6.5 [5, p. 28] | −14% |
| Weak black liquor solids, kg/ADt | 2,448.6 | 2,442 [1, App. IV] | **+6.6 kg, 0.3%** |

The first three rows repeat the source's own model, so they test our reading of it and not the
process. Neither LD Celulose source says whether bark is included in its volume.

**Black liquor solids.** Dissolved wood 1,478.9 + 18.7, white liquor solids to the cook 949 and
to the oxygen stage 39, together 2,485.6 kg. Subtract the losses in [1, App. III]: washing
4 + 6, spills in the pulping area 8 and volatiles 19. That leaves 2,448.6 kg. The source also
lists reaction water of 1.1% on wood. Subtracting it as well (26.7 kg) turns the residual into
−20.1 kg, or −0.8%. The source does not show which terms it uses, so the residual stays unexplained.

**Cellulose retained.** The specification needs at least 900 × 0.94 = 846 kg of alpha-cellulose.
Hardwood holds 43–47% cellulose [1, Table 1, p. 4], so the chips bring 1,037–1,134 kg. Between
75% and 82% of it must survive. This is plausible but approximate, because alpha-cellulose
is defined by its resistance to alkali and is not the same as cellulose.

### Purchased chemicals and energy

Case 2 values are average daily flows divided by 1,429 ADt/d. LD Celulose values are permit
estimates divided by 540,000 t/a, the capacity assumed at that time [5, Table 3, p. 29].

| kg per tonne of pulp | Case 2 of [1] | LD Celulose permit [5] |
| --- | ---: | ---: |
| Sodium hydroxide | 25.5 (Table 15) | 20.9 |
| Sodium sulfate | 14.7 (App. IV) | 24.1 |
| Sulfuric acid | 19.8 (Table 15) | 17.0 |
| Hydrogen peroxide | 8.0 (Table 15) | 7.0 |
| Magnesium sulfate | 3.0 (Table 15) | 3.3 |
| Burnt lime | 9.8 (App. IV) | 10.0 |
| Oxygen, made on site | 30.8 (App. IV) | 69.3 |
| Ozone, made on site | 5.0 (App. IV) | 5.0 |
| Sulfur dioxide | Not listed | 2.0 |

- **Agreement.** Ozone, lime and magnesium sulfate agree within about 10%. Sodium sulfate and oxygen do not, and either could change the inventory.
- **Gaps in [1].** Its caustic total of 36.4 t/d is 4.1 t/d more than the two uses it lists (14.3 for bleaching, 18 for make-up). Its acid total of 28.3 t/d is 6.2 t/d more than the 22.1 for bleaching. Sodium sulfate make-up, 21 t/d, is missing from its table of purchased chemicals.
- **Sodium and sulfur make-up.** Case 2 adds 12.0 kg Na and 3.3 kg S per ADt to the liquor loop (calculated from 18 t/d NaOH and 21 t/d Na₂SO₄). No purge that balances them is given, so this loop is **OPEN**.
- **Electricity.** Case 2 makes 1,658, uses 888 and sells 770 kWh/ADt [1, App. X]. The LD Celulose review expects use of 1,100 kWh/ADt and sales of 675,000 MWh/a [3, p. 13], or 1,350 kWh per tonne (calculated). The co-product is therefore uncertain by almost a factor of two.
- **Steam.** 19.0 GJ/ADt, of which evaporation takes 7.3 [1, p. 58]. It all comes from the two boilers.
- **Kiln fuel.** Not given in [1]. LD Celulose expects about 100,000 Nm³/d of natural gas [3, p. 13], or 70 Nm³ per tonne (calculated: 100,000 × 352 / 500,000). The 352 production days a year come from the permit study [5, section 5.6, p. 28]. Applying them to the 500,000 t/a project is **ASSUMED**, because that study was written for 540,000 t/a. The review also gives 90,000 t/a of CO₂ for this gas. Pure methane would give only about 72,000 t in 365 days (calculated), so the two figures do not agree.

**Biogenic carbon, upper bound.** With **ASSUMED** 50% carbon in dry wood and bark, 1,351 kg C
enters per ADt. The pulp keeps 400 kg, counted as pure cellulose. If all the rest were burnt it would
give 3.5 t of biogenic CO₂. The real value is lower, because some carbon leaves in effluent and sludge.

## Links to library processes

| Need | Supplier in the library |
| --- | --- |
| Sodium hydroxide | `chlor-alkali-1` |
| Hydrogen peroxide | `hydrogen-peroxide-1` |
| Sulfuric acid | `sulfuric-acid-1` |
| Burnt lime | `lime-1` |
| Oxygen | On site here, by vacuum swing adsorption. `asu-1` is an alternative |
| Wood | Open activity `wood-roundwood-industrial` in `lci/open/wood-products.yaml`. Its species, moisture and bark basis need checking |
| Magnesium sulfate, sodium sulfate, kiln fuel, ozone | No process folder identified here |
| Chlorine dioxide | Not needed for A-Z-P. `chlorine-dioxide-1` serves a chlorine dioxide bleaching variant |

Main customer: `viscose-staple-1`. Brief [812](812-vanillin.md) needs lignosulfonate liquor, which
only the sulfite route supplies. This process cannot feed it.

## Open questions

**Before a Tier 1 dataset**

1. Agree the grade and whether 10% or 8% moisture is the sold basis.
2. Settle the scope split with #1132.
3. Resolve sodium sulfate, oxygen and surplus electricity, where the two sources disagree.
4. Find kiln fuel per tonne from a source that reconciles with its own CO₂ figure.
5. Find measured emissions to air and water for a prehydrolysis kraft mill, and dry masses of the solid wastes.
6. Choose the wood dataset and decide how to treat land use and biogenic carbon.
7. Choose the allocation for surplus electricity and test it. The credit is large.

**Before a Tier 2 flowsheet**

1. Choose between continuous water and batch steam prehydrolysis. The choice sets the evaporation load.
2. Obtain a component balance (cellulose, xylan, lignin, acetyl groups, extractives, ash) over prehydrolysis and cook for the chosen wood. Only total yields are used here.
3. Close sodium, sulfur, calcium and the non-process elements, including the purge.
4. Obtain the heating value and composition of the mixed black liquor. [1, p. 52] uses 13.2 MJ/kg dry solids from mill practice.
5. Extend the lumped wood components of `kraft-pulp-1` with xylan and acetic acid. No property package in the library covers these liquors.
6. Assess hazards. **Not assessed here:** ozone and oxygen with combustible fibre, peroxide, sulfur gases, smelt and water contact, acid corrosion in the prehydrolysis vessel, and pulp dust.

**Next deliverable:** a block flow diagram with a component balance over prehydrolysis, cook and
recovery, checked against the dry chips and black liquor solids above.

## Source register

All sources were opened on 2026-12-29. Only facts and numbers were taken from them; no text,
table or figure was copied.

1. E. Kärkkäinen, [Industrial production of different prehydrolysis kraft dissolving pulp grades](https://aaltodoc.aalto.fi/server/api/core/bitstreams/d66a866f-2c12-491e-bd31-106d83a8f45c/content), master's thesis, Aalto University, 2021. A design study of hypothetical mills, not plant data. Case 2: main text pp. 57–58, Table 15 on p. 53, App. III–IV on PDF pp. 104–105 (read as images), App. X on PDF pp. 112–113. Free to read; no reuse licence was found in the repository record, so treated as all rights reserved.
2. LD Celulose, [About us](https://ldcelulose.com.br/en/about-us), English page. Capacity: introduction ("LD Celulose, sustainable from the start") and "Our Business", field "Tons per Year". Bleaching sequence and moisture: "Production Cycle", steps 3 and 4. Company statement on a page that can change without notice. Free to read, no reuse licence seen.
3. IDB Invest, [Environmental and Social Review Summary, LD Celulose](https://idbinvest.org/sites/default/files/2020-03/LD%20Celulose%20S.A.%20-%20Environmental%20and%20Social%20Review%20Summary%20-%202020-03-06.pdf), 6 March 2020, pp. 1 and 12–13. Forecasts before construction. Public disclosure, no reuse licence seen.
4. Valmet, [LD Celulose's new mill meets the needs for sustainable dissolving pulp](https://www.valmet.com/insights/articles/pulp/ld-celuloses-new-mill-meets-the-needs-for-sustainable-dissolving-pulp/), 24 May 2023. Statement of an equipment supplier. Free to read, no reuse licence seen.
5. Pöyry for LD Celulose, [Environmental Impact Study, Volume I, Project Characterization](https://idbinvest.org/sites/default/files/2020-03/VOLUME%20I%20PROJECT%20CHARACTERIZATION_EN.pdf), 2018. Pages 28–30, 33–41 and 73–78 read. Permit estimates for 540,000 t/a. Public disclosure, no reuse licence seen.
6. Sappi, [Saiccor Mill expansion and upgrade](https://www.sappi.com/sappi-saiccor-expansion-and-upgrade), read in an Internet Archive copy. Company statement. No reuse licence seen.
7. WSP for Sappi Southern Africa, [Proposed Furfural Plant, Sappi Saiccor Mill, draft basic assessment report](https://www.wsp.com/-/media/service/south-africa/2023-documents/sappi-saiccor-furfural-plant/41102061_30102023_sappi-saiccor-furfural-plant_dbar_final.pdf), October 2023, sections 3.3–3.4, pp. 51–53. Public consultation document, no reuse licence seen.
8. M. Suhr et al., [Best Available Techniques Reference Document for the Production of Pulp, Paper and Board](https://doi.org/10.2791/370629), EUR 27235 EN, 2015, sections 4.1.1.3 and 4.2.2.1–4.2.2.3, pp. 372 and 391–393. Read in an Internet Archive copy. Reuse allowed with acknowledgement under [Decision 2011/833/EU](https://eur-lex.europa.eu/eli/dec/2011/833/oj), except for third-party material.
9. LD Celulose, [Green Bonds Report 2025](https://ldcelulose.com.br/fileadmin/user_upload/gb_ld_celulose_eng_spreads.pdf), PDF p. 4, company profile. Company statement. Free to read, no reuse licence seen.

Library records used, at the time of writing: `coverage.yaml`, `lci/open/pulp-paper.yaml`,
`lci/open/wood-products.yaml`, `processes/kraft-pulp-1`, `processes/viscose-staple-1` and the
briefs named above (data CC BY 4.0).

The [Ullmann](https://doi.org/10.1002/14356007.a05_375.pub2) and Kirk-Othmer chapters named in
#898 are scope pointers only. They were not opened, and no value here comes from them.
