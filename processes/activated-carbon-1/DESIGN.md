# Design decisions for #1461

## Boundary and evidence

The coverage register has carbon black, a different product. The issue's
#889 carbon umbrella and #903 charcoal precursor leave room for a granular
adsorbent supplier. Select sized non-caking hard coal for comparison with
the library's coal proxy. Direct granules avoid binder and extrusion.
Coconut char would change ash and carbon origin. Phosphoric activation of
wood powder needs impregnation, washing and acid recovery. Spent-bed
reactivation needs a contaminant inventory, desorption and makeup carbon.
Both variants stay outside this balance, as do solvent recovery and PSA.

* [EP0002275A1, p. 26 and Examples 6–7](https://patentimages.storage.googleapis.com/0d/d8/5e/ab573711e47519/EP0002275A1.pdf#page=26).
  Acid-treated brown coal yielded 20–25% on dry coal. The closest examples
  used highly coking eastern bituminous coal with 10% coal-tar pitch binder.
  On the dry coal/pitch mixture, Example 6 (no acid) yielded 34.0% at
  1040 m²/g and Example 7 (dilute H₃PO₄) yielded 35% at 1000 m²/g.
  Both surface areas exceed our 900 m²/g target.

  **ASSUMED dry-coal yield of 45.0%** (429.99/955) is 10 percentage points
  above the nearest open value. Retaining 60% of fixed carbon and assuming
  no screening losses favour yield. The lower surface area target may
  require less burn-off, but a binder-free non-caking coal trial is needed
  to justify the gap.

  As a sensitivity, applying 35% to dry coal alone at unchanged feed moisture
  raises as-received coal from 2.326 to 2.992 kg/kg GAC (1/(0.955 × 0.35)).
  Holding product carbon at 390/429.99 kg/kg and oxidising all other feed
  carbon raises fossil CO₂ from 3.578 to 5.56 kg/kg GAC
  ((0.80964 × coal input − product carbon) × 44/12). This isolates yield
  at constant product composition and excludes pitch.
* [Kabi et al., ACS Omega (2025)](https://doi.org/10.1021/acsomega.5c08670),
  Tables 1 and 4 and §3.1.1 via the issue's CC BY 4.0 reading notes only.
  Amarula shell burn-off varies with exposure. Its lab BET data cannot
  establish a granular coal grade.
* [Ullmann, Carbon 5, original edition](https://doi.org/10.1002/14356007.n05_n04),
  pp. 779–786 and 794–795, issue pointer only. No licensed inputs.
  References supply context and factual comparisons only.

## ASSUMED design case

European gate, 8000 h/y, ambient feeds and dry cooled product. All numerical
inputs below are screening assumptions. Per 1000 kg as received, fixed C
650 kg, volatiles 265, water 45 and inert ash 40. Dry ultimate in kg per
charge is C 809.64, H 37.50, O 62.86, S 5, N 0 and ash 40. The volatile
equivalents CH4, CO and S preserve those totals without modelling tar.
Rounded atomic weights in kg/kmol are C 12, H 1, O 16, S 32 and N 14.
Ash is conserved as a silica lump.

Indirect rotary carbonisation at 600 °C gives 690 kg/h char. A second rotary
kiln at 850 °C takes 600 kg/h steam (0.87 kg/kg char). Both operate near
atmospheric pressure. Once through, 40% of fixed C reacts exclusively to
CO and H2, consuming 390 kg/h water. No shift, catalyst or recycle.
Screened 1–3 mm granules target 900 m²/g BET, zero moisture on the model
basis and 9.30% ash. Verify hardness, leaching, moisture and adsorption
before use. Residence times, particle attrition and pore kinetics are open.

Afterburning at an assumed 1000 °C uses 20% excess dry air and complete
oxidation. All sulfur leaves as 10 kg/h SO2 without scrubbing. Carry
1 kg/h thermal NOx as NO2 and 0.01 kg/h residual ash as fine dust to
avoid assuming zero emissions pending stack measurements. These are
ASSUMED scenarios. Check sulfur control, refractory selection, CO isolation,
dust explosion protection and hot carbon ignition before sizing.

## Heat and inventory

scripts/balance.py uses ASSUMED rounded lower heats in MJ/kmol for CH4
802, CO 283, H2 242 and S 297. Recovering 55% gives 11028.56 MJ/h.
Subtract 2838.33 for steam gasification (131 MJ/kmol C), 2520 for raising
and superheating steam (4.2 MJ/kg) and a lumped 2000 for drying, pyrolysis,
solids heating and losses. Surplus 3670.23 MJ/h is rejected without credit.
No steady support fuel. Startup, temperature feasibility, NOx heat,
cooling services and heat exchanger losses need a detailed enthalpy study.
Use ideal gas enthalpies and measured char heat capacities next. This
algebraic balance has no simulator or equilibrium claim.

Per kg dry product compared with activated-carbon-coal-steam-activation
in lci/open/chemicals-feeds-b.yaml:

| Quantity | Concept | Open estimate | Reason |
|---|---:|---:|---|
| Coal kg | 2.326 | 2.2222 | 43% as-fed yield versus assumed 45% |
| Electricity kWh | 0.500 | 0.5 | Same assumption distributed as 55/80/80 kW across preparation, kiln and fans |
| Fossil CO2 kg | 3.578 | 2.8091 | More coal and 80.96% as-fed C versus 75%, with similar carbon retained per kg |

The functional unit excludes packaging, use and disposal. Market share is
assumed. Next deliverable is a measured coal assay and kiln heat inventory
before equipment sizing or any design review.

## Supply links

The strict multifunctional inventory resolves nine inputs through
`market:activated-carbon:RER`. The market buys `product:GAC`.

| Consumers | Grade limitation |
|---|---|
| glycerol-1, iodomethane-1 | Granular, with feedstock and service life still uncertain |
| hydrogen-peroxide-1 | Gas adsorption service, proxy pending vapour capacity and regeneration data |
| 4-aminophenol-1, paracetamol-1, waste-incineration-1 | Powdered, omits grinding and any switch to wood or lignite |
| pentaerythritol-1, tris-1, tris-hydrochloride-1 | Solution treatment proxy, verify powder and precursor before comparison |

No direct market exchange was found for phosgene-1, thionyl-chloride-1,
biogas-1 or terephthalic-acid-1. Mention of a bed alone does not establish
a purchased replacement rate. No consumer inventory was changed.
