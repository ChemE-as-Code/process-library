# Thermomechanical market pulp

## Scope and evidence

This unreviewed screening concept represents GLO in 2024 to match the FAOSTAT
market year. One hour represents one air-dry tonne (ADt). No simulator was run.
All page and table references below refer to Suhr et al., European Commission
JRC, [Pulp, Paper and Board BREF](https://doi.org/10.2791/370629), 2015,
chapter 5, as documented in the [discovery brief](../../docs/discovery/1132-mechanical-and-sulfite-pulping.md).
The historical energy observations predate the market year.

CTMP is more typical of traded pulp. We chose TMP because the brief provides
a separate refiner load, mill electricity and steam recovery for this route.
Section 5.1.4 (p. 493) reports a market example. Drying extends the usual
integrated mill boundary to bales. The FAOSTAT share combines routes without
weights for groundwood, CTMP and semi-chemical production. TMP can therefore
only proxy that share. In particular it omits chemical impregnation and
bleaching. Zero chemical dose follows from the unbleached grade. Cleaning
agents, packaging and volatile emissions remain OPEN.

## Mass per ADt

ASSUMED 950 kg dry screened softwood is a rounded feed near the middle of
Table 5.1 (p. 487). Yield is 900/950 = 94.74%, within 93–97.5%.
ASSUMED equal water and wood masses follow the wet chip convention in
kraft-pulp-1. CHIPS and MOIST describe one delivery. The dry mass alone
drives the background. The refiner returns condensed process vapour to
stock, so the net transfer to finishing is 1,900 kg.

ASSUMED 5,000 kg fresh wash water gives about 14% solids before pressing,
a single dilution step without modelling circulating filtrate. Pressing to
an ASSUMED 50% solids for a simple equal-mass cake gives 900 kg fibre and
900 kg water to drying. Evaporating 800 kg leaves 100 kg in the bale.
Water closes at 950 + 5,000 = 5,050 + 800 + 100 kg. All 50 kg dry losses
go to raw wastewater (5,100 kg total), including fines and dissolved wood.
Table 5.5 (p. 504) suggests 50–80 kg COD before treatment per ADt.
COD measures oxygen demand and is additional information on the same load.
The library links generic external treatment by mass. Load-specific sludge
and resulting emissions remain OPEN. No discharge
of untreated solids to the environment is assumed.

## Energy per ADt

Table 5.13 (p. 517) gives 2,110 kWh refining within 2,350 kWh for newsprint
pulp. Of the remaining 240 kWh, retain wood handling (50) and washing
and screening (50). Omit bleaching (75), bleach chemical preparation (5)
and bleached stock screening (35), together 115 kWh, and the power boiler
(25). This unbleached route has no boiler. Use the 150 kWh dryer load
from Table 5.15 (p. 518) as an ASSUMED proxy for drying and finishing.
Pressing and baling have no separate allowance. P2 is thus 250 kWh and
purchased electricity totals 2,360 kWh. Only the 2,110 kWh refiner load
is comparable to Table 5.10 (p. 516), which gives 1,800–3,600 kWh per
oven-dry tonne, or 1,620–3,240 per ADt.

Table 5.15 provides a whole dried mill comparison. The non-integrated
Finnish CTMP mill buys 1,800 kWh/t including drying, 560 below this
estimate. TMP refining alone exceeds that total by 310 kWh. Chemical
pretreatment in CTMP limits direct comparison of refining loads.

Of 7.596 GJ drive input, ASSUMED 2.520 GJ (700 kWh thermal, 33.2%)
reaches the dryer as steam heat, near the midpoint of the Swedish and
Finnish cases (1.5 and 3.45 GJ, Table 5.14, p. 518). The other 5.076 GJ
heats chips and water, supplies internal preheating and leaves as low-grade
heat and losses. At ASSUMED 2.1 MJ/kg useful condensation heat for a
low-pressure loop, 1,200 kg steam circulates and returns per ADt.
At 50% press solids only 800 kg evaporates. ASSUMED specific consumption
of 3.15 MJ/kg allows roughly 2.3 MJ/kg for vaporisation and 0.85 MJ/kg
for warming stock and losses. This requires 2,520 MJ, using all recovery.

Table 5.15 reports 5,600 MJ/ADt for drying, supplied by 2,700 MJ recovered
steam and 2,900 MJ boiler heat. At our specific consumption that duty
would evaporate 1,778 kg, equivalent to about 32% inlet solids for the
same bale. This is an illustrative calculation, not a reported Finnish
press dryness. At our assumed press dryness the Finnish duty would mean
7 MJ/kg evaporated. The base case therefore depends on both effective
pressing and low dryer losses. If drying needs 5,600 MJ with our recovery,
external heat rises from zero to 3,080 MJ/ADt. Actual cake solids, dryer
efficiency and the supplemental heat source remain OPEN.
Steam quality and temperature approach need verification. No supplemental
heat is modelled. Equipment envelopes and spacing are ASSUMED reservations
to separate refining, drying and bale access, without equipment sizing.

## Carbon and allocation

Under the [system model](../../docs/system-model.md) the bale bears all
burdens. Bark stays upstream with debarking, rejects are waste, steam stays
internal and there is no export or avoided-product credit. WOOD is a dry
mass lump. For any common carbon fraction c, 950c kg biogenic carbon enter,
900c leave in pulp and 50c go to treatment. No sequestration credit or
direct fossil combustion is claimed. Electricity and chip supply carry
upstream impacts separately. Carbon uptake and eventual oxidation are
unresolved in this screening inventory.

## Family (2027-01-02)

`process.yaml` `families: [pulp]` (NACE Rev. 2 17.11, mechanical pulp; ISIC Rev.4 1701),
replacing the placeholder `bio-based-chemicals` (20.14) that made the Atlas count the mill as a
chemical plant (ADR 0084, ChemE-as-Code/website#187). Its two KPIs moved unchanged from
`benchmarks/bio-based-chemicals.yaml` to `benchmarks/pulp.yaml`.
