# Air pollution control methods — wet limestone scrubbing and gypsum

[Issue #1372](https://github.com/ChemE-as-Code/process-library/issues/1372) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · P3

**Proposed discovery brief, unreviewed.** No process ID or dataset. The
[Kirk-Othmer encyclopedia](https://doi.org/10.1002/0471238961) title *Air Pollution Control Methods*
is a discovery lead only. Chapter edition, DOI and relevant sections remain **OPEN**.
All engineering evidence below comes from independent open references.

## Service and saleable output

Remove SO₂ from particulate-controlled coal boiler exhaust by wet limestone
flue-gas desulfurisation (FGD) with forced oxidation. Recover washed, dewatered
calcium sulfate dihydrate cake for sale to a plasterboard producer.

[POWER’s Pleasant Prairie retrofit account](https://www.powermag.com/pleasant-prairie-power-plant-air-quality-control-upgrade-project-pleasant-prairie-wisconsin/)
(Fig. 1 discussion, Figs. 3–4 and following reagent and product paragraphs)
documents deployment on two Wisconsin units burning pulverised Powder River Basin
coal and shipment of wallboard-quality gypsum off site. Adopt the reported design
target of **95% SO₂ removal on a 30-day rolling average** for the design coal
(0.5% sulfur). This is historical route evidence. **OPEN** for a matched
operating period are inlet gas flow, temperature, humidity, SO₂ concentration,
chloride and ash loads, achieved removal and accepted sales tonnage.

Use an **ASSUMED** buyer screen of at least 95% dihydrate in dry solids,
at most 10% free water in shipped cake and at most 200 mg chloride per kg
dry solids. These choices fall within the range of buyer limits in the
[We Energies Coal Combustion Products Utilization Handbook](https://acaa-usa.org/wp-content/uploads/free-publications/ccp_utilization_handbook.pdf#page=250),
Table 7-2. The following purity and free-moisture discussions report
97.5% average purity across two sources in 2010 and about 8% free moisture
in supplied gypsum. These observations do not constitute a paired assay for
Pleasant Prairie. **OPEN** are the buyer's test bases, limits for sulfite,
ash and particle size, and lot rejection rate.

## Boundary through filtration

- Start at the absorber gas inlet and delivered limestone stockpile. Exclude
  combustion, upstream particulate and NOₓ controls and limestone quarrying.
  Mill purchased limestone with water and feed slurry to the recirculating
  absorber. Dissolved SO₂ consumes carbonate. Blow ambient air into the slurry
  to oxidise sulfite to sulfate and crystallise gypsum.
- Include slurry pumping, agitation, mist removal, hydrocyclone concentration,
  cake washing and vacuum filtration. Return reusable liquor internally and
  bleed chloride-rich water with dissolved metals and fines to external
  wastewater treatment. Count the purge once. Treatment sludge belongs to
  that downstream operation. See the [Pleasant Prairie filing, PDF p. 38](https://pcb.illinois.gov/documents/dsweb/Get/Document-65937/PCB%2010-11%2C073009%20PetnRvw.pdf#page=38)
  for the distinction between gypsum and wastewater filter cake.
- Count supplied makeup, cooling and wash water and electricity for milling,
  pumps, incremental fan duty, oxidation blowers and filtration. **OPEN** are
  metered rates, grinding media and filter cloth replacement, and whether
  antifoam or other additives are purchased.
- Export humid treated gas with residual SO₂, carbonate-derived CO₂ and
  possible droplet carryover. Track grit, separated inert solids and rejected
  cake to recovery or disposal separately from impurities retained in sold cake.
  End at cake handover. Exclude haulage, thermal drying, calcination, mixing,
  board forming and finishing (handbook, chapter 7 immediately before Table 7-2).

## Balance per tonne of SO₂ removed

For complete oxidation and recovery, the net reaction is

    CaCO₃ + SO₂ + ½ O₂ + 2 H₂O → CaSO₄·2H₂O + CO₂

Using rounded [CIAAW standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm)
for Ca, C, O, S and H, the ideal pure CaCO₃ demand is
100.09 / 64.06 = **1.562 t** and the dihydrate yield is
172.17 / 64.06 = **2.688 t**. This includes crystal water and excludes
free moisture. Carbonate releases 44.01 / 64.06 = **0.687 t CO₂**.
At exactly 95% removal, 1.053 t SO₂ enters and 0.053 t remains in the gas.

[EPA’s wet FGD engineering report, PDF p. 22](https://archive.epa.gov/air/clearskies/web/pdf/multi102902.pdf#page=22)
reports typical gypsum operation at 1.03 mol Ca per mol sulfur removed.
[EPA’s 2024 wet FGD cost methodology, PDF p. 6](https://www.epa.gov/system/files/documents/2024-05/13527-002-wet-fgd-cost-methodology_final_march-2024.pdf#page=6)
uses that ratio and 90% CaCO₃. Applying this **ASSUMED** case gives
1.562 × 1.03 / 0.90 = **1.79 t limestone**. Actual weighed consumption
and stone assay at the reference plant remain **OPEN**. Excess reagent and
inerts cannot all enter high-purity cake without compromising its grade.

For an operating comparison, [Israel Electric Corporation’s 2022 Environmental Report](https://iecmedia.iec.co.il/media/xvjbbllr/iec-environmental-report-2022.pdf#page=89)
(chapter 4, Table 42) records 67,530 t of limestone consumed for 120,560 t
of FGD gypsum across its coal plants, or 0.560 t limestone per reported tonne
of gypsum. The table lacks matched SO₂ removal and cake moisture, so this
ratio cannot establish consumption per tonne removed at Pleasant Prairie.

For a future inventory, multiply ideal yield by the fraction recovered in
accepted lots, then divide by dry dihydrate fraction and by one minus the
wet-basis free moisture fraction to obtain shipped mass. **OPEN** are the
solids split and a matched sulfur and water balance.

## Prospective LCI

Use one tonne of SO₂ removed at the stated gas duty and removal target as
the treatment functional unit. Integrate inlet and outlet SO₂ mass flows
over the same period and normalise purchased inputs, emissions, wastes and
accepted cake by their difference. Record cake quality and dry equivalent.
Whether the service and saleable gypsum share burdens or gypsum displaces
another supply remains **OPEN**. No allocation, substitution credit or
publication decision is proposed.
