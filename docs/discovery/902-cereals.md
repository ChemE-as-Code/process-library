# Cereals – bulk white wheat flour

**Priority P3 · Unreviewed · Calculation maturity not assessed.**
Discovery only for [#902](https://github.com/ChemE-as-Code/process-library/issues/902)
under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).

## Route screen

- **Dry roller milling.** The [grinding-roll study](https://rae.agriculturejournals.cz/pdfs/rae/2014/10/14.pdf)
  (results, discussion of first passage capacity) reports an observed wheat rate
  equivalent to 72.16 t per day. This demonstrates mill scale, without verifying
  the particular flour grade or separate germ recovery proposed here.
- **Wholemeal wheat milling.** Retaining the whole kernel removes the net
  bran and germ split. [FAO, section 7.2, routine analysis](https://www.fao.org/4/W6530E/W6530E.pdf#page=210)
  identifies wholemeal with full extraction. The [Traditional Cornmillers Guild](https://tcmg.org.uk/charlecote-watermill-warwickshire/)
  (opening paragraph) reports up to 2.5 t of flour per week at Charlecote
  using millstones, across wholemeal and other grades combined.
- **Rice milling.** Paddy would require husking and whitening, with hulls and
  rice bran to account for. [Bühler’s Biotech Farms case](https://dam.buhlergroup.com/asset/df6665923fd74c39a62029bb90aea830/GQ_OB_Customer_success_stories_EN_14297_01-WEB.pdf#page=8)
  (p. 8) describes an operating Philippine rice mill rated at 20 t/h.
  Actual utilization and the tonnage basis are **OPEN**.

Select **bulk white bakery flour at 71.43% extraction (calculated below)**. FAO above
places 72% at the white end of wheat extraction rates. This gives a distinct
ingredient for a downstream bakery and a measured industrial route to investigate.
Buyer acceptance, including protein and ash limits, is **OPEN**. Coordinate with
[the flour candidate](https://github.com/ChemE-as-Code/process-library/issues/1121)
as one prospective mill.

## Mill gate and material check

Receive milling wheat, screen and remove foreign material, add water and hold
for tempering. Break the kernels on rolls, sift between passes and reduce the
remaining endosperm. Blend the flour streams for bulk loadout. Treat bran-rich
millfeed and recovered germ as separate saleable streams **ASSUMED**. Confirm
whether the mill actually sells germ separately. Optional fortification would
enter at blending with its own premix balance. The base case excludes it and bags.

Farming and delivery precede receipt. [Bread production](758-bread-production.md)
starts with delivered flour and covers baking. [Native starch extraction](725-native-starch-extraction.md)
separates starch by wet processing of maize. [Malt](803-malt.md) germinates
and kilns barley. None of those operations enters this balance.

**ASSUMED** screening case per tonne of flour. All wet masses and wet-basis
moistures below are assumptions except the calculated vent loss. Water and dry
masses are calculated. Screenings represent all incoming impurities, with the
same moisture as wheat. No net dust loss or stock change is assumed.

| Stream | Wet kg | Moisture % | Water kg | Dry kg |
| --- | ---: | ---: | ---: | ---: |
| In – wheat as received | 1425 | 12 | 171 | 1254 |
| In – tempering water | 60 | 100 | 60 | 0 |
| Out – screenings | 25 | 12 | 3 | 22 |
| Out – flour | 1000 | 12 | 120 | 880 |
| Out – bran | 370 | 12 | 44.4 | 325.6 |
| Out – germ | 30 | 12 | 3.6 | 26.4 |
| Out – net vapour | 60 | 100 | 60 | 0 |

Calculated clean wheat is 1400 kg. Tempered moisture is (168 + 60) / 1460 =
15.62%. Extraction on clean wheat before water addition is 1000 / 1400 =
71.43% on both wet and dry bases. This is close to the FAO example.
Calculated total closure is 1425 + 60 = 25 + 1000 + 370 + 30 + 60 = 1485 kg.
Water closes at 171 + 60 = 3 + 120 + 44.4 + 3.6 + 60 = 231 kg.
Dry matter closes at 1254 kg. Equal inlet and product moistures force all
added water to evaporate. Verify this residual against exhaust humidity and
available heat before sizing equipment.

## Electricity and inventory links

[UK Flour Millers sustainability strategy](https://www.ukflourmillers.org/uploads/ukfm/documents/UK-Flour-Millers-Sustainability-Strategy-Jun2025.pdf#page=8)
(p. 8, 2023 consumption outcomes, electricity) reports **87.5 kWh per tonne
of grain milled** across the industry. Taking grain as clean pre-tempering
wheat **ASSUMED** gives 87.5 × 1.4 = **122.5 kWh per tonne of flour**
(calculated before allocation). This is a mill benchmark. Coverage of intake,
storage and packing meters is **OPEN**. Do not add roll demand again.

In `lci/open/coverage/candidates.yaml`, `wheat` and `flour-wheat` are uncovered.
The flour in `lci/open/polymers.yaml` is wood. Delivered milling wheat is
therefore a background gap, and the bread brief lacks a flour supplier.
Check treated water in `lci/open/water.yaml` and select a regional power mix.
Premix supply remains **OPEN** if enabled. A search of process manifests
found no explicit flour or bran consumer. Animal feed is a possible bran
outlet without a confirmed library link.

Follow the [system model](../system-model.md) for flour, bran and germ.
Assign separable loads such as flour blending directly first. These food and
feed streams have no demonstrated thermodynamic state split and are not
co-produced fuels, so heating value would misrepresent their function.
Provisionally share joint burdens by saleable mass (calculated shares
1000/1400, 370/1400 and 30/1400). All exceed the model's 1% exclusion
threshold. Obtain comparable gate prices per kg. If highest divided by
lowest exceeds 5, use mass times unit price normalized by total revenue,
otherwise retain mass. Decision **OPEN** pending prices and outlet confirmation.

## Safety and evidence gaps

[OSHA's grain handling overview](https://www.osha.gov/grain-handling)
(hazards and dust explosions) identifies combustible grain dust and toxic
fumigant exposure. Review dust capture, housekeeping and ignition control at
transfer and grinding points. Check treatment records and atmospheric clearance
before entry into fumigated storage.

- **Tier 1 OPEN** – obtain a matched mill statement of purchased wheat quality,
  extraction, product assays, screenings destination, germ sales, electricity
  scope and any external heat. Resolve background supply and allocation.
- **Tier 2 OPEN** – obtain tempering time, roll and sieve passage splits,
  recycle flows, aspiration air and moisture measurements, motor loads and
  independent operating data to check the balances.

Evidence reviewed comprises the linked public study results, FAO section,
mill profiles, UK industry indicators, OSHA overview and repository files. The supplier
brochure and encyclopedia chapter were not reviewed. No licensed inventory
was consulted. The proposed balance is an illustration, not plant data.
