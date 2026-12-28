# Lithium recovery from brines and mineral concentrates

**Unreviewed discovery brief** for [#794](https://github.com/ChemE-as-Code/process-library/issues/794)
under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).
No process ID reserved. Maturity unassessed.

## Reference case — Silver Peak technical lithium carbonate

Choose this operating Nevada brine route because SRK reports the separation sequence,
plant recovery, consumables and product specification for the same site. The functional
unit is **one metric tonne of packaged technical product**, excluding packaging mass.
Use the minimum 99.00 wt% Li₂CO₃ assay (SRK Table 16-1, p. 168) as the ASSUMED
shipment composition, with no Li in the balance of the solids.

From wellfield discharge, evaporate brine in solar ponds and harvest crystallised
salts. Treat concentrated brine with slaked lime and soda ash to remove magnesium
and calcium. Heat the clarified liquor and add soda ash to precipitate lithium
carbonate. Concentrate the slurry in cyclones, vacuum filter, wash, dry with propane
and pack. Return mother liquor to the ponds and wash filtrate to precipitation.
Exclude the separate hydroxide operation (SRK §§14.1–14.2, pp. 142–148).

### Screening balance

All quantities below are calculated per functional unit unless identified as inputs.
The molar masses follow the repository carbonate conversion in
`lci/open/inorganics-gases-fertilisers.yaml`.

- Product contains 990 kg lithium carbonate equivalent and
  990 × (2 × 6.940 / 73.888) = **185.97 kg Li**.
- SRK §14.3 (pp. 148–149) uses 78% plant recovery and about 0.54% Li
  in pond concentrate. Thus 185.973 / 0.78 = 238.43 kg Li enters the plant,
  or about 44.15 t concentrate on an ASSUMED mass fraction basis.
- ASSUMED pond delivery to the plant equals 50% of fresh wellfield Li,
  including the effect of internal returns. This rounded scenario replaces
  the grade-dependent model in SRK §14.3 pending a matched wellfield assay.
  Fresh feed is 238.43 / 0.50 = **476.86 kg Li**. Raw brine tonnage is OPEN.
- At steady inventory the external balance in kg Li is
  **476.86 feed = 185.97 product + 290.89 net losses** (39% overall recovery).
  The plant difference of 52.46 kg includes recycle. If R kg Li returns to
  ponds, plant losses are 52.46 − R and pond losses are 238.43 + R.
  The split among retained brine, salt entrainment, seepage and waste sludge
  is OPEN. Seasonal inventory changes would also affect observed closure.

SRK §14.4 gives site consumption per tonne produced. Apply those rates directly
to the technical product (ASSUMED same denominator). Allow **2.5 t soda ash**
across purification and precipitation and **0.81 t lime**. The reaction
2 Li⁺ + CO₃²⁻ → Li₂CO₃ requires one mole of soda ash per mole of recovered
carbonate for precipitation alone. Reagent purity, lime hydration basis and
the soda split are OPEN.

The same section gives **90–130 m³ fresh water** and **160 gal propane**.
Electricity in kWh/t is OPEN pending matching production and operating hours
to the power data in SRK Table 15-2. Diesel intensity is OPEN.

Harvested salts go to storage (SRK §15.2.2). Magnesium hydroxide and calcium
carbonate sludge leave with wastewater for playa disposal (§14.2). Other
outputs include evaporated water and dryer exhaust. No saleable by-product
is established here. Apply `single-output` with all burdens on carbonate and
no residue credit. If salt sales are demonstrated, first subdivide, then
test physical allocation applicability before the price-based choice between
mass and economic allocation in [system model §2](../system-model.md#2-multi-functionality).

## Separate commercial route — Greenbushes spodumene concentrate

Start at crushed hard-rock ore feed and end at separated spodumene concentrate
and tailings. Size classification directs coarse material to dense medium
separation and fines to flotation (SLR §§10 and 14). Screen one dry tonne of
SC6.0 concentrate at ASSUMED 6 wt% Li₂O, or 60 kg Li₂O calculated. Exclude
mining, calcination, acid roasting and conversion to carbonate or hydroxide.
OPEN for a selected plant and production period are ore assay, grade-specific
yield and recovery, moisture, tailings losses, reagents, water, power and
allocation among grades. No brine inputs or recoveries transfer to this route.

## Interfaces and next step

Checked `processes/soda-ash-1` for sodium carbonate and `processes/lime-1`
for quicklime. Resolve slaking water and the reported lime basis before linking
quicklime. `processes/sulfuric-acid-1` would serve a downstream acid roast
outside both boundaries. The open screening activities `lithium` in
`lci/open/feeds-w8c.yaml` and `lithium-carbonate-by-its-lithium` and
`lithium-hydroxide-by-its-lithium` in `lci/open/inorganics-gases-fertilisers.yaml`
are proxies. Adding them to the foreground product would double count supply.
The [metal brief](1643-lithium-metal.md) starts at dry LiCl. Conversion to
chloride and dehydration remain outside both briefs.

**Next deliverable** — reconcile one Silver Peak operating year in a Li and
water balance worksheet using wellfield flow and assay, pond inventory change,
mother liquor return and shipped assay. Compare net recovery with the scenario
above before sizing any equipment.

## Source register

- [SRK for Albemarle, Silver Peak technical report, February 2025](https://www.sec.gov/Archives/edgar/data/915913/000091591325000024/exhibit964silverpeak2024.htm).
  Partly read, particularly §§14–16 and the tables cited above.
- [SLR for Albemarle, Greenbushes technical report, February 2026](https://www.sec.gov/Archives/edgar/data/915913/000091591326000018/ex961greenbushes2025trs.htm).
  Partly read, §10 p. 10-1 and §14.2.2.3 p. 14-8.
- Both SEC filings are publicly readable. No open reuse licence assumed.
  Only attributed facts and original calculations used. Repository interfaces
  read selectively under the library data licence (CC BY 4.0).
  USGS commodity statistics and Ullmann are discovery pointers only,
  unread for this balance. No licensed inventory values used.
