# Biochemical engineering — recovering fermentation CO₂

[P3 candidate #873](https://github.com/ChemE-as-Code/process-library/issues/873) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

Keep biochemical engineering as a class of operations. The
[textbook preview](https://api.pageplace.de/preview/DT0400.9780429633539_A37400649/preview-9780429633539_A37400649.pdf#page=39)
and Ullmann articles on [processes](https://doi.org/10.1002/14356007.b04_381.pub2),
[components](https://doi.org/10.1002/14356007.w04_w03) and
[bubble columns](https://doi.org/10.1002/14356007.b04_275.pub2) are discovery
leads for reactor design. They establish neither a customer specification nor
deployment of the recovery case below.

## Existing coverage and demonstrated scale

The library already separates product cases such as `lactic-acid-1` and
`monoclonal-antibody-1`. Both `bioethanol-1` and `bioethanol-sugarcane-1`
describe washing and venting fermentation gas in their process.yaml summaries.
The missing operation is merchant recovery after that wash. In the corn case
the available stream is `VENT`. The dryer exhaust `STACK` is separate.

Only one production route is in scope. At Airgas Carbonic in Blissfield,
Michigan, the adjoining ethanol works supplied part of its scrubber exhaust
to an operating liquid CO₂ and dry ice plant. During the November 2014 emissions
test, plant records averaged **15.17 ton/h of CO₂ flow** across three hour-long
runs at maximum routine conditions. This is the reported process rate in the
original units. The saleable liquid fraction and sustained annual output are
**OPEN**. See the [Bureau Veritas test report hosted by Michigan, executive
summary, §§1.1 and 2.1–2.2, Table 2-1](https://www.egle.state.mi.us/aps/downloads/SRN/N8207/N8207_TEST_20141119.pdf).

## Recommended reference boundary

Use the corn ethanol vent as the upstream interface for **bulk beverage-grade
liquid CO₂**. This choice pairs a named library stream with a demonstrated
industrial recovery operation. The following evidence comes from distinct
sites and suppliers.

- **Purchased feed.** The [Cardinal Ethanol–EPCO purchase agreement, definitions
  of CO₂ Gas and Liquid CO₂ and §3](https://contracts.justia.com/companies/cardinal-ethanol-llc-2939/contract/703193/)
  documents buying raw ethanol-plant byproduct gas for liquefaction. Start at
  the recovery plant inlet after the host wash. **OPEN** whether the library
  vent meets a buyer's inlet limits for moisture, oxygen and organic impurities.
- **Recovery.** Follow the Michigan report §2.1 through inlet cooling and
  condensate removal, compression with cooling, a separate water wash,
  chilling, drying and sulfur removal on carbon. Include liquefaction and
  bulk storage. Account separately for condensate, spent media, stripped
  wash water to sewer and air-stripper exhaust. Keep ethanol production,
  dry ice conversion, delivery and carbonation outside the boundary.
- **Outlet.** End at liquid loadout after quality release. The [supplier's
  beverage-grade certificate, p. 4](https://us.nipponsanso.com/wp-content/uploads/2022/05/Grade-Specifications-Liquid-Carbon-Dioxide.pdf#page=4)
  requires at least 99.9 vol% CO₂ and at most 20 ppmv water vapour among
  other tests. Require the full certificate criteria. **OPEN** whether the
  Michigan plant met that grade.

**OPEN before modelling.** Obtain matched inlet and released-liquid analyses
and flow records, the refrigeration and purge configuration, losses, power,
net water demand and media replacement records. The test's scrubber flow
alone cannot establish net consumption. Reconcile diverted gas with the
host vent before assigning emissions or coproduct burdens. No recovery
yield, avoided-emission credit or inventory is assumed here.
