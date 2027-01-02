---
stage: design-brief/v1
issue: 1105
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
    document: 1105-aluminium-fluoride-cryolite.md
    issue: 1105
    author: claude
  sha256: ba58777b1dfd390b5c339a81d9e53379468c85f00a581f7c4b0df79f59ed8491
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Recommendation takes 25,000-30,000 t/a (ASSUMED) so that one library HF plant can feed
          it; the balance is per tonne of commercial product and rests on 58,970 t made in 2006.
      feeds:
        state: present
        evidence: 'Material balance: 997.8 kg of aluminium hydroxide and 672.0 kg of HF per tonne of product,
          with 1.17 GJ of dryer fuel, 131 kWh and 3.40 m³ of process, cooling and service water.'
      product_grade_state:
        state: present
        evidence: 'Product section: 1 t of high-density aluminium fluoride at 91% AlF3 at the packing
          station, bulk density 1.4-1.5 g/cm³, ignition loss 0.5%; the low-density wet grade is set beside
          it.'
      route:
        state: present
        evidence: Routes table makes route A, HF gas straight from the kiln onto aluminium hydroxide in
          a fluidised bed, the reference; condensed HF, the fluorosilicic acid route and cryolite are
          alternatives.
      boundary:
        state: present
        evidence: Boundary table puts drying, fluorination, cooling, dust and acid recovery, scrubbing
          and effluent fluoride removal inside; HF, sulfuric acid and hydroxide making are linked upstream,
          the smelter outside.
      assumptions:
        state: present
        evidence: 'Marked ASSUMED: the 7.86% product remainder is alumina, hydroxide tonnage excludes
          free moisture, effluent runs 8,760 h/a, alumina is corundum in the heat estimate, and the 25,000-30,000
          t/a size.'
      comparison:
        state: present
        evidence: The library estimate gives 0.929 kg hydroxide, 0.715 kg HF, 2.0 MJ and 0.2 kWh per kg
          AlF3 against 1.097, 0.738, 1.29 and 0.144 from the 2006 plant record; the EU reference document's
          plant is a second comparison.
      target:
        state: present
        evidence: 'Recommendation: build the AlF3 unit as its own linked process, starting from the 2006
          balance and showing dryer fuel as a range; the wet route is compared second.'
    consistency:
      confirmed: false
      evidence: 'The arithmetic holds: recomputed feeds, 1,669.8 in and 1,645.7 kg out, residuals of 1.9%
        aluminium and 0.8% fluorine, 96.8% HF uptake, all energy and CO2 rows, 217 and 92.5 kJ/mol, lime
        and sludge, the wet-route theory figures, cryolite closures (1.1% aluminium, 26% excess fluorine)
        and the library links. The mismatch is in scope: route A with raw kiln gas is the reference, but
        the recommended unit is linked to hydrogen-fluoride-1, which the brief itself says makes condensed
        HF and so gives route B. The balance, yield and energy are then those of a different route.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] to [3] feeds, output, capacities, fuel, power, product analyses, effluent
        loads and the misprinted chart; [4] two-bed yield of about 95%, 430-620 °C and the 400 °C start;
        [5] cryolite market; [6] over 100,000 t/a and the 2022 changes; [7] route shares, 94-98% yield,
        consumption, emission and wet-route figures; [8] to [12] capacities, announced cut, product data
        and the 1973 founding; [13] enthalpies, recalculated with the package, whose cited link fails
        (HTTP 404); [15] gibbsite. Not read: [14], the CO2 factor, whose page returned empty, and [16],
        the US effluent limits, excluded by robots.txt.'
    open:
    - 'Route and HF supply disagree: the reference is raw kiln gas, while the recommended unit takes condensed
      HF from hydrogen-fluoride-1, which the brief calls route B. Needed: choose one, either an integrated
      kiln for route A or route B with HF evaporation and a stated yield adjustment to the 2006 balance.'
    - 'Two sources could not be read: [14] carries the 77.4 kg CO2/GJ factor behind every fuel CO2 figure
      (the page returned no content), and [16] the US limits of 0.63 and 1.3 kg F per tonne (robots.txt
      excludes the page). Needed: a reading of both passages.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Amount and destination of the recovered weak acid once cryolite is left out, which the brief requires
      before promotion beyond concept.
    - Operating record of the two-bed reactor, dryer fuel with heat recovery, and lime, caustic and sludge
      for this unit alone.
    - A library producer for the aluminium hydroxide feed, and the HF hazard study.
---
# Aluminium fluoride by the dry fluorspar route, with synthetic cryolite as a variant

**Unreviewed discovery brief** for [#1105](https://github.com/ChemE-as-Code/process-library/issues/1105), tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. No process ID is reserved.
Calculation maturity and review: not assessed.

**Proposal: model high-density aluminium fluoride (AlF₃), made from hydrogen fluoride gas and aluminium hydroxide in a
fluidised bed.** Synthetic cryolite is a variant, not the reference. The Fluorsid plant near Cagliari, Italy, filed a
full production record for 2006 with its environmental permit application. It gives feeds, fuel, power, output and
effluent for both products.

In that record, one tonne of commercial AlF₃ takes **998 kg of aluminium hydroxide and 672 kg of HF**. The balance
closes to 1.4% on mass, 1.9% on aluminium and 0.8% on fluorine (*calculated* below).

**The main finding is about energy.** The reactor needs no fuel once it runs. Fuel goes to drying the hydroxide
(1.17 GJ/t) and, much more, to the HF kiln upstream (4.0 GJ/t).

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric.

## What this brief adds

| Existing item | What it holds | What is new here |
| --- | --- | --- |
| Screening activity `aluminium-fluoride-dry-process` in `lci/open/` | Stoichiometry plus ASSUMED heat and power | A plant record to test it against; see [the comparison](#comparison-with-the-library-estimate) |
| [Brief for #1003](1003-fluorine-compounds.md) | Sodium fluorosilicate; leaves AlF₃ to this issue | The AlF₃ route, and a second use for by-product fluorosilicic acid |
| [Brief for #841](841-aluminium-alloys.md), [brief for #842](842-polyaluminium-chloride.md) | Only point to this issue | – |
| `aluminium-1` | Buys 21.5 kg AlF₃ per tonne of aluminium and reports it as a gap (DESIGN.md, D-003) | A candidate supplier |

## Product and functional unit

**Functional unit: 1 t of commercial high-density aluminium fluoride (CAS 7784-18-1) with 91% AlF₃, at the packing
station.** It contains 910 kg of AlF₃. Divide by 0.91 for a tonne of pure AlF₃.

| Property | High density, dry route | Low density, wet route |
| --- | --- | --- |
| AlF₃ content | At least 90%, typically 91% [3, p. 19]; typically 90–91% in a 2023 paper [10, p. 1566] | 97.5% [10, p. 1566] |
| Bulk density | 1.4 g/cm³ [3, p. 19]; 1.5 g/cm³ [10, p. 1566] | 0.8 g/cm³ [10, p. 1566] |
| Loss on ignition, typical | 0.5% [3, p. 19] | 0.6% [10, p. 1566] |

The EU reference document (BREF) gives similar densities, 1.4–1.6 and 0.7–0.8 kg/L, and says smelters with point
feeders prefer the dense product [7, p. 343]. A low-density producer reports that both flow equally well
[10, pp. 1567–1570].

## Routes and demonstrated scale

| Route | Reaction | Demonstrated scale |
| --- | --- | --- |
| **A. Dry, HF gas straight from the kiln (reference)** | Al(OH)₃ + 3 HF → AlF₃ + 3 H₂O | **Commercial, with a plant record.** About 65% of world AlF₃ in the BREF [7, p. 344]. Fluorsid made 58,970 t in 2006 [2, p. 27] |
| B. Dry, HF condensed and evaporated first | As A | **Commercial.** About 18% of world output [7, p. 344]. Fluorsid proposed this change to raise its yield [6, p. 9] |
| C. Wet, from fluorosilicic acid | H₂SiF₆ + 2 Al(OH)₃ → 2 AlF₃ + SiO₂ + 4 H₂O | **Commercial.** About 17% of world output [7, p. 345]; a 2023 paper gives 13% [10, p. 1566]. Alufluor, Helsingborg, Sweden, was founded in 1973 [11]. Its capacity is **OPEN** |

**Route A is the reference** because it is what the issue asks for, it leads in scale, and it has the only complete
plant record we found. Route C matters for the library, since `phosphoric-acid-1` gives away its fluorosilicic acid.
It is the first alternative to compare.

World capacity was put at 630,000 t/a in 2003 [7, p. 343]. A present figure is **OPEN**.

## Reference plant and today's status

**Fluorsid S.p.A., Macchiareddu (Assemini), Cagliari, Italy.**

| Date | State |
| --- | --- |
| 2007 | 70,000 t/a AlF₃ in three single-bed reactors, 30,000 t/a cryolite, 65,000 t/a HF [2, pp. 19, 24 and 28] |
| 2008 and 2013 | Two more lines with double-bed reactors [8b] |
| 2022 | More than 100,000 t/a of AlF₃ and cryolite together. A project includes closing the cryolite unit [6, p. 5] |
| May 2026 | Unions say lines 1–3 will stop from mid-June, and output will fall from 100,000 to 40,000 t/a [9a]. The company confirms a partial stop without giving figures [9b] |

**Present capacity is OPEN.** We found no report that the stop took place. The company's product page does not help: it
states about 45,000 t/a in the text and "150k+" beside it [8a].

The second European plant on this route is Noralf in Odda, Norway, with 40,000 t/a on its own website [12]. The BREF
takes its dry-route figures mainly from a Norwegian plant that it does not name [7, p. 347].

## Process outline

1. **Dry and activate the hydroxide.** It arrives with 3–8% free moisture. Hot gas from an oil burner takes out the
   moisture and part of the bound water in a flash dryer. The Al₂O₃ content rises from 65.4% to 70–72% [2, pp. 24–25].
2. **Make HF.** Dried fluorspar and sulfuric acid react in a rotary kiln heated from outside. The gas leaves at
   110–160 °C and goes straight to the reactor [2, pp. 19–20].
3. **Fluorinate.** A single fluidised bed settles at about 550 °C [2, p. 25]. The newer two-bed design runs at
   430–620 °C, and its upper bed activates the hydroxide with reaction heat [4, pp. 10–11]. LPG is burnt only at
   start-up [4, p. 15].
4. **Cool and convey** the product to the silo [2, p. 25].
5. **Clean the off-gas.** Cyclones return dust. A quench and two columns recover HF as 10–25% acid, a third column
   removes the rest, and a caustic column polishes the gas [2, pp. 25–26].

**The recovered acid needs a user.** In 2006 it went to cryolite [2, p. 26]. If the cryolite unit closes, that outlet
goes too. The 2022 project counts on condensed HF to avoid the recovered acid altogether [6, p. 9].

## Boundary

| Zone | Content |
| --- | --- |
| **In** | Hydrogen fluoride, moist aluminium hydroxide, dryer fuel, electricity, water, caustic soda, lime |
| **Process** | Drying and activation, fluorination, cooling, dust recovery, acid recovery, scrubbing, fluoride removal from the effluent |
| **Out** | AlF₃ product; weak HF acid; calcium fluoride sludge; treated water; stack gas |
| **Upstream, linked** | Fluorspar and HF (`hydrogen-fluoride-1`), sulfuric acid, Bayer hydroxide |
| **Outside** | The smelter and its fluoride recovery (`aluminium-1`) |

**Where the HF comes from.** Fluorsid makes it on site and uses it as raw kiln gas. `hydrogen-fluoride-1` makes
condensed, distilled HF, about 18,400 t/a. Linking to it gives route B, not route A. At 672 kg/t that plant would
supply about 27,400 t/a of AlF₃ (*calculated*), a commercial size. It carries purification and refrigeration that route
A does not need.

`aluminium-1` makes 154,000 t/a of metal and would take about 3,300 t/a of AlF₃ (*calculated*: 154,000 × 21.5 / 1,000).

## Material balance per tonne of product

**Basis.** Plant totals for 2006: 58,843 t of hydroxide (99.4% Al(OH)₃ [1, p. 3]) and 39,625 t of HF for 58,970 t of
product [2, p. 27]. Product composition is the typical analysis [3, p. 19]: 91% AlF₃, 0.55% water and ignition loss,
0.59% other listed impurities. The remaining 7.86% is **ASSUMED** to be Al₂O₃. Molar masses are from [13].

| Stream | In, kg | Out, kg |
| --- | ---: | ---: |
| Aluminium hydroxide, free moisture excluded (ASSUMED) | 997.8 | |
| Hydrogen fluoride | 672.0 | |
| Product | | 1,000.0 |
| Water vapour from reaction and hydrate, *calculated* | | 621.8 |
| HF in the raw effluent [1, p. 38] | | 16.0 |
| Al(OH)₃ in the raw effluent [1, p. 38] | | 7.9 |
| **Total** | **1,669.8** | **1,645.7** |
| **Residual, in − out** | | **24.1 (1.4%)** |

- **Water.** The fluorination forms 292.8 kg and the hydroxide releases 334.5 kg. The product keeps 5.5 kg. This stream
  follows from the product analysis; it is not measured.
- **Effluent.** The record gives 108 kg/h of HF and 53 kg/h of Al(OH)₃. We use 8,760 h/a, because the reported daily
  flow times 365 (989,880 m³) matches the reported yearly discharge of 992,620 m³ [1, p. 35; 3, p. 46].
- **Free moisture** adds 31–87 kg of water per tonne of dry hydroxide to the dryer (*calculated* from 3–8%).

| Element, kmol per t | In | Product | Raw effluent | Residual |
| --- | ---: | ---: | ---: | ---: |
| Aluminium | 12.716 | 12.378 | 0.101 | 0.237 (1.9%) |
| Fluorine | 33.587 | 32.509 | 0.802 | 0.276 (0.8%) |

**The residual is open.** The fluorine gap equals 5.5 kg of HF per tonne. Recovered acid sent to cryolite belongs in it,
but its amount is not reported.

### Checks

| Check | Result |
| --- | --- |
| HF uptake | 32.509 / 33.587 = **96.8%** of the HF ends in the product. The BREF gives 94–98% [7, p. 345] and Fluorsid expects about 95% from its two-bed reactor [4, p. 10] |
| Is the HF tonnage pure HF? | The form lists the gas at 95% HF [1, p. 2]. If the tonnage were gross gas, uptake would be 101.9%. We therefore read it as contained HF |
| Product at the guaranteed 90% AlF₃ | Uptake 95.7%; residuals 1.3% for aluminium and 1.9% for fluorine |
| Earlier years | Hydroxide use is steady at 0.995–0.998 t/t for 2003–2006. HF use was 0.652–0.653 t/t in 2003–2005 against 0.672 in 2006 [3, p. 36, totals]. The lower figures would mean more than 99.5% uptake, above the BREF range. We therefore use 2006 |
| BREF feed figure | 1.03 t of hydroxide per tonne [7, p. 347], 3% above the plant |

A chart in the same report prints 29,625 t of HF for 2006 [3, p. 38]. The tables in three documents give 39,625 t, so
the chart is misprinted.

## Energy

| Stage, per tonne of AlF₃ product | Fuel, GJ | CO₂ from fuel, kg | Electricity, kWh |
| --- | ---: | ---: | ---: |
| AlF₃ unit: drying and activation, reactor, scrubbing | 1.17 | 91 | 131 |
| HF kiln, for 672 kg of HF | 4.02 | 311 | 96 |
| Fluorspar drying, for 1.49 t of spar | 0.78 | 60 | 21 |
| **Fluorspar to AlF₃** | **5.97** | **462** | **248** |
| BREF, Norwegian plant [7, p. 347] | 4.5 | 410 | 165 |

All values are *calculated* from 2006 totals: fuel [1, p. 18], power [1, p. 16], output [2, pp. 22 and 27; 3, p. 36].
The emission factor for residual fuel oil is 77.4 kg CO₂/GJ [14]. The BREF row is reported. Its fuel figure covers the
HF section, and its AlF₃ section burns fuel only at start-up. It also lists 0.2 t/t of steam [7, p. 347].

**The two plants disagree on dryer fuel.** Fluorsid burnt 1.17 GJ/t in the AlF₃ unit; the BREF table shows none in
normal operation. Heat recovery may explain this: the BREF reports that the Norwegian plant uses hot process gas for
drying and preheating [7, p. 351]. Fluorsid planned to do the same [6, p. 10].

**Why the reactor needs no fuel.** Fluorination of Al₂O₃ with HF gas releases 217 kJ per mole of AlF₃, or 2.35 GJ/t.
Removing all bound water from the hydroxide takes 92.5 kJ per mole of aluminium, or 1.14 GJ/t. This is *calculated* at
25 °C with water as vapour and Al₂O₃ as corundum (ASSUMED). It uses formation enthalpies from [13] and, for gibbsite,
[15, p. 15]. About 1.2 GJ/t is left before heating the feeds, off-gas and losses, which are not included.

## Effluent and emissions

| Item | Per tonne of product | Basis |
| --- | --- | --- |
| Fluoride in the raw effluent | 15.2 kg F | *Calculated* from 16.0 kg HF |
| Lime to bind it as CaF₂ | 29.7 kg Ca(OH)₂, giving 31.3 kg CaF₂ | *Calculated*, stoichiometric. The BREF lists 30 kg Ca(OH)₂ [7, p. 347] |
| Fluoride to water after treatment | 5.1 kg F at the Norwegian plant; below 5 kg F as best available technique [7, pp. 347 and 355] | Reported |
| US limit for this process | 0.63 kg F as a 30-day average, 1.3 kg F on any day [16, § 415.232] | Regulation |
| Fluoride to air | 0.01 kg F [7, p. 347]; about 0.003 kg HF at Fluorsid | *Calculated* for Fluorsid from two stacks [1, p. 29] at 8,760 h/a (ASSUMED) |
| Process, cooling and service water | 0.95, 1.09 and 1.36 m³ | *Calculated* from [2, p. 26] |

Meeting the US average from the raw effluent above needs about 96% fluoride removal (*calculated*). Fluorsid treats all
its effluents together and sells the sludge to cement plants [2, pp. 37–38]. The lime, sludge and caustic for the AlF₃
unit alone are therefore **OPEN**.

**The largest by-product arises upstream.** The HF for one tonne of AlF₃ brings 2.55 t of calcium sulfate
(*calculated*: 193,328 / 50,876 × 0.672 [2, pp. 22 and 33]). The BREF gives 2.4 t [7, p. 347]. In an entry linked to
`hydrogen-fluoride-1` it belongs to that process and must not be counted twice.

## Wet route from fluorosilicic acid

The BREF gives these figures per tonne: 1.2 t of H₂SiF₆ (Polish data), 1.03 t of hydroxide, 0.09 t of Ca(OH)₂,
1.37 MWh of fuel (4.93 GJ) and 336.5 kWh of electricity. By-products are 0.67 t of silica and 0.26 t of CaF₂
[7, pp. 348–349].

**These figures do not form one balance.** *Calculated* for a product with 97.5% AlF₃:

| Item | Theory, kg | BREF, kg | Reading |
| --- | ---: | ---: | --- |
| H₂SiF₆ | 836 | 1,200 | Only 70% of the acid is used |
| Al(OH)₃ | 906 | 1,030 | 12% above theory |
| SiO₂ | 349 | 670 | 1,200 kg of acid can give at most 500 kg. The silica may be weighed wet, or come from another plant's data |
| CaF₂ from the unused acid | 591 | 260 | More than half of the unused fluorine is not accounted for |

The acid figure comes from Poland and most others from Sweden, so mixed plants are a likely cause. At 1.2 t/t, the
46.6 kg H₂SiF₆ per tonne of P₂O₅ from `phosphoric-acid-1` (DESIGN.md, D-013; 1,000 t/d) would support about
12,900 t/a of AlF₃ in 8,000 h (*calculated*).

## Synthetic cryolite as a variant

**Cryolite is not the reference, for three reasons.**

- Fluorsid called its market slowly but steadily declining in 2007 [5, p. 4] and in 2022 planned to close the unit
  [6, p. 5].
- The cells make their own. In `aluminium-1`, soda in the alumina turns AlF₃ into 17.3 kg of cryolite per tonne of metal
  (DESIGN.md, D-007).
- It leaves more effluent. Making it from salt releases three moles of HCl per mole of product.

Fluorsid dissolves aluminium hydroxide in aqueous HF, precipitates cryolite with sodium chloride, then filters,
neutralises, centrifuges and calcines it. Silica is first removed as sodium fluorosilicate [2, pp. 28–29]. Output in
2006 was 16,560 t [2, p. 31].

| Per tonne of cryolite, *calculated* from 2006 totals | Amount | Source of the total |
| --- | ---: | --- |
| Hydrogen fluoride | 672 kg | [3, p. 36] |
| Aluminium hydroxide | 413 kg | [3, p. 36] |
| Sodium chloride | 1,284 kg | [3, p. 35] |
| Fuel oil | 7.16 GJ | [1, p. 18] |
| Electricity | 308 kWh | [1, p. 16] |
| Process water | 21.7 m³ | [2, p. 30] |

- **Row swap.** One table exchanges the salt and hydroxide tonnages [2, p. 31]. The other two documents agree on the
  values used here.
- **Aluminium closes to 1.1%** with 97.5% cryolite and 0.5% Al₂O₃ in the product [3, p. 20] and the losses in the raw
  effluent [1, p. 38].
- **Chloride is plausible.** The reactions give 596 kg of HCl per tonne, and the effluent table 661 kg at 8,760 h/a
  [1, p. 38].
- **Fluorine does not close.** Product and raw effluent hold 26% more fluorine than the HF feed. Acid recovered from the
  AlF₃ unit and fluorosilicic acid in the HF may be missing from the feed figure. This is **OPEN**.

## Comparison with the library estimate

The screening activity counts 1 kg of pure AlF₃, so plant values are divided by 0.91.

| Per kg of AlF₃ | `aluminium-fluoride-dry-process` | Fluorsid 2006, *calculated* |
| --- | ---: | ---: |
| Aluminium hydroxide, kg | 0.929 | 1.097 |
| Hydrogen fluoride, kg | 0.715 | 0.738 |
| Fuel or heat, MJ | 2.0 (ASSUMED) | 1.29 |
| Electricity, kWh | 0.2 (ASSUMED) | 0.144 |

The estimate leaves out unreacted alumina and losses, which is why its hydroxide is 15% low. Its heat is
meant to evaporate the reaction water. That duty does not exist: HF enters as a gas and the water leaves as vapour. The plant's fuel dries the
hydroxide instead. This brief does not change the activity. We suggest a separate issue for it.

## Hazards to carry forward

**Not assessed.** An entry must cover at least:

- HF gas between kiln and reactor. The plant keeps the line under suction and can divert the gas to absorption
  columns, also in a power failure [4, p. 9].
- Loss of bed temperature. The reaction starts only above about 400 °C [4, p. 10], so a cold bed would let HF through.
- Weak hydrofluoric acid in the recovery columns.

`hydrogen-fluoride-1` treats the hazards of HF itself (DESIGN.md, D-012).

## Open points

1. **Recovered acid:** its amount, and its fate without cryolite.
2. **Two-bed reactor record.** Our balance is for single-bed reactors. For the newer design we have only expected
   values.
3. **Effluent treatment** for the AlF₃ unit alone: lime, caustic, sludge and residual fluoride.
4. **Aluminium hydroxide.** `alumina-1` calcines its hydroxide and sells none, so this feed needs a producer.
5. **Dryer fuel** with heat recovery: between the BREF's zero and Fluorsid's 1.17 GJ/t.
6. **Product composition in 2006.** We used a typical analysis, not a yearly average.
7. **Trace metals** from the spar, such as mercury and lead, which the BREF reports for Norway only [7, p. 347].
8. **Wet route:** one plant with a consistent balance, and its capacity.
9. **Present output** at Cagliari after the announced cut.

## Recommendation

**Keep P3, and build the AlF₃ unit as its own process linked to `hydrogen-fluoride-1`.** It would close a gap that
`aluminium-1` reports. Take 25,000–30,000 t/a (ASSUMED), so that one library HF plant can feed it. Start from the 2006
balance and show dryer fuel as a range.

Keep cryolite out of the first version and compare the wet route second. Do not promote the entry beyond concept until
the recovered acid has a sourced destination.

## Source register

All sources were read on 2026-12-30. Only facts and numbers are used, in our own words and tables.

| # | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | Fluorsid S.p.A., integrated environmental permit application, March 2007, [Scheda B](https://va.mite.gov.it/File/Documento/266136) (Italian), published by the Italian environment ministry | Feeds, energy, stacks, raw effluent | Site states all rights reserved; facts only |
| 2 | As 1, [Allegato B.18](https://va.mite.gov.it/File/Documento/266130), technical report on the production processes | Process, capacities, output 2006 | As 1 |
| 3 | As 1, [Allegato E.3](https://va.mite.gov.it/File/Documento/266156), third environmental report, January 2007 | Product analyses, record 2003–2006 | As 1 |
| 4 | As 1, [Allegato C.13c](https://va.mite.gov.it/File/Documento/266142), report on the new aluminium fluoride line | Two-bed design values | As 1 |
| 5 | As 1, [Allegato C.6](https://va.mite.gov.it/File/Documento/266143), new technical report | Cryolite market | As 1 |
| 6 | Italian Ministry of Ecological Transition, technical commission VIA–VAS, [opinion no. 530 of 29 July 2022, project Fluorsid 3.0](https://va.mite.gov.it/File/Documento/694512) | Plant in 2022, planned changes | As 1 |
| 7 | European Commission, *Reference Document on Best Available Techniques for the Manufacture of Large Volume Inorganic Chemicals – Solids and Others industry*, August 2007, section 7.1, printed pp. 343–355. [Copy read](https://eipie.eu/wp-content/uploads/2025/06/lvic-s_bref_0907.pdf#page=388) | Routes, consumption, emissions | EU document, reuse with acknowledgement (Decision 2011/833/EU) |
| 8 | Fluorsid website: (a) [Aluminium fluoride](https://fluorsid.com/products/aluminium-fluoride/), (b) [Cagliari, Technology](https://fluorsid.com/who-we-are/where/cagliari-italy/technology/) | Capacity claims, production lines | No open licence found; facts only |
| 9 | (a) D. Madeddu, [Il Sole 24 Ore, 5 May 2026](https://en.ilsole24ore.com/art/fluorsid-production-stop-and-staff-reduction-due-to-hormuz-crisis-AIfMxOrC); (b) [L'Unione Sarda, 6 May 2026](https://www.unionesarda.it/economia/fluorsid-un-piano-di-ristrutturazione-per-garantire-sostenibilita-nel-nuovo-contesto-di-mercato-omx8srj4) | Announced cut | All rights reserved; facts only |
| 10 | H. Sjöberg and J. Holmquist (Alufluor), [*Low Bulk Density vs High Bulk Density Aluminium Fluoride*](https://icsoba.org/assets/files/publications/2023/Papers/AL35%20-%20Low%20Bulk%20Density%20vs%20High%20Bulk%20Density%20Aluminium%20Fluoride%20A%20Comparative%20Study%20on%20Flowability%20and%20Practical%20Applications%20in%20Aluminium%20Smelting.pdf), TRAVAUX 52, ICSOBA 2023, pp. 1565–1572. The authors sell the low-density product | Low-density grade, market share | No open licence found; facts only |
| 11 | Alufluor, [Our history](https://www.alufluor.com/company/our-history/) | Wet-route plant | As 8 |
| 12 | [Noralf website](https://noralfodda.com/) | Capacity at Odda | As 8 |
| 13 | C. Bell and contributors, [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals): `molecular_weight`; `Hfs`, method CRC (*CRC Handbook of Chemistry and Physics*), for AlF₃ −1,510.4 and Al₂O₃ −1,675.7 kJ/mol; `Hfg`, method ATCT_G (Active Thermochemical Tables), for HF −272.711 and H₂O −241.822 kJ/mol. Underlying works not read here | Molar masses, heat of reaction | MIT |
| 14 | [Implementing Regulation (EU) 2018/2066](https://eur-lex.europa.eu/eli/reg_impl/2018/2066/2024-07-01/eng), consolidated 1 July 2024, Annex VI, Table 1 | CO₂ factor for residual fuel oil | EUR-Lex reuse under Decision 2011/833/EU |
| 15 | R. A. Robie and B. S. Hemingway, [US Geological Survey Bulletin 2131](https://pubs.usgs.gov/bul/2131/report.pdf), 1995, p. 15 | Formation enthalpy of gibbsite, −1,293.1 kJ/mol | US federal work, public domain in the USA |
| 16 | [40 CFR part 415, subpart W](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-N/part-415/subpart-W), aluminium fluoride by the dry process, version of 1 December 2026 | Effluent limits | US federal regulation, public domain |

**Discovery pointers, no value used.** The issue names two encyclopedia chapters,
[Aluminum](https://doi.org/10.1002/14356007.a01_459.pub3) and
[Fluorine Compounds, Inorganic](https://doi.org/10.1002/14356007.a11_307), and the databases ProBas, BAFU and
LC-Inventories.ch. None was opened.

**Library data:** `hydrogen-fluoride-1`, `phosphoric-acid-1`, `aluminium-1` and `lci/open/`, CC BY 4.0,
ChemE-as-Code process-library.
