# Gas DRI and electric melting

## D-001 — Product and route

One tonne of liquid crude steel at tap. ASSUMED 2 Mt/a DRI at 8000 h/a
for an industrial module with maintenance downtime, with heats averaged
across the shop. Cold transfer avoids assuming a distance or credit for hot
charging. ASSUMED scrap makes up 20% by gross DRI plus scrap mass to test
the low end of the high-DRI charge class in Kirschen et al. Table 2.

[Lüngen and Schmöle 2022, pp. 4–6](https://vdeh.de/media/luengen_dri_ecic_2022.pdf)
describe the MIDREX external catalytic reformer and shaft gas recycle.
CO and H2 strip oxygen from descending pellets. The reformer uses
returning CO2 to convert methane. Keep that loop inside DR1. Exclude the
Energiron zero-reformer alternative because moving reforming into the shaft
would require a separate gas and thermal basis.

## D-002 — Shaft and reformer

[IEAGHG 2024-02, PDF p. 63, Table 8, NG-DRI+EAF](https://ieaghg.org/publications/2024-02%20Clean%20Steel%20An%20environmental%20and%20technoeconomic%20outlook%20of%20a%20disruptive%20technology.pdf)
gives 9.5 GJ gas and 110 kWh per tonne DRI. The study charges hot DRI at
600 °C. ASSUMED transfer of both shaft rates to cold discharge isolates
the change in melting power. Cooler auxiliaries remain OPEN. The model
requires 1.366 t pellets/t DRI against the study's 1.42 t/t. Pure hematite
with little gangue and no fines losses favours a lower ratio.
The gas rate matches the lower end of the 9.5–10 GJ/t Midrex energy
interval in [Lüngen and Schmöle 2022, PDF p. 5](https://vdeh.de/media/luengen_dri_ecic_2022.pdf).
ASSUMED pure methane at rounded 50 MJ/kg LHV for consistency with the
library gas proxy. The rate includes firing.

Both the [DRI discovery note](../../docs/discovery/1054-direct-reduced-iron.md)
and the [open steel inventory](../../lci/open/steel-routes.yaml) use
10.5 GJ/t DRI for reduction and firing. This case keeps IEAGHG's
9.5 GJ/t with its 110 kWh/t so both inputs describe the same plant case.
At 0.88 t DRI/t steel, the higher rate would add 17.6 kg methane and
about 48 kg direct CO2 per tonne of steel (17.6 × 44/16), holding
carbon retention fixed.

[Remus et al., JRC Iron and Steel Production BREF, §10.1, Table 10.2, p. 524](https://mepr.gov.ua/wp-content/uploads/2024/04/IS_Adopted_03_2012-2.pdf)
lists a natural gas shaft and reformer for Midrex. Its 10.5 GJ/t product
is labelled energy input without a separate gas breakdown.

[Kirschen, Hay and Echterhof 2021](https://www.mdpi.com/2227-9717/9/2/402),
Table 1, sites B and D, motivates an ASSUMED round DRI assay of 2% C,
3% gangue as silica and 88% metallic Fe by mass. Close with 7% FeO to
give 94.2% metallisation on iron atoms. Infer dry hematite pellets by
conserving Fe and gangue. All methane hydrogen leaves as water and carbon
beyond pickup as CO2. Oxygen removed from ore offsets combustion air.
ASSUMED dry stoichiometric air (21 mol% oxygen, balance nitrogen) omits
argon and excess draft for both stacks. Water includes any condensate
as vapour equivalent. Formal reactions R1–R6 use O2 to account for oxygen
transfer. They imply no free oxygen intermediate in the reduction shaft.
Molar masses follow the scrap shop's IUPAC 2021 basis.

## D-003 — Arc shop

Reuse the melting, oxygen injection, carbon addition and off-gas burnout
of [the scrap shop](../electric-arc-furnace-steel-1/DESIGN.md) D-004 to D-007.
Retain its ASSUMED 2.5 kg electrode/t and S1 metallic Fe and C fractions
(93.9% and 0.46%). Lump the remaining scrap into silica for slag loading,
an ASSUMED upper proxy including dirt and rust. Drop downstream ladle and
caster loads. ASSUMED no gas burners because DRI heats can operate without
gas (Kirschen Table 2). Treat injection carbon and electrodes as pure C
and lime as CaO to isolate the main reactions.

ASSUMED 97% total iron recovery allows oxide loss while targeting the
published 87–92% gross metallic charge yield (calculated 90.9%).
The net reaction reduces part of the incoming FeO. Remaining oxide and
all flux and gangue form slag. ASSUMED 0.2% tap carbon represents low
carbon steel before trimming. Carbon above retention consumes lance oxygen
to CO and hood air to CO2. No credit for recovered heat.

Kirschen Table 2 checks per tonne tapped are all **inside** by construction.
Choose 600 kWh near the middle of 530–680 for cold charging, 59 kg lime
near the top of 27–60 to bind silica, and 9 kg carbon near the bottom of 8–17
because DRI supplies carbon. Oxygen demand of 32.57 kg is about 22.8 normal
m³ (ideal gas at 0 °C and 1 atm), inside 20–35 if volumes are normal.

Slag basicity (CaO/SiO2 by mass) is 59/38.81 = 1.52, below the
1.8–2.1 conventional range discussed by Kirschen et al. on p. 2.
Lumping scrap residuals and DRI gangue into silica depresses the ratio.
Check actual charge assays, MgO saturation and lining wear before using
the lime rate for equipment sizing.

## D-004 — Inventory and evidence limits

ASSUMED European high voltage supply matches the scrap comparison.
Use lime-1 and asu-1 by mass, ignoring lime impurities and delivery
pressure. Shared hard coal, electrode, gas and pellet proxies omit
grade differences. iron-ore-pellets-1 has no dataset. Scrap carries
collection and sorting under cut-off. ASSUMED inert landfill gives no
slag credit pending leach data. ASSUMED 30 years follows the scrap study
for comparability and does not add capital goods.

[Worldsteel 2023, p. 3](https://worldsteel.org/wp-content/uploads/Sustainability-indicators-report-2023.pdf)
reports 1.37 t CO2/t cast for DRI-EAF in 2022. Its route aggregate and
cast boundary preclude testing direct tap emissions against that value.

The [IEA 2020 roadmap](https://www.iea.org/files/eb0c8ec1-3665-4959-97d0-187ceca189a8/Iron_and_Steel_Technology_Roadmap.pdf)
reports 17.1 GJ final energy and 1.0 t direct CO2 per tonne for gas DRI-EAF
(pp. 42–43). Its boundary includes agglomeration and casting. Here gas
and electricity alone total 10.87 GJ/t (167.201 × 0.050 + 696.8 × 0.0036).
The narrower gate, scrap dilution and exclusion of solid carbon from
that subtotal limit comparison. Direct CO2 of 0.497 t/t reflects the
modelled carbon inputs and steel retention. Neither comparison validates
the design.

The [Midrex brochure](https://www.midrex.com/wp-content/uploads/MIDREX_NG_Brochure_4-12-18.pdf)
returned HTTP 404. Licensor confirmation remains OPEN.
