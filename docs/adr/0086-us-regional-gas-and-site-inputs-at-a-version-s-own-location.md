# 0086. Give US gas supply the location codes of the eGRID grids, and link a located open activity's site inputs at its own location

- **Status:** Proposed, 2027-01-02
- **Deciders:** the owner, on the pull request
- **Scope:** the open background (`lci/open/natural-gas-us.yaml`, `scripts/open_gas_us.py`) and the LCI
  pipeline (`scripts/build_lci.py`)

## Context

#3164 asks for natural gas supply per US region and for the eGRID electricity activities (#3163) to link
to it. Two things stood in the way.

1. **The regions do not match.** eGRID subregions follow the power system and cross state lines. Gas
   production, fuel use, trade and EPA's state inventory are per state. Census divisions and EIA's gas
   regions are groups of whole states, so neither nests in eGRID nor the other way round.
2. **The link went to the default site.** An open activity's input that follows the site was built at
   `default_site_location`. The US-ERCT grid therefore burned German gas in the database as built, and in the
   openLCA and ecoSpold exports. Only an install at US-ERCT corrected it.

Options for the regions:

- **(a) Gas regions as parents of the eGRID subregions** in `lci/regions.yaml`. The schema holds countries
  of two letters in one region each, and a subregion such as US-RFCW would have to go to one gas region
  although its plants stand in two (East and Midwest). Rejected.
- **(b) A gas version at each eGRID code**, weighted over the states. The existing site rule then links it,
  with no change to the hierarchy, the schemas, the installer or `egrid.yaml`. Chosen.

## Decision

1. `natural-gas-supply` has a version at the code of every eGRID subregion of the lower 48 states
   that burns gas. It is the mean of the gas of the states where the subregion's plants stand, weighted by their
   gas-fired generation (eGRID PLNT23). Five more versions (`US-EIA-*`) are EIA's storage regions, weighted
   by gas delivered to consumers. The `US-` prefix lets both fall back to US (ADR 0059).
2. A subregion whose supply the sources do not describe gets no version and falls back to US. The reason is
   in `natural-gas-us-factors.yaml` (`omitted_subregions`): Alaska and Puerto Rico.
3. The build links an input that follows the site, of an open activity exported per location, at **that
   activity's own location**, up the region hierarchy, then the entry's fallback (`_at_own_location`).
   Activities with one location, Atlas plants and proxies keep the default site.
4. The installer is unchanged: `install(location=X)` moves every site input to X (ADR 0059, decision 4).

## Consequences

- In the full open build the rule changes the links of 75 activities, all of `egrid.yaml` (25 subregions
  at three voltages), and no other result. US-ERCT at medium voltage goes from 0.401 to 0.392 kg CO2e per kWh.
- In an install at another location, for example DE, the US-ERCT grid still takes that location's gas. Nothing
  in such an install uses that grid; one install is one region.
- The regional versions rest on EPA and EIA data, the US version on Climate TRACE. The mean of the
  lower 48 states is 0.28 kg CO2e per m3 against 0.37, so moving a site from US to a subregion changes the
  source as well as the place.
- EPA allocates most gas system emissions to states by activity (wells, production). Only some production sources
  use GHGRP Subpart W data by basin, so differences in practice between basins are mostly not seen. EPA plans
  more GHGRP data in later editions.
- **Production emissions of oil and gas together are split by energy**, as in the country versions. EPA's own
  split gives all emissions of oil wells to oil, which leaves North Dakota's associated gas with almost
  none: 1 of 72 kt of methane in 2022. Operators in the Williston
  Basin reported 68 kt to GHGRP Subpart W for 2023 (production, gathering and boosting; EPA's 2023 data
  summary, its CO2e read at GWP 25).
- Full mixing of the gas in each state is ASSUMED, as is the US mean production intensity for imports, which are
  64 % of the gas of US-NWPP.

## Evidence

- Issues #3164 and #3163 (children of #3151).
- `scripts/open_gas_us.py`, `lci/open/sources/natural-gas-us-factors.yaml`, `scripts/build_lci.py`
  (`_at_own_location`).
- Tests: `tests/test_open_gas_us.py`, `tests/test_build_lci.py`
  (`test_an_open_version_takes_its_site_inputs_at_its_own_location`).
