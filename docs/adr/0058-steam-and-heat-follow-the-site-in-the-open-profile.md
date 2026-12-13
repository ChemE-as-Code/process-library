# 0058. Steam and heat follow the site: per-country steam markets from open fuel statistics

- **Status:** Proposed, 2026-12-13
- **Deciders:** the owner, as the library's maintainer (drafted by an agent session for #1750; the
  choices below are recorded for review)
- **Scope:** the LCI pipeline (`scripts/build_lci.py` `load_open_background` and `Linker.open_link`),
  the mappings schema (`open_target.site`), the open background files `lci/open/steam.yaml` and
  `lci/open/steam-boilers.yaml` with their generator `scripts/open_steam.py`, the technosphere
  entries `heat-from-steam`, `fuel-oil` and `steam-boiler-*` of `lci/mappings.yaml`. Builds on
  [ADR 0052](0052-open-background-profile-as-a-build-variant.md) (decision 4, the site).

## Context

`install(location=...)` relinks grid electricity and natural gas to the plant's country. Steam did
not follow: the unit proxies `steam-mp` and `steam-heat-kwh` convert to the technosphere entry
`heat-from-steam`, whose licensed activity is fixed at `RER`, and whose open counterpart was one
activity through the library's natural-gas boiler. A plant installed for CN got a Chinese grid and
European (or all-gas) steam, although for many chemicals steam is as large a driver as electricity.

ADR 0052 lets only an entry with `location: site` have an open activity per location. The entry
`heat-from-steam` cannot take that location: in the default build it names a licensed activity that
exists at one location.

## Decision

1. **An `open:` target may follow the site although the licensed activity does not.** The target
   field `site: true` (with `activity:` and a required `fallback:`) makes the build treat the entry as
   one that follows the site for its open target: one version per location, code
   `open:<id>:<location>`, `atlas location rule: site`, the installer's `_site_version` choosing the
   version at the install location, else the fallback with a warning in the install report. The
   default build ignores the field (`tests/test_build_lci.py`
   `test_a_fixed_entry_follows_the_site_when_its_open_target_says_so`).
2. **Default (licensed) profile: steam stays `RER`.** ecoinvent has the market for heat from steam in
   the chemical industry for Europe and a rest of world version only; there is no clean country
   mapping, and a country activity of another process (heat from natural gas, coal) would change
   the meaning of the entry (a market of industrial steam). `steam-mp` and `steam-heat-kwh` therefore
   link the same background activity as before in the default build; the site-following steam is the
   open profile's. Recorded as a limit in `docs/regionalisation.md`, section 3.
3. **Boilers** (`lci/open/steam-boilers.yaml`, generated): per kWh of heat from steam, for hard coal,
   fuel oil and wood chips (fuel input at the boiler efficiency and net calorific value, combustion CO2,
   CH4 and N2O from the IPCC 2006 Vol 2 Table 2.3 defaults, biogenic CO2 not emitted) and an electric
   boiler (grid electricity at an ASSUMED 99 % efficiency). Efficiencies are the steam reference values
   of Commission Delegated Regulation (EU) 2015/2402 Annex II (from 2016: coal 83 %, fuel oil 80 %,
   biomass 81 %, gas 87 %). Fuel supply chains are the existing open entries (`hard-coal`,
   `wood-chips`, the site's `natural-gas-m3`, `electricity`) and one new, `fuel-oil-supply` (DESNZ 2026
   well-to-tank, OGL v3.0). **The natural-gas boiler is the library's `utility-steam-ng-boiler`**,
   linked by the markets as a dataset input, not duplicated. **Gas CHP is not modelled**: it is
   multi-output, its heat share depends on a plant's electrical efficiency that no open statistic
   gives, and the cut-off model credits no co-product; the system model's exergy rule (ADR 0056) would
   apply to a future CHP utility. Boilers carry climate-change flows only, as the grid mixes do.
4. **Steam markets** (`lci/open/steam.yaml`, generated, `heat-from-steam` per MJ, one version per
   location): the heat of each boiler type is its fuel energy in the statistic times its efficiency,
   normalised to 1. Statistics: Eurostat `nrg_bal_c` 2024 final energy consumption of the chemical
   and petrochemical industry (industry where it burns under 1000 TJ) for the EU members and the EU;
   US EIA MECS 2018 chemicals for the US; US EIA International Energy Outlook 2023 industrial
   delivered energy 2022 for 11 countries, 3 regional tables applied to countries (stated per market)
   and the world (`GLO`, the fallback). Electricity, purchased derived heat and non-renewable waste
   are left out of the statistics, so the electric-boiler share is 0; refinery gas and LPG count as
   gas. ASSUMED: the fuel mix of industrial energy use is the mix of steam. Biases are stated per
   market: the IEO industrial figures include feedstock liquids (oil share too high) and coal for
   coke and steel (coal share too high).
5. **China and India** have no open national sector statistics read in this session (UN Energy
   Statistics Database data cannot be fetched automatically, the national yearbooks have no clear open
   licence; IEA is licensed); they take the EIA IEO country tables above, which are public domain.
   Countries without a market (for example `TR`, `TW`) take `GLO` through the fallback and the install
   report says so.
6. **Generation.** `scripts/open_steam.py --check` (in the test suite) fails when the two files are
   stale; the statistic extracts are committed in `lci/open/sources/steam-*.csv` with the factors and
   provenance in `steam-factors.yaml`.

## Consequences

- Installing one steam-using dataset for DE and for CN gives different steam (gas-based versus about
  60 % coal), the open install report naming the used version or the fallback.
- The open steam is no longer natural-gas-only: German and French steam come out near the gas boiler,
  Polish and Chinese steam above it.
- The default (licensed) profile does not regionalise steam: a plant installed for CN with ecoinvent
  keeps European steam. A country mapping would need activity names that are not verified here.
- Shares are fuel statistics of industrial energy use, not of steam raising: a steel or cement coal
  use inflates the coal share of an economy-wide table (CN, IN, RU), and a market without a chemical
  breakdown uses industry. No distribution loss, no co-generation, no heat credit, no non-climate
  categories.
- The IPCC factors and calorific values are single published figures that were not re-read against
  the PDF in this session; a reviewer should check them.
- Benchmarks of steam-heavy datasets change in the open variant only; they are not re-run here (the
  open variant has no impact method in the library).

## Evidence

#1750; `lci/open/steam.yaml`, `lci/open/steam-boilers.yaml`, `lci/open/sources/steam-factors.yaml`,
`scripts/open_steam.py`, `tests/test_open_steam.py`, `tests/test_build_lci.py`; attributions in
`lci/open/NOTICE.md`.
