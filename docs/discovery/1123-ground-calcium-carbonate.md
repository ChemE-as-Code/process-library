# Ground calcium carbonate for fillers

Discovery brief for [#1123](https://github.com/ChemE-as-Code/process-library/issues/1123), under [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and #306. Priority P3. Unreviewed, calculation maturity not assessed, no process ID reserved.

**Select dry ball milling and air classification** for an uncoated limestone powder. The functional unit is **1,000 kg of dry mineral in saleable powder at the bulk silo outlet**. The design target is East Asia Mineral Joint Stock Company's [EAMC-05 technical sheet](https://www.eamcvina.vn/cdn/eamc/BaiViet/TaiLieu/EAMC_Products_Introduction-English.pdf) (Product Specification and Chemical Analysis of Raw Material). The top cut d97 is 20 ± 2 µm, d50 at most 4.5 µm, brightness at least 96% and dispatch moisture at most 0.20%. The minimum 98.98% CaCO₃ applies to the stone. Air classification alone cannot guarantee brightness or correct a poor feed assay.

## Route and scale

- **Dry.** Use a single line at **5.7 t/h** of powder for screening, from the 20 µm d97 column for SO-CL-SF 270/400 with 800 TTD in [Hosokawa Alpine's GCC brochure](https://www.hosokawa-alpine.com/fileadmin/mechanische-verfahrenstechnik/Brosch%C3%BCren/Industrien/metall/GCC/0198-EN-2020-03_GCC.pdf), Super Orion technical specifications. EAMC identifies Alpine equipment in its grade description. The actual circuit and sustained output at EAMC are **OPEN**. The vendor rating does not establish simultaneous compliance with the median and brightness limits.
- **Wet.** An agitated media mill can produce slurry for direct use or subsequent drying (same brochure, ANR-CL and Cell Mill sections). For comparison, assume hydraulic classification with coarse underflow recycled and fine overflow sent to slurry storage. Named plant throughput with that arrangement is **OPEN**. Slurry could suit a nearby aqueous user. For this powder grade it introduces water removal and potential dispersant carryover without a demonstrated need for finer grinding.

## Purchased stone to silo

Start with purchased crushed, washed, sufficiently dry limestone. The library's open `limestone` activity in `lci/open/metals-minerals.yaml` supplies the upstream quarry proxy. Leave extraction, haulage, crushing, washing and any supplier drying upstream. Verify moisture and purity before using that proxy.

Screen out unsuitable feed, meter accepted stone to the mill and convey ground solids in air to the classifier. Return coarse particles to the mill. Collect fines in a fabric filter feeding the silo, with an induced-draft fan downstream. Exclude coating, packing, delivery and use. The neighbouring `lime-1` makes quicklime in a kiln. This circuit retains carbonate and has **no calcination CO₂**. Precipitated calcium carbonate requires chemical formation of new crystals and belongs in a separate process.

## Screening balance

All stream amounts below except the functional unit are **ASSUMED** in kg per functional unit. This deliberately tests a dry feed with small handling losses. The reject is a receiving discard, separate from internal classifier recycle.

| Stream | Dry mineral | Water |
|---|---:|---:|
| Purchased rock in | 1,005 | 2 |
| Silo powder out | 1,000 | 1 |
| Screen discard out | 4.9 | 0 |
| Escaped dust out | 0.1 | 0 |
| Vent vapour out | 0 | 1 |

Calculated closure in kg is 1,005 − 1,000 − 4.9 − 0.1 = 0 for solids and 2 − 1 − 1 = 0 for water. Powder moisture is 100 × 1 / (1,000 + 1) ≈ 0.10% wet basis. No process water, dispersant, grinding aid or saleable by-product is assumed. Filter catch goes into product. The dust allowance is unverified and unsuitable for emissions reporting.

## Utilities and releases

At d97 = 20 µm, carry **80 kWh/t dry product ASSUMED** for the mill, classifier and air circuit together. This simply converts the library's ASSUMED 0.08 kWh/kg × 1,000 kg/t in `calcium-carbonate-ground-limestone-filler` (`lci/open/inorganics-gases-fertilisers.yaml`). The proxy covers unspecified fineness. Independent consumption at this cut and the drive split remain **OPEN**. Alpine's energy comparison plots several mill types but does not establish metered demand for this feed and full circuit. External drying heat is **ASSUMED zero** with evaporation into ventilation air using mill waste heat. Check the air humidity balance and seasonal feed moisture before omitting a dryer.

Enclose transfers and extract dust at the screen and silo. Check filter exhaust and fugitive losses separately. Test the rock for quartz and monitor respirable crystalline silica during handling and filter maintenance. Assess mill and fan noise at operator positions and evaluate acoustic enclosures. The dry case has no routine process effluent. A wet alternative needs a water balance covering recycle, slurry export, washdown and purge treatment for suspended fines and residual dispersant.

## Evidence needed

- **Tier 1.** Obtain a named site's matched feed and dispatch assays, size distributions and measurement methods, moisture range, throughput, reject weights and fate, dust measurements and metered electricity and fuel per dry tonne. Confirm supplier conditioning to avoid missing or double counting drying.
- **Tier 2.** Measure feed grindability, mill power and discharge size distribution, classifier partition curve and circulating load. Close fan flow and pressure drop, filter recovery and the heat and humidity balance. Validate predicted yield, both size limits and energy against a separate operating run.

The linked producer and equipment documents were read for this brief. The Ullmann chapters *Lime and Limestone* and *Air Classifying* remain unread leads. No external inventory database records were used.
