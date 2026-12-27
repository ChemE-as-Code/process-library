# Design decisions

Triethylaluminium by two-step hydroalumination, candidate issue
ChemE-as-Code/process-library#1432. Concept stage, assumed basis, unreviewed.
One entry per decision; numbers live in `process/*.yaml`. Built 2026-12-10 (cheme-as-code 1.14.0)
and brought to the library conventions 2026-12-16 (cheme-as-code 1.17.0).

## Source register

Facts are restated in our own words; no table, figure or text is copied. The patents are supporting context for the loop concept: no flowsheet number of this entry is taken from them (the flowsheet values are the article's example or ASSUMED). Ullmann-derived numbers
carry the article's DOI and section.

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | Ullmann's Encyclopedia of Industrial Chemistry, Aluminum Compounds, Organic, DOI 10.1002/14356007.a01_543 | Sec. 2.3.1 pp. 590-591, Fig. 1 (process example); Sec. 2.3.2-2.3.6 pp. 591-594 (other routes) | read | reaction equations, conditions, example slurry, unit sequence; hazards and handling (Sec. 2.2.2 p. 589, Sec. 4 pp. 600-601) |
| SRC-2 | Schering AG, US 3,960,912 (1976), open patent | examples and description | key passages checked against the patent text (quoted sentences for every figure listed here); not read in full | cross-check of the loop concept: a hydriding stage of 80-180 C and 50-250 atm (examples about 125-130 C, 130-150 atm), an olefin stage of 60-140 C at 1-20 atm, 70-85 % of the olefin-stage product recycled to the hydriding stage, 3-50 mol % hydride in that product, a residual hydride of about 0.2-1.4 wt % and 3.9 wt % tributylaluminium in the final TEA of the three-stage variant (11.5 wt % in a two-stage comparison); no solvent: the alkyl itself is the medium |
| SRC-3 | Continental Oil Co, US 3,293,274 (1966), open patent | description | key passages checked against the patent text; not read in full (its scanned body text has gaps in two ranges; the bounds are taken from claims 5 and 6) | hydriding zone 90-150 C (preferred 105-125 C; the range from claim 5), 500-3000 psig, 2 mol alkyl : 1 mol Al : 1.5 mol H2, optional hydrocarbon diluent; olefin zone 60-150 C (both bounds from claims 5 and 6; the body text is garbled), preferred 90-115 C, at about atmospheric pressure, hydride and olefin equimolar, essentially quantitative |

## D-001 Route (2026-12-10)
Decision: the continuous two-step hydroalumination of the article's process example (Fig. 1) is the
base case, because it is the only route in the article with plant-scale numbers (a 3.8 m3 reactor
and a 1.5 m3/h slurry feed). Other routes are in the article without numbers usable for a balance
and are not modelled: aluminium + ethyl chloride, then sodium reduction (batch patent example of
0.095 m3; the most economical route to trimethylaluminium); alkylaluminium chlorides from TEA with
HCl or AlCl3; displacement from triisobutylaluminium; aluminoxanes.

## D-002 Capacity (2026-12-10)
Decision: the plant size follows from the article's example: 1.5 m3/h of slurry. ASSUMED slurry
density 0.82 kg/L (paraffin, TEA about 0.8-0.85, aluminium powder 2.7 at 7 wt%) gives 1230 kg/h.
Result: 53 kg/h fresh aluminium, 225 kg/h TEA (about 1.8 kt/a at 8000 h/a) in 395 kg/h of
solution. The article gives no market-scale plant size (not published); a larger plant is a
scale-up of this basis.

## D-003 Boundary and components (2026-12-10)
Decision: feeds are aluminium powder, hydrogen, ethylene and paraffin make-up; the product is TEA
in paraffin solution (the article allows distilling pure TEA from a higher-boiling carrier, not
modelled). The 0.1 wt% Zr of the aluminium powder (taken as of the powder, ASSUMED reading) is a
promoter in make-up quantity and not carried (cutoff). The paraffin cut (bp 177-260 C) is one
pseudo-component, n-tridecane (C13H28, ASSUMED). Diethylaluminium hydride has no boiling point in
materials.yaml (no source found).

## D-004 Reactions and loop (2026-12-10)
Decision: HYDRID (4 TEA + 2 Al + 3 H2 -> 6 Et2AlH, Eq. 4 of the article) with conversion of TEA
0.8119, and ETHYL (Et2AlH + C2H4 -> Et3Al, Eq. 5) with conversion 1.0 (stated: ethylene added to
react with all Al-H).
The article says 83 wt% hydride "in the stream flowing from the reactor". With 48 wt% paraffin in
the slurry that cannot be 83 wt% of the whole stream, so ASSUMED: 83 wt% of the aluminium alkyls
(DEAH + TEA). That fixes the TEA conversion (0.8119) at the slurry's TEA content. With this
conversion only 61 % of the aluminium fed is consumed per pass. The article does not say what
happens to the excess powder: ASSUMED a filter (F-201) after the second flash returns all of it
to the slurry; the loop then also needs a make-up of paraffin only to replace what leaves with the
product.
The loop is solved by two torn streams (recycled solution S12 and recovered aluminium S15) and
three design specifications (given by the article's slurry: 7 wt% Al, 45 wt% TEA; slurry rate
1230 kg/h) that vary fresh aluminium, the recycle split and the paraffin make-up.
Not modelled (article: to be minimised, no amounts): hydrogenation of ethylene to ethane and
carboalumination to butyl groups; residual Al-H in the product; the hydride's thermal reversal.

## D-005 Excesses and flashes (2026-12-10)
Decision: hydrogen is fed with 25 % excess over consumption (flash b removes 20 mol % of the
hydrogen fed), ethylene with 5 mol % of the feed flashed off in drum d: both ASSUMED
(design specifications `h2-excess`, `c2h4-excess`). The flashes are complete separations of free
gas (no dissolved gas, no entrainment). The flashed gas leaves the boundary (hydrogen recovery
or recycle outside is not modelled). Pressures: reactor effluent 10 500 kPa(a) (ASSUMED
margin on the article's 10 MPa hydrogen partial pressure), flash b 3000 kPa(a) (given), drum d
and ethylene feed at 3000 kPa(a) (ASSUMED).

## D-006 Energy and utilities (2026-12-10)
Decision: energy streams for the compressor, the reactor heating, the flash cooler and the
ethylation cooling are declared to utility terminals but carry no duty (the article has none,
heats of reaction are not given and there are no vetted property data). The steam level (LP, 450
kPa(a)) is a placeholder: it cannot heat a 405 K reactor and must be replaced (hot oil or
higher-pressure steam); cooling water 25/35 C is ASSUMED.

## D-007 Simulator: not simulated in DWSIM (2026-12-16)
Decision: this entry stays on `cheme process propagate` and the balance of `process/flowsheet.yaml`;
no `simulation.yaml`, no DWSIM run. Reasons, in the order of weight:
(1) the open `chemicals` package knows triethylaluminium only with a sourced boiling point (466 K), critical
constants and an acentric factor without a traceable source (checked 2026-12-16; not validated
against measurements), and has no entry for diethylaluminium hydride, the intermediate of the loop; the
alkyls are also associated (dimers) in the liquid, which no cubic equation of state captures;
(2) the slurry holds a metal
powder, a solid, and the hydriding is a gas-liquid-solid reaction at 10 MPa hydrogen partial
pressure, outside what a conversion reactor with an equation of state can validate; (3) the
decisive quantities of the flashes (hydrogen and ethylene dissolved in the alkyl-paraffin
solution at 3 MPa) need solubility data that are not in the article or the patents read; (4) the
article gives no heats of reaction or utilities, so a simulation would only reproduce our own
assumptions with false precision. A DWSIM run would be a placeholder, not evidence. What would
change this: measured or published vapour pressure and gas solubility of TEA and DEAH, then a
Peng-Robinson or SRK package with user-defined compounds and fitted binaries for H2 and C2H4
(ADR 0113: record the package limits).

## D-008 Hazards and handling (2026-12-16)
The alkyls ignite spontaneously in air and react violently with water (SRC-1, Sec. 2.2.2 and
2.2.4, p. 589). The article recommends a nitrogen blanket with moisture below 3.5 mg/m3 and
oxygen below 0.001 vol % (Sec. 4, p. 600), warns against chlorinated solvents, and gives the
transport classes UN 3051 for alkylaluminiums and UN 3052 for alkylaluminium halides (Sec. 4,
p. 601). The flowsheet carries no inert-gas blanket, flare or quench; the P&ID and the
HAZOP of a pyrophoric service are the work of basic engineering. The use of 5 mol % excess
ethylene and 25 % excess hydrogen (D-005) puts flammable gas in the flash drums at 3 MPa:
the vent must go to a closed system.

## ASSUMED values (list)
1. Slurry density 0.82 kg/L, so the 1230 kg/h slurry and the capacity (D-002).
2. Reading of the 83 wt% as share of the aluminium alkyls, so TEA conversion 0.8119 (D-004).
3. Aluminium filter and return of all excess powder (D-004).
4. Zr taken as 0.1 wt% of the aluminium and not carried; carrier as C13H28 (D-003).
5. Hydrogen excess 25 %, ethylene flash 5 mol % of feed, complete flashes (D-005).
6. Reactor effluent pressure, drum d and feed pressures, all feed temperatures, feed purities (D-005).
7. Utility levels (D-006).

## Open items needing sources beyond the article
- I-01 TEA continuous process data: the patent cited by the article (ref. 36), Ullmann "Ziegler
  Processes": recycle ratio, yields, by-product (ethane, butyl groups) amounts, product purity,
  hydriding residence time. SRC-2 gives orders of magnitude (3.9 wt % tributylaluminium, 0.2-1.4
  wt % residual hydride in a three-stage loop) that the balance here does not carry.
- I-02 Heats of reaction, utilities and a heating medium for 132 C service; pure-component data
  of the alkyls (Table 1 of the article is partly garbled in the text extraction).
- I-03 Handling of excess aluminium powder and the solids (filter, slurry pumping).
- I-04 Registry: `triethylaluminium` was added with this entry (PubChem CID 16682930);
  diethylaluminium hydride has no registry entry (an intermediate, not a feed or product). The
  carrier is mapped to the closest registry entry `kerosene`.
- I-05 The article's other routes and products (TMA, alkylaluminium chlorides, MAO) need other
  sources (patents, Albemarle and Tosoh literature).
- I-06 No LCI (`lca.source: none`, deliberately): the article and patents give no energy data (heating medium at 132 C, compressor duty, cooling), so an inventory would be only the mass flows of aluminium, hydrogen, ethylene and carrier with every background a gap. An LCI needs a sourced energy balance first, then Atlas links for hydrogen, ethylene and aluminium.