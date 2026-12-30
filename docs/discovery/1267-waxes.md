# Waxes manufacture and recovery

Discovery brief for #1267 (P3). **Fully refined petroleum paraffin** gives
[candles](884-candles.md), [shoe polish](821-shoe-polish.md) and
[matches](1650-matches.md) a common upstream product to check against their
individual specifications. [Dermatologicals](946-dermatologicals.md) flags
a related gap for white petrolatum. Solid paraffin cannot fill that gap.

## Route selection

| Family and recovery route | Melting range | Industrial evidence |
| --- | --- | --- |
| Mineral, petroleum. Solvent deoil refinery slack wax and hydrofinish the recovered wax | Fully refined F58N/L/H [K], 58–60 °C by ASTM D87, maximum 0.75 wt% oil by ASTM D721 | ExxonMobil describes its own production sequence [E]. CSIR-IIP identifies Numaligarh as a commercial deoiling installation [I] designed for 50,000 t/a of paraffin wax [N]. Site capacity for this exact grade is OPEN. |
| Synthetic. Convert synthesis gas by Fischer–Tropsch synthesis and fractionate the hydrocarbons | About 45–115 °C across cuts [W], method OPEN | Supplier offering [W]. Plant scale OPEN. |
| Natural, animal. Melt drained honeycomb, filter and cast yellow beeswax | 62–65 °C by the JECFA Vol. 4 melting range procedure [B] | Plant scale OPEN |
| Mineral, fossil. Montan wax from lignite extraction (separate candidate boundary) | OPEN | OPEN |

CSIR-IIP describes the Numaligarh technology as processing waxy distillates [N].
The plant illustrates commercial scale. The balance below starts with purchased
slack wax and does not model Numaligarh.

The petroleum range specifies acceptable melting points for a grade. The
synthetic range spans different products. Neither substitutes for a congealing
point. [Polyolefin waxes](1713-polyolefin-waxes.md) covers the separate polymer
routes. Montan extraction and downstream bleaching would need their own solvent
and effluent balances.

## Proposed plant gate

The functional unit is **1 t (1,000 kg) of fully refined paraffin wax**
sold in bulk at the plant gate. Use King Honor F58N/L/H [K] as the purchasing
target for **58–60 °C by ASTM D87** and **at most 0.75 wt% oil by ASTM D721**.
Evidence linking that supplier grade to a particular refinery remains OPEN.

Buy slack wax from a refinery that separates wax during solvent dewaxing [E].
The library's `lube-base-oils-1` uses catalytic isodewaxing and exports no
slack wax. Exclude crude processing, base oil manufacture and the initial
dewaxing from this gate.

Use the commercial sequence [E] with the following ASSUMED equipment boundary.
Mix molten slack wax with solvent, cool to crystallise hard wax, filter and wash.
Recover solvent from both cake and filtrate for reuse. Export the remaining
oil-rich fraction as foots oil, subject to a buyer specification. Hydrofinish
the recovered hard wax with purchased hydrogen over catalyst, strip and send
to heated bulk storage. Exclude packaging, shipping, downstream formulation
and external waste treatment.

| Item per functional unit | Inventory status |
| --- | --- |
| Internal solvent circulation including wash | OPEN, measure gross flow and blend composition |
| Purchased solvent make-up | OPEN, reconcile vent, wastewater and product losses with stock changes |
| Purchased steam for recovery and stripping | OPEN |
| Purchased electricity for pumps, compression and chilling | OPEN |
| Cooling water and refrigeration duty | OPEN, separate thermal duty from chiller electricity |
| Purchased hydrogen | OPEN, distinguish fresh supply from recycle and purge |
| Fresh catalyst and spent catalyst to treatment | OPEN |
| Off-gas, solvent vents, oily water and filter residues | OPEN, quantify flows, compositions and destinations |

## Screening balance

ASSUMED dry mass fractions of oil are 10% in slack wax, 0.4% in finished
wax and 50% in foots oil. These illustrate a separation with some wax leaving
in the co-product. Treat all non-oil feed as wax and assume unchanged
hydrocarbon mass through finishing. This omits hydrogen uptake, light ends
and handling losses. The split cannot predict melting point.

For F kg of feed, foots oil is F − 1,000 kg. Equating oil gives
0.10 F = 0.004 × 1,000 + 0.50 × (F − 1,000).
Thus F = (500 − 4) / (0.50 − 0.10) = 1,240 kg and foots oil =
1,240 − 1,000 = 240 kg. Each oil mass is stream mass times oil fraction.
Wax is the difference.

| Calculated stream (kg per functional unit) | Wax | Oil | Total |
| --- | ---: | ---: | ---: |
| Slack wax in | 1116 | 124 | 1240 |
| Saleable wax out | 996 | 4 | 1000 |
| Foots oil out | 120 | 120 | 240 |
| Residual (in minus both outputs) | 0 | 0 | 0 |

Total and oil close by construction. Wax closes by subtraction. These are
scenario results only. Solvent, hydrogen and waste balances remain OPEN.

## Decision and next step

Keep the screening activity `paraffin-wax-slack-wax-hydrofinishing` in
`lci/open/chemicals-organics-b3.yaml` unchanged. It substitutes vacuum gas oil
for slack wax and assumes deoiling loss, hydrogen, steam heat and electricity.
The illustrative feed requirement above cannot validate those inputs.

Seek a public operating campaign with paired feed and product assays, melting
tests, foots oil sales or disposal records and measured flows for the OPEN
items above. Can the refinery assign upstream burdens between base oil and
slack wax? How should the wax plant share burdens with foots oil? Resolve
both allocations and reconcile measured mass and energy before proposing
a process entry or replacing the proxy.

Hazards, calculation maturity and review are each **not assessed**.

## Source register

| Key and source | Evidence used | Reuse terms |
| --- | --- | --- |
| K · [King Honor medium melting point paraffin wax](https://www.khonorwax.com/products/medium-melting-point-paraffin-wax/) | Fully Refined Paraffin Wax table, F58N/L/H column, melting point and oil content rows | Supplier copyright, facts only |
| N · [CSIR-IIP paraffin wax technology](https://www.iip.res.in/wp-content/uploads/2024/05/CSIR-IIP-Wax-Deoiling-Technology-for-Paraffin-Wax-Production.pdf) | Opening feed description and Commercialization of Technology section, 50 kt/a design capacity | Institutional copyright, facts only |
| E · [ExxonMobil wax FAQ](https://www.exxonmobil.com/en/wax/faq) | Wax origins, slack wax and fully refined wax production answers | Corporate copyright, facts only |
| I · [CSIR-IIP wax deoiling](https://www.iip.res.in/business-development/processing-solutions/wex-de-oiling/) | Commercial reference paragraph and crystallisation studies | Institutional copyright, facts only |
| W · [Weijia Fischer–Tropsch wax](https://www.wjwax.com/products_details/405.html) | Product description above grade table, synthesis and range across fractions | Supplier copyright, facts only |
| B · [FAO/JECFA beeswax specification](https://www.fao.org/fileadmin/user_upload/jecfa_additives/docs/Monograph1/Additive-051.pdf) | p. 1, definition and purity test | No redistribution rights assumed, facts only |
| Library · [Base oil process](https://github.com/ChemE-as-Code/process-library/blob/main/processes/lube-base-oils-1/process.yaml), [open inventory](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/chemicals-organics-b3.yaml) and briefs linked above | Process boundary, proxy inputs and downstream needs | Repository data and designs, CC BY 4.0 |
