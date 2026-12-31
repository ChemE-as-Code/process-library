# Colorants for plastics — PE1371 black masterbatch

**P3 · unreviewed** discovery brief for [#1311](https://github.com/ChemE-as-Code/process-library/issues/1311)
under #174 and #306. The saleable product is **Cabot PLASBLAK PE1371**,
a pellet concentrate for colouring plastics such as agricultural film.
The gate is release of accepted pellets before bagging. The customer buys
concentrated pigment dispersed in resin and supplies the remaining polymer
when making film.

## What the sources establish

- The [Kirk-Othmer chapter record, 4 December 2000](https://doi.org/10.1002/0471238961.0315121502050502.a01)
  identifies the broader subject of colour and performance in plastics.
  Edition and relevant full-text sections remain **OPEN**. No design data
  come from the encyclopedia.
- [Cabot's grade sheet](https://www.cabotcorp.com/~/media/files/product-datasheets/datasheet-plasblak-pe1371pdf.pdf)
  identifies the pigment and carrier. Its typical values do not establish
  lot acceptance limits. Independently, [EP 2058356 A1, paragraph 0013](https://data.epo.org/publication-server/rest/v1.1/patents/EP2058356NWA1/document.pdf)
  describes about 40 wt% carbon black as conventional for a concentrate.
- [Cabot's Pepinster plant](https://www.cabotcorp.com/company/worldwide-locations/europe-middle-east-and-africa/belgium-pepinster/)
  manufactures black masterbatches in Belgium. This establishes commercial
  production of the product family. **OPEN** whether that site makes PE1371
  or uses the sequence below.

## Selected boundary

1. Receive purchased P-type carbon black and low-density polyethylene
   (LDPE) pellets. Weigh and premix them with any separately purchased
   additives. Pigment production, resin polymerisation and additive
   manufacture are upstream.
2. Meter the premix into a twin-screw extruder, melt the LDPE, disperse the
   pigment and vent the melt. [Barbosa et al. (2022), experimental methods](https://doi.org/10.1590/0104-1428.20220039)
   demonstrate premix feeding and twin-screw compounding in LDPE at 30 wt%
   black (300 kg black per tonne of experimental concentrate). Their
   measured dispersion and flow results apply to those test blends.
   Performance at the higher commercial loading remains **OPEN**.
3. Extrude strands, cool, remove surface water and cut into pellets.
   [Coperion, Black and Finely Dispersed, p. 31](https://www.coperion.com/media/2736/2015_black-masterbatches_kunststoffe-international-6-7-2015_en.pdf)
   describes strand cutting for black masterbatch in polyester. Transfer
   to LDPE, a recirculating water bath and pellet screening are **ASSUMED**.
   Check pigment content, dispersion and melt flow before release.
   Packaging, transport, dilution and film extrusion are outside the gate.

## Material reconciliation

Basis **1,000 kg of accepted dry pellets**. Interpret the grade sheet's
typical 40% as a mass fraction. Let A be the kg of separately added
ingredients retained per tonne. The sheet does not resolve a dispersant
or stabiliser package.

| Retained component | kg per tonne | Evidence |
| --- | ---: | --- |
| P-type carbon black | 400 | Calculated from Cabot's nominal loading |
| LDPE carrier | 600 − A | Calculated by difference |
| Separate additives | A | **OPEN** identity and dose |
| Total | 1,000 | 400 + (600 − A) + A |

A binary screening case (**ASSUMED** A = 0) gives 400 kg pigment and
600 kg LDPE. Any additive replaces equal carrier mass at fixed loading.
No measured PE1371 batch analysis or plant yield is available here.

At steady inventory, fresh purchases of each component equal its retained
mass plus its share of net losses. Count clean compatible rejects returned
to the feeder as internal recycle only. **ASSUMED** no saleable co-product.
Track the following streams separately to avoid assigning pellet composition
to pigment-rich dust.

- Collect feed dust at transfer points. Record discarded collector solids,
  uncaptured particulate and extruder vent emissions separately.
- Send unreworked startup purge, fines and failed pellets to solid waste.
  Rework eligibility, quantities and final disposal routes are **OPEN**.
- Purchase electricity for drives, heating, extraction, pumping and drying,
  and water for bath makeup and cleaning (**ASSUMED** utility supply).
  Recirculated water stays inside. Account for evaporation, separated
  solids and residual solids in blowdown and washwater sent to treatment.

Keep deployment of this specific route **unverified** pending a grade-linked
line description. To calculate gross purchases and utility demand, obtain
a campaign record covering fresh charges, rework, accepted output, waste
and emissions by component, metered electricity and water, and wastewater
flow and solids content. These rates remain **OPEN**.
