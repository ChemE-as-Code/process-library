# Laser-sintered polyamide 12 parts (additive manufacturing)

**Unreviewed discovery brief for [#829](https://github.com/ChemE-as-Code/process-library/issues/829) (Additive Manufacturing, P3) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is selected or reserved. Calculation maturity and review: **not assessed**.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value without a usable source, and *calculated* our own arithmetic.

**Reference case: a printing service that turns bought PA12 powder into unfilled parts by laser sintering.** The gate product is a de-powdered, blasted and inspected part. Results are per 1 kg of accepted parts.

Main findings:

1. **Powder ageing governs the inventory.** The case needs about 5.7 kg of new powder per kg of accepted parts and discards 4.6 kg of used powder (*calculated* from [1]).
2. **The machine uses about 38 kWh of electricity per kg of accepted parts** (*calculated* from [1]). Two other machines gave 30 and 36 kWh per kg printed [3, 4].
3. **The key source table appears to have two row labels swapped.** Read as printed, it would double the powder demand. See [the check](#check-of-the-powder-data).
4. **The main gap is a current plant record.** The best open data are from 2010–2011, mostly from one machine type, the EOSINT P760.

## Process families and scale

Each figure is the best evidence we found, not a market total. Part counts from different families cannot be compared, because part sizes differ.

| Family | Demonstrated scale | Decision |
| --- | --- | --- |
| **Powder bed fusion, polymer, laser** | One Dutch service bureau reports eleven industrial machines [7] and offers PA12 series from 1 to over 100,000 parts [8]. Its yearly output is **OPEN** | **Reference case.** Saleable service, named powder grade, and fleet data over 63 batches [1] |
| Powder bed fusion, polymer, infrared lamp with printed agents | More than 10 million parts in the year to March 2019, all users of one maker's machines [9] | Variant. Largest count found, but no open powder and energy record found |
| Powder bed fusion, metal | GE Aviation's Auburn plant had shipped 100,000 fuel nozzle tips by 2021 [10]. The release says only "additively manufactured"; powder bed fusion is our reading, to be confirmed | Strong second case. Open data cover small batches only (see [below](#metal-powder-and-the-link-to-1672)) |
| Directed energy deposition | One titanium producer states 35 machines and 700 t/a of print capacity [11, PDF p. 15]. This is capacity, not output | Variant. Feeds wire, makes near-net shapes that are then machined |
| Material extrusion | Airbus makes more than 25,000 flight parts a year from one polyetherimide filament grade, says the machine supplier [12] | Variant. No powder loop; support waste and energy per kg vary widely |
| Binder jetting, metal | One run of more than 10,000 parts in a few weeks [13]. Continuous yearly output is **OPEN** | Later. It adds debinding and furnace sintering, a separate process block |

The scale figures come from company statements or trade press. None is audited.

**Why polymer laser sintering first.** It has a mature service market and one common material. Its chief loss, aged powder, can be calculated from published data. The part count of the lamp-based family is better documented, but its powder balance is not.

## Product and functional unit

| Item | Value | Status |
| --- | --- | --- |
| Material | Unfilled PA12, grade EOS PA 2200 or equivalent | Named in [1] and offered by [8] |
| Powder size | Average 56 µm by laser diffraction | [5] |
| Powder bulk density | 0.45 g/cm³ | [5] |
| Part density | 0.93 g/cm³ | [5] |
| Tensile strength, modulus | 48 MPa, 1,700 MPa | [5], typical values |
| Reference part | Flat bracket, 100 × 64.5 × 4 mm, 25.8 cm³, 24.0 g | Shape **ASSUMED**; the volume is the average of over 6,500 products in [2, section 4.2.2] |
| Layer | 0.12 mm | [1] |
| **Functional unit** | **1 kg of accepted parts**, about 41.7 brackets | *calculated* |

**Build volume: 700 × 380 × 580 mm** [1, Table 2]. The reference batch holds 92 brackets, the average number per batch in [1] (5,801 products in 63 batches). They fill 5.2% of the powder bed by volume, so the bed is 172 mm high (*calculated*). That is 30% of the available height.

**Design capacity: ten machines, 6,000 h/a each (ASSUMED).** At 0.17 kg/h [1, Table 4] and 5% rejects this gives **9.7 t/a of accepted parts** (*calculated*). It is a small plant by library standards.

## Boundary

| | Limit |
| --- | --- |
| Start | Packed new PA12 powder at the plant |
| Inside | Powder storage, sieving, mixing of new and used powder; build and cooling; part removal; blasting; inspection; collection of used powder |
| End | Accepted, uncoloured parts, packed |
| Other feeds | Electricity, compressed air, glass beads |
| Leaving | Aged powder, rejected parts, spent beads and dust, nitrogen-rich purge gas, heat |
| Outside | Polymerisation and powder making, dyeing and vapour smoothing, tooling, assembly, use and end of life |

**No support removal.** Polymer laser sintering needs no support structures because the loose powder holds the part. Support removal belongs to the metal and extrusion variants.

**Aged powder leaves without credit.** It still melts and could be sold for injection moulding. One study finds lower climate impact when it replaces virgin polyamide 66 in a car part [14, abstract]. A credit would need a buyer and a specification, so it is a later scenario.

## Process outline

| Step | What happens | Conditions |
| --- | --- | --- |
| 1. Mix | Used powder is sieved and mixed with new powder | 55% new in this balance (*calculated*); about 50% is common for this grade [6, p. 540] |
| 2. Heat | The machine warms the chamber under nitrogen | 2 h [2, section 4.2.2] |
| 3. Build | A coater spreads each layer and a CO₂ laser melts the part section | About 178 °C for a related PA12 grade [6, Table 1] |
| 4. Cool | Powder cake and parts cool slowly | 10 h in the machine under nitrogen, then over 24 h outside, down to 40 °C [6, Table 1]. The fleet in [2] used only 2 h in the machine |
| 5. Break out | Parts are lifted out, loose powder is collected | Manual or automatic; loss **OPEN** |
| 6. Blast | Glass beads remove attached powder | As in [6, Table 1]; bead use **OPEN** |
| 7. Inspect | Size, surface and strength checks | 5% rejects **ASSUMED** |

**Why used powder cannot be reused forever.** Hours near the melting point make the chains longer, so the melt becomes more viscous and part surfaces suffer [6, p. 541]. New powder brings the mix back to a steady state after about three cycles [6, p. 541].

## Check of the powder data

Table 6 of [1] reports powder utilisation for this material and layer as 5.2% by weight and 10.2% by volume. **We read the two labels as swapped.** Printed parts are about twice as dense as loose powder, so their share by weight must be higher than by volume. Three *calculated* checks support this:

- **Density.** 5.2% by volume, at 0.93 and 0.45 g/cm³, equals 10.2% by weight. The match is exact to the digits given.
- **Waste.** The table gives 44.9% waste by weight. Half of (100% − 10.2%) is 44.9%. Half of (100% − 5.2%) would be 47.4%.
- **Time.** Equation 1 of [1] gives 13.4 h for our batch at 5.2% by volume, or 0.165 kg/h. The paper reports 0.17 kg/h. At 10.2% by volume the result would be 0.26 kg/h.

The authors have not confirmed this reading. Taken as printed, 5.2% by weight would raise new powder from 5.7 to 10.6 kg per kg of accepted parts.

## Mass balance per kg of accepted parts

**Inputs to the balance:**

| Quantity | Value | Status |
| --- | --- | --- |
| Parts as a share of the powder charged | 10.2% by weight | [1, Table 6], labels corrected as above |
| Unfused powder that is reused | 50% | [1, p. 7], from industrial observation |
| Rejected parts | 5% of printed mass | **ASSUMED**. No regrinding into powder |
| Dust and powder lost on parts | Counted inside the discarded powder | **ASSUMED**; the split is **OPEN** |

**One build cycle at steady state** (*calculated*):

| Stream | kg |
| --- | ---: |
| New powder | 5.686 |
| + reused powder | 4.634 |
| **= powder charged** | **10.320** |
| − printed parts | 1.053 |
| **= unfused powder** | **9.267** |
| of which reused | 4.634 |
| of which discarded | 4.634 |

How the rows follow:

- printed parts = 1 / 0.95 = 1.053;
- powder charged = 1.053 / 0.102 = 10.320;
- new powder = 10.320 − 4.634 = 5.686, so the **refresh rate is 55%**.

**Closure over the plant boundary:**

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| New powder | 5.6863 | Accepted parts | 1.0000 |
| | | Rejected parts | 0.0526 |
| | | Discarded powder | 4.6336 |
| **Total** | **5.6863** | **Total** | **5.6863** |

**Residual: 0.0000 kg (0.00%)** before rounding; the rounded output lines add to 5.6862. The balance closes by construction, because new powder is found by difference. It checks the arithmetic, not the plant. No reaction is counted, and water lost from the powder is ignored. Glass beads, air and nitrogen pass through outside this table.

**Material yield: 17.6%** (1 / 5.686). A plant of 9.7 t/a buys 55 t/a of powder and discards 45 t/a.

### What changes the result

| Case (5% rejects throughout) | New powder, kg | Discarded powder, kg |
| --- | ---: | ---: |
| **Reference: 5.2% packing by volume, half of the unfused powder reused** | **5.69** | **4.63** |
| Single measured batch of 3.32 kg with 10.27 kg waste [1, Table 10] | 4.31 | 3.26 |
| 5.2% packing, 50% refresh | 5.16 | 4.11 |
| 5.2% packing, 30% refresh | 3.10 | 2.04 |
| 10% packing, 50% refresh | 2.82 | 1.77 |
| 10% packing, 30% refresh | 1.69 | 0.64 |

All rows are *calculated*. The packing rows convert volume to weight with the densities in [5] and count no powder overflow, so they are optimistic. A packing of 10% is described as the usual upper end [6, p. 540]. A 30% refresh rate matches the 70% reuse that EOS states for a newer PA12 grade, PA 2220 HighReuse [15]. **That grade is not PA 2200**, so it is a separate variant.

**Reject rate:** with no rejects the reference needs 5.40 kg of new powder; at 10% it needs 6.00 kg.

## Energy and gases

| Demand per kg of accepted parts | Value | Basis |
| --- | ---: | --- |
| Printing machine, electricity | 38.4 kWh | 36.5 kWh per kg printed [1, Table 4] / 0.95 |
| Compressed air for the nitrogen generator | 124 m³ | 20 m³/h [1, Table 5] / 0.17 kg/h / 0.95 |
| Compressing that air, electricity | about 14 kWh | *calculated*: 0.073 kWh/m³ ideal at 6 bar gauge, 65% efficiency **ASSUMED** |
| Sieving, mixing, blasting, dust extraction, room cooling | **OPEN** | No source found |
| Nitrogen reaching the chamber | **OPEN** | [1] gives only the air fed to the generator |

- **Compressed air is easy to miss.** The machine figure appears to exclude it, because the power breakdown lists no compressor [2, Table 3]. Two points are **ASSUMED**: that 6 bar [2, section 4.2.2] is gauge pressure, and that the flow is stated at ambient conditions.
- **The heat in the powder is small.** Warming 10.3 kg from 20 to 178 °C takes about 1.1 kWh at 2.35 kJ/(kg K) [16, p. 1] (*calculated*, melting ignored). Most power goes to running time: the laser cooler alone draws 2.97 of 6.31 kW during production [2, Table 3].
- **Hence build time and packing matter most.** At the same bed height, a sparsely packed batch takes nearly as long as a dense one, so each kilogram carries more power.

**Cross-check, per kg printed:**

| Machine | kWh/kg | Source |
| --- | ---: | --- |
| EOSINT P760, 63 batches at 0.12 mm | 36.5 | [1, Table 4] |
| EOSINT P760, one batch of 3.32 kg | 36.1 | *calculated* from 120 kWh [1, Table 10] |
| 3D Systems HiQ, modelled from three metered builds | 36 | 130 MJ/kg [4, p. 47] |
| EOSINT P390, one full build of 240 parts | 30 | 107 MJ/kg [3, p. 37] |

Three machine types agree within about 20%. All date from 2011 or earlier. Energy use of current machines is **OPEN**.

## Metal powder and the link to #1672

The [iron and steel powder brief (#1672)](1672-iron-and-steel-powder.md) covers water-atomised iron powder for press-and-sinter parts. It names gas-atomised powder for additive manufacturing (#829) as a possible sibling. The split proposed here:

- **#1672 and later powder cases end at packed metal powder.** Atomising, sizing and packing belong there. The gas-atomised grade is not balanced in either brief.
- **#829 starts at packed powder and ends at finished parts.** Its reference case uses polymer powder, so no stream crosses between the two today.
- **A metal printing case would join them at the powder gate.** It must not count atomising twice.

**What a metal case could start from.** For stainless steel 316L on a small laser machine, one batch of 409 g used 11 kWh and 15.5 m³ of nitrogen [1, Table 11]. That is 27 kWh and 38 m³ per kg (*calculated*). Waste was 20.4% of product mass over five batches [1, p. 9]. These are small batches, not series production.

## Overlap with the library

| Entry | Relation |
| --- | --- |
| [`polyamide-12-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyamide-12-1) | Makes PA12 moulding pellets and excludes powder manufacture. **Powder making is a missing link** between it and this case. Our powder demand of 55 t/a is 0.6% of its 10,000 t/a |
| [`iron-steel-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/iron-steel-1), [`aluminium-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/aluminium-1), [`silicon-metal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/silicon-metal-1) | Possible sources of metal for steel or aluminium–silicon powder in a later metal case. Not used here |
| [Aluminium alloys brief (#841)](841-aluminium-alloys.md) | Discusses gas-atomised aluminium powder and leaves it unselected |
| `plastic-injection-moulded-part` in [`plastics-conversion.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/plastics-conversion.yaml) | Conventional way to shape a plastic part, for polypropylene and polyethylene. Useful for comparison only |

**The missing powder step.** One known route dissolves polyamide in ethanol under pressure and precipitates it by cooling [17]. Which route supplies today's PA 2200 is **OPEN**. A 2017 review found no inventory data for this step [18, section 2]. At 5.7 kg of powder per kg of parts, any error in it counts almost sixfold.

## Hazards

- **Dust explosion.** PA12 powder forms explosive clouds in air. One tested powder had a lower limit of 30 g/m³ and a Kst of 117 bar m/s [19]. Another PA12 powder gave 15 g/m³ [20], so test the actual grade. Sieving, mixing, blasting and dust collection need earthing, extraction and ignition control.
- **Nitrogen.** Leaks can displace oxygen in small rooms. Monitor oxygen.
- **Hot powder cake.** It stays hot for many hours. Early exposure to air ages the powder and risks burns.
- **Laser.** The enclosure needs interlocks.

## Open questions

**Tier 1: decide before any model**

1. Do the authors of [1] confirm that the labels in Table 6 are swapped?
2. What are the yearly powder purchases, accepted parts and discarded powder of one service bureau?
3. What packing and refresh rate does that plant achieve with PA 2200 today?

**Tier 2: needed for an inventory**

4. How is PA 2200 powder made, and with what yield, solvent loss and energy?
5. What do current machines use per kg, including chillers and the nitrogen supply?
6. How much power do sieving, blasting, extraction and air conditioning take?
7. What is the real reject rate, and how much powder is lost as dust?
8. Where does aged powder go, and at what price?

**Tier 3: for later cases**

9. Does the lamp-based powder bed route offer an open powder balance?
10. Which metal grade has plant data good enough for a second case?

## Next deliverable

**One block flow diagram of the powder loop**, from packed powder to accepted parts, with every stream of the balance numbered. Do it after a reviewer accepts the reference case and the reading of Table 6. A process folder should wait for the Tier 1 answers.

## Source register

All sources were read on 2026-12-29, in the parts cited. Only facts are used; no text, table or figure is copied. Public access does not mean an open licence.

1. Kellens, Yasa, Renaldi, Dewulf, Kruth and Duflou (2011), [Energy and resource efficiency of SLS/SLM processes](https://utw10945.utweb.utexas.edu/Manuscripts/2011/2011-01-Kellens.pdf), Solid Freeform Fabrication Symposium, pp. 1–16. Equation 1 and Table 1, p. 4; Table 2, p. 5; Tables 4 and 5, p. 6; Table 6, p. 7; metal waste, p. 9; Tables 10 and 11, p. 10. No open licence seen.
2. Kellens, Dewulf, Deprez, Yasa and Duflou, [Environmental analysis of SLM and SLS manufacturing processes](https://lirias.kuleuven.be/retrieve/105508), author copy at KU Leuven, sections 4.1 and 4.2, PDF pp. 4–6. It reports 81 batches of PA 2200. It prints the layer as 12 µm; [1] gives 0.12 mm. No open licence seen.
3. Baumers, Tuck, Wildman, Ashcroft and Hague (2011), [Energy inputs to additive manufacturing: does capacity utilization matter?](https://utw10945.utweb.utexas.edu/Manuscripts/2011/2011-03-Baumers.pdf), Solid Freeform Fabrication Symposium, printed p. 37 (PDF p. 8) and Table 3. No open licence seen.
4. Telenko and Seepersad (2011), [A comparative evaluation of energy consumption of selective laser sintering and injection molding of nylon parts](https://utw10945.utweb.utexas.edu/Manuscripts/2011/2011-04-Telenko.pdf), Solid Freeform Fabrication Symposium, pp. 46–47. No open licence seen.
5. EOS, [PA 2200 material data sheet, 01.09](https://epfl.ch/schools/sti/ateliers/wp-content/uploads/2019/07/sls_PA2200_EOS-1.pdf), pp. 1–2, copy hosted by EPFL. An old edition; check the current one. Vendor copyright; single facts only.
6. Josupeit, Lohn, Hermann, Gessler, Tenbrink and Schmid (2015), [Material properties of laser sintered polyamide 12 as function of build cycles using low refresh rates](https://utw10945.utweb.utexas.edu/sites/default/files/2015/2015-43-Josupeit.pdf), Solid Freeform Fabrication Symposium, pp. 540–542. The process conditions are for PA 2221, not PA 2200. No open licence seen.
7. VoxelMatters (3 July 2026), [Parts on Demand completes its EOS P 500 fleet](https://www.voxelmatters.com/parts-on-demand-completes-its-eos-p-500-fleet-with-third-dual-laser-system/). Trade press. It lists three P500 and seven P396 machines but gives the total as eleven.
8. Parts on Demand, [PA12 (PA2200)](https://partsondemand.eu/materials-for-industrial-3d-printing/pa12-nylon-pa2200/), specification table and questions section. Service provider's statements.
9. HP (28 March 2019), [HP propelling industry to 3D production](https://press.hp.com/us/en/press-releases/2019/hp-propelling-industry-to-3d-production--more-than-10-million-pa.html). Company statement.
10. GE Aviation, [GE Aviation reaches new milestones in advanced manufacturing](https://geaerospace.com/press-release/other-news-information/ge-aviation-reaches-new-milestones-advanced-manufacturing-more). Company statement. The year 2021 is from [Made in Alabama, August 2021](https://www.madeinalabama.com/2021/08/ge-aviations-auburn-plant-ships-100000th-3-d-printed-fuel-nozzle/), which describes printing metal from powder.
11. Norsk Titanium, [Annual Report 2024](https://www.norsktitanium.com/storage/home/Norsk-Titanium-Annual-Report-2024.pdf), PDF p. 15. Company statement.
12. Stratasys (10 December 2025), [Stratasys supercharges Airbus production](https://investors.stratasys.com/news-events/press-releases/detail/965/stratasys-supercharges-airbus-production-more-than-25000). Supplier's statement.
13. HP (2019), [HP introduces new 3D printing subscriptions](https://www.hp.com/us-en/newsroom/press-releases/2019/hp-introduces-new-3d-printing-subscriptions.html), Volkswagen and GKN paragraph. Company statement.
14. He, Kim, De Kleine, Soo, Kiziltas, Compston and Doolan (2022), Journal of Industrial Ecology 26(4), 1378–1388, [doi:10.1111/jiec.13277](https://doi.org/10.1111/jiec.13277). Abstract only.
15. EOS store, [PA 2220 HighReuse](https://store.eos.info/products/pa-2220-highreuse), product description. Vendor's statement.
16. EOS, [PA 2200 product information, 03.10](https://www.sculpteo.com/media/imagecontent/PA2200_Product_information_03-10_en.pdf), p. 1, copy hosted by Sculpteo. Vendor copyright; single fact only.
17. [US 4,334,056 A](https://patents.google.com/patent/US4334056A/en) (1982), description. Read in part. Patent publication.
18. Kellens, Mertens, Paraskevas, Dewulf and Duflou (2017), Procedia CIRP 61, 582–587, [doi:10.1016/j.procir.2016.11.153](https://doi.org/10.1016/j.procir.2016.11.153), section 2, p. 583. CC BY-NC-ND.
19. [Polymers 2023, 15(21), 4203](https://www.mdpi.com/2073-4360/15/21/4203), abstract and results for PA12. Open access.
20. [Polymers 2021, 13(17), 3014](https://www.mdpi.com/2073-4360/13/17/3014), results for a sintering-grade PA12 powder. Open access.

**Checked but not used for values:** the [Fraunhofer page](https://www.produktion.fraunhofer.de/en/research/futuretopics/Additive_Manufacturing_and_Industrial_3D_Printing.html) named in the issue lists process families and research services, and gives no plant data in the text we read. The Ullmann chapters [Additive Manufacturing](https://doi.org/10.1002/14356007) and [Plastics Processing, 1](https://doi.org/10.1002/14356007.a20_663.pub3) are licensed. They were not opened, and only the notes in the issue were used.
