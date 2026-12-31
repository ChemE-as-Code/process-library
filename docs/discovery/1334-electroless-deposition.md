# Electroless deposition of nickel–phosphorus on steel

Discovery brief for [#1334](https://github.com/ChemE-as-Code/process-library/issues/1334), P3.
**Unreviewed.** Maturity is not assessed. No process ID is reserved.
Deployment of the selected formulation at production scale is unverified.

## Service and route choice

The customer supplies low-carbon steel parts and buys **1 m² of accepted coated
surface at 25 µm nominal thickness and 8 wt% P in the deposit**, as plated.
These are ASSUMED order specifications within the commercial thickness range [A]
and near the middle grade studied on steel [B]. Count all wetted faces to be
finished. Assume full acceptance and no post-plating bake for this screening case.

| Variant | Demonstration and scale | Decision |
| --- | --- | --- |
| Mid-P | Steel specimens averaging 7.1 wt% P [B]. Commercial service [A]. Annual area OPEN. | Select for general industrial work. The citrate/acetate route [B] uses the reductant identified by the library supplier [D]. |
| High-P | Steel specimens averaging 10.3 wt% P [B]. Commercial offering [A]. Annual area OPEN. | Reconsider for a corrosion-specific order [A]. It would need its own bath chemistry and P uptake balance. |

[Metal surface finishing #1089](1089-metal-surface-finishing.md) covers aluminium
anodising and provides context for common cleaning operations. Count steel preparation
here once. [#1335](https://github.com/ChemE-as-Code/process-library/issues/1335)
covers externally powered electroplating. Here hypophosphite supplies reducing
power at the catalytic surface. No electroplated strike is included.

## Gate to gate

The proposed line combines the service sequence [A], bath chemistry [B] and
bath ageing evidence [C]. Equipment choices and waste routing are ASSUMED.

- Rack, alkaline clean, water rinse, activate in hydrochloric acid and rinse.
  Send spent cleaner, acidic liquor, dissolved iron, oils and wash water to
  segregated treatment. Steel production and machining are upstream.
- Immerse successive racks in a heated, circulating, filtered acid bath.
  Purchase nickel sulfate hexahydrate, sodium hypophosphite monohydrate,
  sodium citrate, sodium acetate, stabiliser package and caustic. Analyse and
  replenish nickel and reductant, correct falling pH and replace evaporated
  water. Monitor phosphite buildup and unwanted deposition on equipment.
- Drain over the tank, rinse, dry, inspect and return coated parts. Collect
  nickel-bearing rinses separately for pH adjustment, precipitation and
  filtration. Export sludge and residual water to specialist treatment.
  Send exhausted bath containing nickel, hypophosphite, phosphite, sulfate,
  additives and complexants separately for off-site treatment. Export spent
  filters and cleaning residues as waste. No saleable co-product or recovery credit.
- Purchase water, heat and electricity for the line including pumps, drying
  and extraction. Vent hydrogen and water vapour through the extraction system.
  Mist losses and abatement requirements are OPEN.

## Screening calculation per functional unit

All scenario inputs and rounded molar masses below are **ASSUMED**.
Results are calculated over a complete bath campaign prorated by accepted area.
The ledger covers Ni and P only. Ignore substrate contributions, filter retention,
mist, rejects and plate-out elsewhere.

Deposit volume = 1 m² × 25 µm = 25 cm³. At 8.0 g/cm³ this gives 200 g alloy,
184 g Ni and 16 g P. Use 58.7, 31 and 106 g/mol for Ni, P and
NaH₂PO₂·H₂O respectively. Thus deposited amounts are n = 3.1346 mol Ni
and p = 0.5161 mol P.

Use **8 metal turnovers** before disposal, counting plated Ni divided by initial
Ni inventory [C]. Maintain the initial 184/8 = 23 g Ni and assume 23 g
hypophosphite-P in the working bath per unit. Start without phosphite.
Assume cumulative net drag-out takes 1 g Ni, 1 g hypophosphite-P and
8 g phosphite-P as concentration rises. Replace the active losses. Assume
90% of dragged Ni and none of the P enter rinse sludge. Complexation makes
that capture fraction an important measurement gap.

For electron accounting, oxidation of hypophosphite to phosphite releases
two electrons per P. Ni²⁺ reduction takes two per Ni, reduction of P(+I)
to alloy P(0) takes one per P, and proton reduction takes two per H₂.
Assume **4 mol hypophosphite consumed per mol Ni deposited**, i.e. 25%
utilisation against the ideal one-for-one Ni reaction. This lumped model
assigns all remaining electrons to gas evolution.

- Phosphite formed = 4n − p = 12.0222 mol, carrying 372.69 g P.
  Bath hydrogen = 4n − p − n − p/2 = **8.63 mol H₂**. Acid cleaning gas is OPEN.
- Reacted reductant carries 4n × 31 = 388.69 g P. Including initial fill
  and drag replacement, purchase (388.69 + 23 + 1) × 106/31 =
  **1.411 kg monohydrate**. Nickel purchases supply 23 + 184 + 1 = 208 g Ni.
- Bath heat is **OPEN** pending tank inventory, temperature history, exposed
  area, evaporation, rack loading and idle time.

| Campaign stream | Ni (g) | P (g) |
| --- | ---: | ---: |
| Purchased salts including first fill | 208 | 412.69 |
| Deposit | 184 | 16 |
| Spent bath | 23 | 364.69 as phosphite + 23 as hypophosphite |
| Drag-out to rinse treatment (internal) | 1 | 9 |
| Sludge leaving | 0.90 | 0 |
| Treated rinse leaving | 0.10 | 9 |
| Bath residual, purchases less deposit, spent bath and drag-out | 0 | 0 |
| Gate residual, purchases less deposit, spent bath, sludge and treated rinse | 0 | 0 |

Closure follows from the assumed splits. It does not validate the discharge quality.

## Library interfaces

Checked producer folders under `processes/`, keys in `lci/mappings.yaml`
and activities under `lci/open/`.

| Flow | Foreground | Mapping and open background |
| --- | --- | --- |
| Sodium hypophosphite | `sodium-hypophosphite-1` supplies 47.9 wt% solution on a monohydrate basis [D]. The trade buys solid monohydrate. | No dedicated mapping or open activity found. Crystallisation and drying or qualification of direct solution feed with a water adjustment remain OPEN. |
| Nickel sulfate hexahydrate | No dedicated producer found | No dedicated mapping or open activity found. Source plating-grade salt separately. |
| Wastewater | `utility-wwtp` is a possible downstream interface after acceptance testing | `wastewater` via `wastewater-kg` to `wastewater-treatment` and open `wastewater-treatment.yaml` cover generic treatment. Keep concentrated bath and metal sludge outside that proxy. |

Before entry obtain a production reference with accepted area per campaign,
thickness tolerance, measured density and P assay, adhesion and bake requirements,
bath analyses through discard, salt and additive purchase records, reductant
utilisation, gas measurements, rinse volumes and carryover, waste assays and
treatment destinations. Verify treatment yield, utility metering and supplier
grade compatibility before scaling.

## Source register

Only independently phrased facts are used. No third-party text, figures,
tables or licensed database values are incorporated.

| Key | Material read | Use and limits |
| --- | --- | --- |
| A | [US Chrome, electroless nickel](https://www.uschrome.com/electroless-nickel/), thickness, process steps, phosphorus types and substrate FAQ | Commercial claims only. Grade discussion uses ambiguous bath percentages, so film assays come from B. |
| B | [Coatings 14, 648](https://www.mdpi.com/2079-6412/14/5/648), abstract, introduction and §2 | Experimental compositions and reagent identities only. No extrapolation of heat-treated wear results. |
| C | [WO1999039023A2](https://patents.google.com/patent/WO1999039023A2/en), description of acidification, orthophosphite and Nickel-Turnover definition | Patent facts only. Its regeneration scheme is excluded. |
| D | [Supplier design](https://github.com/ChemE-as-Code/process-library/blob/main/processes/sodium-hypophosphite-1/DESIGN.md), consumer cross-reference and D-003 | Repository boundary and grade, CC BY 4.0. |
| E | [Kirk-Othmer](https://doi.org/10.1002/0471238961), Electroless Deposition, and [Ullmann](https://doi.org/10.1002/14356007.a09_125), Electrochemical and Chemical Deposition | Issue metadata only. Ullmann §10.3 is the catalytic route pointer. Chapter access and Kirk-Othmer edition, chapter DOI and sections remain OPEN. No encyclopedia design data used. |
