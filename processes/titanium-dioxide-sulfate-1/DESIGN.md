# Sulfate pigment design decisions

## D-001 Product and boundary

ASSUMED 100 kt/a at 8000 h/a for the requested scale with maintenance downtime.
The batch front end is time averaged. The LCA uses an ASSUMED 25-year service
life for a long-lived mineral plant and 2026 as a generic reporting year.
[USGS MCS 2025, Titanium and Titanium Dioxide](https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-titanium.pdf),
Domestic Production and Use, reports five US pigment facilities in 2024.
That context establishes neither their route nor this capacity.

The [European Commission LVIC-S BREF (2007)](https://eipie.eu/wp-content/uploads/2025/06/lvic-s_bref_0907.pdf),
§§3.3.2.1–9, supports the sequence and choice of anatase. The
[chloride concept](../titanium-dioxide-1/DESIGN.md) stops at collected raw oxide.
Carry its bag collection approach into steam micronisation (§3.3.2.9).
Choose an uncoated grade to avoid prescribing a customer-specific coating.
ASSUMED no net seed or additives, complete disaggregation and capture.
Crystal control, particle size and pigment performance remain OPEN.

## D-002 Material model

Use pure FeTiO3 equivalent to isolate the iron burden. ASSUMED all iron
ferrous, complete reaction and perfect dry separations for a lower bound
on ore demand. No scrap reduction, gangue, retained liquor or wash losses.
Molar masses sum conventional atomic weights (g/mol, H 1.008, O 15.999,
S 32.06, Ti 47.867, Fe 55.845, Ca 40.078). The net reactions used in
[scripts/balance.py](scripts/balance.py) are

    FeTiO3 + 2 H2SO4 → TiOSO4 + FeSO4 + 2 H2O
    FeSO4 + 7 H2O → FeSO4·7H2O
    TiOSO4 + 2 H2O → TiO2·H2O + H2SO4
    TiO2·H2O → TiO2 + H2O
    CaO + H2SO4 + H2O → CaSO4·2H2O

ASSUMED 25% excess acid to leave free acid through dissolution and place
fresh consumption within BREF Table 3.36. S2 is the 98.5% supply from
[sulfuric-acid-1](../sulfuric-acid-1/), before dilution. S3 combines water
for adjustment into the BREF §3.3.2.2 digestion range (80–95%) and later
cake dissolution. Set net water by ASSUMED 22% acid after hydrolysis
(within §3.3.2's 20–25%). Per mole Ti, seven waters leave in copperas
(§7.5.1.4.1), and digestion water offsets hydrolysis demand. The monohydrate
is an ASSUMED bookkeeping basis for variable precipitate hydration.
These are ideal splits, particularly iron removal from dilute liquor.
Solubility, intermediate concentration and evaporation duties are OPEN.
The cooling duty for crystalliser C101 is also OPEN.

Neutralise all 1.5 mol residual acid per mol Ti with quicklime to avoid an
acid recycle and expose the gypsum burden. Count active CaO only and
correct upstream demand by the CaO fraction in [lime-1](../lime-1/) S9.
Impurity fate is OPEN. Hydrate decomposition releases water only by
element balance. Fuel combustion belongs to supplied gas heat. IPCC 2006
Vol. 3 ch. 3 is OPEN (access challenge), so no IPCC factor is used.

## D-003 Energy

ASSUMED historical EU section means (BREF Table 3.39) as proxies pending
heat and drive balances. Aggregate electricity across all sections, steam
across front end and finishing, and assign front-end gas to calcination.
Treat thermal inputs as delivered heat. Omit additional finishing gas
(no wet coating dryer) and treatment heat (no acid concentration).
Full finishing steam may overstate milling alone. The 27.9 GJ/t total
falls inside the site range by construction of this screening estimate.
See [benchmarks](../../benchmarks/inorganic-chemicals.yaml) for comparisons.
Gross ore and acid are inside, but ore blends differ. TiO2 equivalent
is below Table 3.35 because no titanium is lost.

## D-004 Inventory

Per kg dry pigment, ASSUMED all burdens to pigment and zero credit for
copperas pending offtake evidence. ASSUMED inert landfill for pure gypsum
and wastewater treatment for filtrate as conservative service allowances.
Real dissolved salts, leaching, scrubber losses, dust and acid mist are OPEN.
The local inventory defers background links to Atlas. For ilmenite use
the Atlas ilmenite-ore mining proxy kg for kg (ASSUMED similar grade,
52.6% oxide equivalent versus about 50%). The open proxy covers electricity
and particulate emissions. Site-specific mining and beneficiation inventories remain OPEN.
