# Steel rolling from slab to hot-rolled coil

[Issue #1245](https://github.com/ChemE-as-Code/process-library/issues/1245) · P3 · trackers #174 and #306.
Unreviewed discovery brief. Deployment of this configuration is **unverified**.

## Product and boundary

Count **1 t of prime hot-rolled coil at the mill gate** after inspection. Select
cold-charged, surface-ready 200 mm continuously cast slab and sell unpickled,
uncoated 3 mm × 1,250 mm strip in coils. Dimensions and a commercial low-carbon
grade targeting 0.05 wt% C are ASSUMED. Chemistry limits, tolerances and the
customer's acceptance test remain OPEN.

Steelmaking and casting belong upstream to `iron-steel-1` [3]. Its nominal carbon
content alone cannot qualify the slab. Exclude [stainless slab](1159-stainless-steel.md),
[magnetic sheet](1637-electrical-steel.md) and [atomised powder](1672-iron-and-steel-powder.md).
Stop before pickling (no acid charge), cold reduction, annealing, temper rolling
or coating (#1246). Exclude packing, transport and scrap remelting.

## Steel balance

Follow the hot strip route in [1]. All splits below are **ASSUMED** for screening.
Track kg of slab-derived metal per functional unit. Scale entries count metal
lost to oxidation, excluding oxygen, entrained water and oil.

| Operation | Metal in (kg) | Forward (kg) | Metal leaving the line (kg) |
| --- | ---: | ---: | --- |
| Natural gas reheat furnace | 1,050 fresh slab | 1,045 | 5 furnace scale |
| Hydraulic descaling and reversing rougher | 1,045 | 1,035 | 10 scale |
| Crop shear and tandem finishing stands | 1,035 | 1,010 | 20 crop, 5 scale, 0 edge trim |
| Runout table water cooling and coiling | 1,010 | 1,010 | 0 |
| Coil inspection | 1,010 gross coil | 1,000 prime | 10 rejected coil |

Internal recycle is **0 kg (0%)**. Gross furnace charge equals fresh feed.
The 30 kg of crop and rejects leave as scrap with no recovery credit.
Prime yield from these assumed splits is 1,000 / 1,050 = **95.24%**.
Metal residual = 1,050 + 0 − 1,000 − 20 scale − 20 crop − 0 trim − 10 rejects
= **0 kg**. This closes only the metal ledger.

## Energy and direct combustion

The historical Commission survey [1] gives 1.1–2.2 GJ/t for furnace energy
(printed p. 65, Table A.3-2) and 72–140 kWh/t for electrical deformation work
(p. 67, Table A.3-4). The tables print tonnes without identifying the weighing
point. The original feed versus product convention is **OPEN**. Use these as
separate screening ranges. They do not describe a matched plant.

- **ASSUMED feed basis** for both intensities, using slab charged to the line.
  Per prime tonne, reheat fuel on a net calorific basis is
  (1.1–2.2) × 1.050 = **1.155–2.310 GJ** and roughing plus finishing drives
  consume (72–140) × 1.050 = **75.6–147 kWh**.
- If the survey tonne instead means gross rolled product, multiply by 1.010.
  This gives 1.111–2.222 GJ and 72.72–141.4 kWh per prime tonne.
- For the feed case, assume all furnace heat input comes from natural gas.
  At full oxidation [2], 56.1 t CO₂/TJ = 56.1 kg CO₂/GJ.
  Direct combustion gives (1.155–2.310) × 56.1 = **64.8–129.6 kg CO₂**
  per prime tonne, rounded. Electricity generation is outside the gate.

## Open streams

| Stream | Data needed per prime tonne |
| --- | --- |
| Water | OPEN gross circulation, makeup, evaporation and purge for furnace cooling, descaling, stands and runout table |
| Oily scale | OPEN wet mass, oil and metal assay, and split from clean scale |
| Mill sludge | OPEN solids and metal in fines exported to external water treatment, plus resulting wet sludge mass |
| Ancillary electricity | OPEN furnace fans, pumps, shear, conveyors, coiler and inspection loads |
| Other inputs and releases | OPEN lubricants, combustion air, flue gas, dust and oil mist |

Reconcile metal in oily scale, sludge and dust against the assumed losses before
adding any waste flows. Seek a campaign with slab weights, prime and downgraded
coil tickets, scrap weights and synchronised fuel and drive meters to replace
the yield and energy assumptions.

## Source register

1. European Commission, [Ferrous Metals Processing BREF](https://wetswegwijzer.nl/brefs/ferrometaalbewerking.pdf),
   December 2001, printed pp. 13–14 (hot strip layouts), p. 61 (stream overview),
   pp. 65–67 (Tables A.3-2 through A.3-4). Historical Commission synthesis under
   [EU reuse terms](https://eur-lex.europa.eu/eli/dec/2011/833/oj), Articles 2 and 6,
   excluding third-party rights. The newer JRC repository record was unavailable.
2. European Commission, [Implementing Regulation (EU) 2018/2066](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A02018R2066-20250101#page=166),
   Annex VI, section 1, Table 1, natural gas row, net calorific basis.
   EU legal text under [EUR-Lex reuse terms](https://eur-lex.europa.eu/content/legal-notice/legal-notice.html).
3. Library data, CC BY 4.0, `processes/iron-steel-1/process.yaml`, main product
   entry for crude steel. The three linked discovery briefs define adjacent products.
