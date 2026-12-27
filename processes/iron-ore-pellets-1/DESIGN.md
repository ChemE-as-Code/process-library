# Iron-ore pellets · design decisions for #1614

Unreviewed concept, per tonne of dry screened product at a generic EU plant.
Annual capacity, availability and site are open. No plant or inventory is defined.

## D-001 · Product and battery limits

The iron-steel entry in [coverage](../../coverage.yaml) includes sintering and
downstream ironmaking. [iron-steel-1](../iron-steel-1/process.yaml) (#659)
buys fluxed pellets at 66 wt% Fe. Its sinter circuit does not make these balls.
Keep beneficiation through filtration with #1615. Start with delivered wet
filter cake and end after cooling and product screening, before shipping,
reduction (#1054) or steelmaking. Keep one pellet entry with blast furnace
grade first. A future direct reduction case needs its own gangue limits,
binder dose and reduction tests before sharing the equipment basis.
Issue overlap was checked against the links supplied in #1614 only, including
#1055 as a related issue. No child issues proposed.

The [open background activity](../../lci/open/steel-feeds.yaml) already supplies
iron-ore-pellets globally. A later verified inventory could replace its assumed
1.02 kg ore/kg pellet and implicit loss with a concentrate link, oxygen gain,
additions and measured rejects. Replace its assumed natural-gas furnace heat
mapping (424 MJ/t) with metered fuel and efficiency, and its 21.25 kWh/t
midpoint and assumed voltage with site power data. Avoid counting upstream
ore preparation or furnace combustion twice. The estimates below leave that
activity unchanged.

## D-002 · Route and operations

EPA pp. 11.23-5–6 and BREF p. 191 guide the comparison.

- Select a travelling grate. One supported bed passes through drying,
  preheating, oxidative firing and cooling. This avoids transferring hot
  partially hardened balls and accommodates gas firing and cooler air return.
  Screen and recirculate fired hearth pellets to protect the grate.
- A grate-kiln separates grate preheat, rotary firing and annular cooling.
  Independent kiln speed offers residence control but adds hot transfers
  and a separate cooler to model.
- A shaft uses ascending gas through descending balls. Retain for smaller
  magnetite cases flagged in #1614 pending evidence on capacity, bed
  permeability and sticking.

Check cake fineness before optional regrinding. Mix with powdered bentonite,
ground limestone for basicity and trim water as needed. Ball on a disc
(drum alternative), screen, return undersize and break oversize back to
the mixer. Dry and fire accepted balls in air. EPA p. 11.23-5 gives
1290–1400 °C for several minutes as a taconite comparison. Establish zone
profiles, pressure drop and strand speed experimentally. Recover cooler air
to hot zones. Enclose transfers, filter dust and dedust the exhaust bleed
before discharge. Test collected solids and fired fines before recycling.
Reuse solids mixing, screening, recycle splits, fans, burners and heat
recovery models across cases. Ball growth and bed heat transfer need calibration.

## D-003 · Screening balance

All choices here are ASSUMED. Use 10 wt% cake water, dry concentrate
95 wt% Fe3O4 and 5 wt% inert gangue, 6 kg dry retained bentonite
(within BREF Table 4.1) and 20 kg pure CaCO3 per tonne. The roughly 2%
flux addition follows the EPA p. 11.23-5 range of 1–10%, above the EU
sample's limestone use. Assume complete oxidation and calcination, no
binder ignition loss, trim water or net solids purge, and complete drying.
Internal screen returns cancel at steady state. No catalyst or competing
reaction is modelled.

Using rounded atomic masses Fe 56, O 16, Ca 40 and C 12, in kg per tonne:

- 4 Fe3O4 + O2 → 6 Fe2O3 adds 32/(4 × 232) kg oxygen/kg magnetite.
- CaCO3 → CaO + CO2 retains 20 × 56/100 = 11.20 kg and vents 8.80 kg CO2.
- Dry concentrate D = (1000 − 6 − 11.20)/(1 + 0.95 × 8/232)
  = 951.63 kg, within the BREF ore range of 935–965 kg/t if on a dry basis.
- Wet cake = D/0.90 = 1057.36 kg. Oxygen uptake = 31.17 kg.
  Excluding combustion and unchanged gas, inputs 1057.36 + 6 + 20 + 31.17
  equal outputs 1000 + 105.74 water vapour + 8.80 CO2 to rounding.
- Iron = D × 0.95 × 168/232 = 654.65 kg. At 65.47 wt% Fe the product
  falls short of the steel case. Revisit concentrate grade and flux after
  measuring silica and binder chemistry. Size cut, CaO/SiO2, crushing
  strength, abrasion, reducibility and swelling limits remain open.

## D-004 · Energy and emissions

BREF §4.2.2.4 links the low end of 186–662 MJ/t to magnetite oxidation
and heat recovery. ASSUMED external fuel at that endpoint, treated as
lower heating value, gives 186/50 = 3.72 kg CH4 equivalent/t at an
ASSUMED 50 MJ/kg. For CH4 + 2 O2 → CO2 + 2 H2O this adds
3.72 × 44/16 = 10.23 kg fossil CO2/t separately from carbonate CO2.
Confirm energy accounting before adding electricity or applying efficiencies.
BREF Table 4.1 gives plant power equivalent to 54/3.6 to 99/3.6 =
15–27.5 kWh/t. Use (15 + 27.5)/2 = 21.25 kWh/t as an ASSUMED proxy
for the line including induration fans. The indurator share is unknown.

Track stack and fugitive dust, SO2 from feed and fuel sulphur, NOx,
CO and both CO2 sources. Quantify filter purge, any scrubber sludge and
water discharge. No saleable co-product assumed. Review dust exposure,
burner isolation, hot solids, refractory and grate wear before equipment selection.

## D-005 · Next decision

Seek human review of grade, capacity and boundary before a block flow
diagram with recycle and utility interfaces. Obtain paired assays, moisture,
screen splits, fuel and power meters, gas flows, steam and cooling water
needs and strand productivity. Use ideal gas and solid heat capacities
with formation enthalpies and water evaporation. No liquid extraction is
expected. Obtain oxidation kinetics and pellet strength data before a
zone balance. No automatic progression to detailed design.

## Evidence and reuse

- [US EPA AP-42, fifth edition, February 1997](https://www.epa.gov/sites/default/files/2020-10/documents/c11s23.pdf),
  §§11.23.2–3, pp. 11.23-5–7, read selectively for taconite practice and emissions.
- [Remus et al., JRC EUR 25521 EN, 2013](https://doi.org/10.2791/97469),
  Table 4.1 p. 188 and §4.2.2.4 p. 191 read for EU benchmarks.
  Selected facts with attribution only. No rights assumed over third-party tables.
- [Ullmann's, Iron, 1, pub6](https://doi.org/10.1002/14356007.a14_461.pub6),
  §2.1.1.5 pp. 15–18, discovery citation from #1614 only.
  No independent access or reuse of chapter content.
