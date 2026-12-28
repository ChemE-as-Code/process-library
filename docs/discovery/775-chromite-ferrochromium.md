# Chromite beneficiation and high-carbon ferrochromium

[Issue #775](https://github.com/ChemE-as-Code/process-library/issues/775) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P2.
No process ID reserved. Maturity and review unassessed.

## Two product gates

- **Beneficiation** starts with mined chromite ore. Crush and screen, recover
  saleable lump where possible, and gravity-concentrate and dewater fines.
  End at separately assayed lump and concentrate, accounting for tailings and
  water. Report yields on dry ore. Mining stays upstream.
- **Smelting** starts with saleable concentrate. Pelletise and preheat it,
  charge coke and quartz, and tap metal and slag from a closed AC submerged-arc
  furnace. Stop before casting. The product is **one tonne of molten high-carbon
  ferrochromium**, ASSUMED 52 wt% Cr, 6 wt% C and 42 wt% Fe, ignoring minor elements.

Start with **smelting**. Erwee et al. give paired electricity and recovery
ranges for this charge preparation. Starting at the concentrate gate avoids
inferring mine yield from furnace recovery. Lump bypasses this pellet route.

## Electricity and gas

Erwee et al. report 3,100–3,400 kWh/t alloy and 83–88% Cr recovery for the
closed AC case with preheated pellets. Use the midpoint **3,250 kWh/t tapped
alloy** (ASSUMED at the furnace transformer primary). The precise source
meter location remains unverified. Pelletising, preheating and gas cleaning
are inside the smelter, but their auxiliary electricity remains unquantified
and separate from this figure. Exclude beneficiation and upstream coke production.

ASSUMED steady operation burns all cleaned CO as pellet preheater fuel on site,
without flaring, export or an avoided-fuel credit. Count its combustion inside
the smelter. Supplemental fuel demand awaits a heat balance. The solids balance
assumes dry, binder-free pellets without prereduction.

## Screening balance

All masses below are kg per tonne tapped. The recipe and partition assumptions
are **ASSUMED**, with rounded atomic masses Cr 52, Fe 56, O 16 and C 12.
Represent the spinel by oxide equivalents. Ignore dust, moisture, volatiles,
silica reduction and carbon in slag.

1. Charge 2,250 concentrate containing 900 Cr₂O₃, 562.5 FeO and 787.5 other
   oxides, plus 150 quartz flux, 360 coke (90% fixed carbon, balance ash)
   and 6 consumed carbon electrode (pure C equivalent).
2. To make 520 Cr, reduce 520 × 152/104 = 760 Cr₂O₃.
   Cr recovery is 760/900 = **84.4%**. To make 420 Fe, reduce
   420 × 72/56 = 540 FeO. Retain 60 C in the alloy.
3. For Cr₂O₃ + 3 C → 2 Cr + 3 CO and FeO + C → Fe + CO, the removed
   oxygen is (760 − 520) + (540 − 420) = 360. It consumes
   360 × 12/16 = 270 C, giving **630 CO** before combustion.
4. Slag contains 140 residual Cr₂O₃ equivalent, 22.5 FeO, 787.5 other
   oxides, 150 flux and 36 ash, totalling **1,136**.

Furnace inputs 2,250 + 150 + 360 + 6 = **2,766**.
Outputs 1,000 alloy + 1,136 slag + 630 raw gas = **2,766**.

For carbon attribution, assign all dissolved carbon to coke and all electrode
carbon to gas (ASSUMED). With CO + ½ O₂ → CO₂, reductant emissions are
(360 × 0.90 − 60) × 44/12 = **968 kg CO₂**. Electrode oxidation adds
6 × 44/12 = 22 kg, giving **990 kg direct CO₂/t alloy**. Across the smelter,
2,766 + 360 combustion oxygen = 1,000 alloy + 1,136 slag + 990 CO₂.
Air inerts cancel. CO is internal here. Electricity supply emissions remain separate.

## Library interfaces

Use `metallurgical-coke` from `coke-oven-1` and `electricity` from
`power-generation-1` after checking coke analysis and supply mix. Reuse
`silicon-dioxide`, `carbon-electrode`, `carbon-monoxide`, `air` and
`carbon-dioxide`. Proposed slugs are `chromite-ore` (lump grade),
`chromite-concentrate`, `chromite-tailings`, `ferrochromium` (high-carbon
grade) and `ferrochromium-slag`.

Check alloy acceptance before linking to steelmaking (`iron-steel-1`) or
the electrolytic route in [chromium metal #1472](1472-chromium-metal.md).
Compare furnace accounting with [ferronickel #1623](1623-ferronickel.md),
keeping the alloy grades and kiln duties separate.

## Open points

- Obtain paired ore and product assays, size splits, gravity recovery and water recycle.
- Verify tap chemistry, Fe recovery, slag liquidus, entrained metal and electrode
  losses against one plant campaign. Check whether the assumed flux is adequate.
- Reconcile power meters, pellet heat demand, gas composition and flare records.
  Quantify captured dust, Cr(VI), scrubber purge and slag treatment before inventory work.

## Source register

- [USGS, Mineral Commodity Summaries 2026, Chromium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-chromium.pdf).
  Public domain. Industrial commodity scope and distinction between ore and alloy.
- [Cusano et al., EU Non-Ferrous Metals BREF (2017)](https://publications.jrc.ec.europa.eu/repository/handle/JRC107041).
  Ferroalloys section for furnace and emission-control scope. © European Union
  2017, reproduction permitted with source acknowledgement subject to third-party rights.
- [Erwee et al., Fluxing of South African chromite ore with colemanite, INFACON XV (2018)](https://www.pyrometallurgy.co.za/InfaconXV/0041-Erwee.pdf).
  Tables I–II for oxide reporting and furnace benchmarks. No open licence
  identified. Factual comparisons only.
- [JSAIMM (2017), chromite pre-oxidation feasibility study](https://scielo.org.za/scielo.php?pid=S2225-62532017000500010&script=sci_arttext).
  Introduction for lump separation and gravity upgrading of fines only.
  Licence unverified. No prereduction performance transferred to this case.
