# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Quicklime by calcination of limestone in a natural-gas-fired parallel flow regenerative kiln,
issue ChemE-as-Code/process-library#618. The folder held a Tier 1 manifest-only entry (README,
process.yaml, a hand-written LCI dataset `quicklime-pfrk-natural-gas` from CLM BREF ranges and IPCC
stoichiometry). This change upgrades it in place to a concept-stage Tier 2 entry: design basis,
balanced BFD/PFD solved by core, the kiln's energy balance by core's furnace model, hazards and a
preliminary gate-to-gate LCI written from the flowsheet. The folder id, the coverage rank (40) and
the product key `product:quicklime` are kept. Out of scope here: P&IDs, layout, HAZOP, TEA,
datasheets.

Starting point (2026-12-03): library `main` at 265a0d4a with the core pin v1.13.0. Core models
what the route needs: a conversion step for the kiln, component separators with a specified split,
design specifications (core ADR 0070) and `cheme process furnace`, the energy basis of a lime kiln
on condensed-phase NASA data (extra `cantera`). Templates: `hydrogen-fluoride-1` (a solids kiln as
conversion steps and separators), `vcm-1` and `adipic-acid-1` (in-place upgrades of manifest-only
entries), `soda-ash-1` and `kraft-pulp-1` (the two other users of `process/furnaces.yaml`).
Requires cheme-as-code 1.13 (plant.yaml) with the cantera extra.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work. The `chemicals` package and Cantera's NASA data were queried for single values
(library ADR 0037); the works behind them were not read and are named.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Schorcht, F. et al. (2013) Best Available Techniques (BAT) Reference Document for the Production of Cement, Lime and Magnesium Oxide, JRC EUR 26129 EN, doi:10.2788/12850 | 2.1.3 p. 176 (PFRKs 46 % of EU commercial lime, 2004); 2.2.2 p. 182 (limestone above 90 % CaCO3 and a few per cent MgCO3); Table 2.10 p. 183 (impurity ranges); 2.2.3 p. 184 (crushing to 5-80 mm, size ratio 2:1 to 3:1, fewer than 10 % of plants wash); Table 2.11 p. 186 (PFRK fuels in 2003: 64 % gas, 20 % solid, 10 % liquid, 3 % waste, 3 % biomass); 2.2.6.1 p. 193-195 (calcination at 900-1200 C, CaCO3 100 g to CaO 56 g and CO2 44 g; MgCO3 decomposes at 500-750 C); 2.2.6.2 p. 196 (three zones; lime leaves the cooling zone below 100 C; preheating to about 800 C); 2.2.6.3 p. 197 (ROK lime screened at about 5 mm, crushed to 45 mm, fractions 5-15 and 15-45 mm); 2.2.6.4.1 p. 198 (hydration releases 1.14 MJ per kg CaO); 2.2.7 p. 199 (kiln life 30-45 years); Table 2.15 p. 200 (PFRK 100-600 t/d, stone 10-200 mm); 2.2.7.2 p. 203-205 (two shafts and crossover channel, combustion air preheated to about 800 C, calcination at about 900-1100 C, high reactivity and low residual CO2, cycles of 8-15 minutes, gases through the crossover at about 1050 C, exhaust would exceed 500 C without reversal, refractory campaign 4-8 years, stone at least 30 mm with a ratio no greater than 2:1); Table 2.19 p. 206 (heat 3200-4200 MJ/t, electricity 20-41 kWh/t, lances, combustion air at the top and lances (10 %)); 2.3 p. 222 (volumes and concentrations at 11 % O2, 273 K, dry; actual O2 in the firing much lower); 2.3.1 p. 222 (1.4-2.2 t limestone per t of saleable quicklime); 2.3.2.1 p. 222-223 (heat of dissociation 3.2 GJ/t of lime; Table 2.23 PFRK 3.2-4.2 GJ/t and 20-40 kWh/t; the listed influences on energy use, among them residual CO2 0.5-5 % and stone humidity 1-10 %; lime with about 5 % CO2 for steel, about 1.5 % for flue-gas desulphurisation); 2.3.2.3 p. 224 (coarse grinding 4-10 kWh/t); Table 2.24 p. 226 (3000 Nm3/t for shaft kilns and PFRKs; all-kiln ranges of HCl, metals, PCDD/F); 2.3.3.1 p. 226-228 (fabric filters, dust used as product; silos and handling on fabric filters); 2.3.3.2 p. 229-230 (shaft kilns NOx usually 100-500 mg/Nm3, 0.3-1.5 kg/t for PFRK/ASK at 3000 Nm3/t; around 80 % of PFRKs, MFSKs and OSKs below 100 mg/Nm3); 2.3.3.3 p. 233 (shaft kilns SOx usually 50-400 mg/Nm3 depending on the fuel, 0.2-1.2 kg/t for PFRK/ASK); Table 2.25 p. 234 (PFRK 0.785 t process CO2 per t of lime (CaO), 0.202-0.425 combustion, 0.987-1.210 total); 2.3.3.4.2 p. 236 (PFRK CO peaks after reversal, usually 100-400 mg/Nm3, 0.3-1.2 kg/t); 2.3.4 p. 245-246 (by-product lime 1-5 % of production, filter dust used in products); Table 4.8 p. 362 (dust BAT-AEL with fabric filter below 10 mg/Nm3); Table 4.9 (NOx BAT-AEL PFRK 100-350 mg/Nm3); Table 4.11 (CO BAT-AEL PFRK below 500 mg/Nm3); Table 6.29 p. 442 (limestone of a Hungarian lime plant: SiO2 0.30, Fe2O3 0.09, Al2O3 0.27, TiO2 0.01, CaO 54.94, MgO 0.91, K2O 0.01, Na2O 0.01, SO3 0.10, CO2 43.05, loss on ignition 43.11 %) | read (full PDF from the JRC EIPPCB site, 2026-12-03); EU publication, reuse authorised with acknowledgement; facts only | D-001 to D-011, D-013 |
| SRC-2 | IPCC (2006) Guidelines for National GHG Inventories, Vol. 3, ch. 2, section 2.3, Table 2.4 p. 2.22 | high-calcium lime: 0.785 t CO2 per t CaO stoichiometric, default CaO content 95 % (93-98 %), Tier 1 factor 0.75 | read for the Tier 1 entry (2026-11-05), not re-read | D-012, D-013 |
| SRC-3 | Zeisel, P. (priority 1999) US 6 453 831 B1, https://patents.google.com/patent/US6453831B1/en | a natural-gas-fired regenerative shaft kiln with two shafts and a transfer channel, operated at an air ratio below 1.3 (example 1.2): exhaust at about 100 C, about 34 vol% CO2 in the exhaust, about 1 wt% residual CO2 in the lime, about 3478 kJ per kg of lime; combustion air heated to about 700-800 C | read (Google Patents full text through a page summary, 2026-12-03); facts only | D-007, D-013 |
| SRC-4 | Mirzaei, H., Noaparast, M., Abdollahi, H. (2022) Modelling of limestone calcination for optimisation of parallel flow regenerative shaft kiln (PFR), case study: Iran Alumina plant, Arch. Min. Sci. 67(2) 209-222, doi:10.24425/ams.2022.141454 | two PFR kilns for a Bayer plant, 315-500 t/d of stone in 30-70 and 70-140 mm, cycle about 770 s, natural gas; the stone-to-gas ratio cut from 16.4 to 15.3 kg/m3 and the excess air from 40 to 20 % to raise the burning zone to 1000 C (abstract, p. 212, p. 220) | read (PDF, 2026-12-03); CC BY-NC 4.0, so facts only, nothing adapted | D-007 |
| SRC-5 | core's furnace model (cheme-as-code 1.13.0, `domains/process/furnace.py`) with Cantera 3.2.0's NASA Glenn data (McBride, Gordon and Reno 1993, NASA TM-4513) | condensed-phase enthalpies of calcite, lime, periclase, quartz, corundum, hematite and liquid water; ideal-gas off-gas; dry air of the U.S. Standard Atmosphere 1976; calcination +178.32 kJ/mol at 298.15 K | queried; single facts | D-007 |
| SRC-6 | `chemicals` 1.5.2 (Caleb Bell, MIT), queried | formation enthalpies: MgCO3(s) -1095.8 and MgO(s) -601.6 kJ/mol (CRC), CO2(g) -393.474 kJ/mol (ATcT) | queried; single facts (library ADR 0037) | D-007 (MgCO3 heat, L-1) |
| SRC-7 | PubChem, calcium oxide (CID 14778), GHS classification section, https://pubchem.ncbi.nlm.nih.gov/compound/14778 | ECHA C&L aggregate: Danger; H318 (92.8 % of notifications), H315 (63.8 %), H335 (63 %), H314 (25.8 %) | read (2026-12-03); US government, public domain; facts only | D-013 |
| SRC-8 | processes/lime-1 at 265a0d4a (the Tier 1 entry) | its dataset `quicklime-pfrk-natural-gas`: SRC-1 and SRC-2 parameters and their audit (#484) | library | D-012 |

## D-001 Route and boundary (2026-12-03)

Decision: high-calcium quicklime by calcining limestone in a parallel flow regenerative kiln (PFRK)
fired with natural gas, the route of the Tier 1 entry. Boundary: kiln feeding, the kiln with its
blowers and exhaust fan, the fabric filter, crushing and screening of the run-of-kiln (ROK) lime,
the by-product bunker; crushed, screened limestone, natural gas and power from outside.

Reason: PFRKs made 46 % of the EU's commercial lime in 2004, more than any other kiln (SRC-1,
2.1.3); gas was 64 % of their fuel in 2003 (Table 2.11). They make the high-reactivity, low
residual-CO2 lime most of the library's consumers use (FGD, chemicals, Bayer process).

Rejected:
- Annular shaft (16 %), mixed-feed shaft and rotary kilns: smaller EU shares, other fuels (coke in
  MFSKs) or 1.5 to 2 times the heat (LRK 6.0-9.2 GJ/t, SRC-1 Table 2.23). A second case or entry.
- Solid, liquid, waste or biomass fuel in the PFRK (36 % of its fuel): changes the fuel CO2, SO2
  and the lime's sulfur; left to a second case.
- Dolime and hydrated lime: other products (dolime needs MgCO3 calcination in the furnace model,
  L-1; hydration is a separate plant, 1.14 MJ/kg released, SRC-1 p. 198).
- Quarrying, primary crushing and washing of the stone: in the limestone background.

## D-002 Capacity and product (2026-12-03)

Decision: 500 t/d of screened quicklime (20 833 kg/h) from one kiln, 8000 h/a.

Reason: one PFRK inside SRC-1's 100-600 t/d (Table 2.15). A normalisation basis for the
inventory, not a claim about a plant. The product is screened lump and pebble lime above 5 mm,
93.6 wt% CaO (calculated, D-006). Rejected: keeping the Tier 1's "counted as pure CaO" basis: the
flowsheet carries the stone's impurities and the residual carbonate, so the product is the real
commercial lime; the consumers' consequence is D-014.

## D-003 The regenerative cycle as one steady box (2026-12-03)

Decision: the two shafts, the crossover channel and the alternating firing are one conversion step
R101 (equipment K-101) with time-averaged flows over the 8-15 minute cycle (SRC-1, p. 205), and one
separator V101 for the lime drawn and the exhaust gas.

Reason: core's furnace model is one box around solids, gas and heat source (SRC-5); the cycle's
inner flows (the gas through the crossover at about 1050 C, the regenerative heat stored in the
stone) do not cross its boundary. A stage-wise shaft model is not available (L-4). The cooling zone
is inside the box: the cooling air takes the lime's heat back into the kiln (SRC-1, p. 196), so
only the lime's outlet temperature (D-007) enters the balance.

## D-004 Limestone (2026-12-03)

Decision: the stone of SRC-1 Table 6.29 (a Hungarian lime plant) as minerals on a dry basis: MgO
0.91 % as MgCO3 1.904 %; Al2O3 0.27 %; Fe2O3 0.09 %; SiO2 0.30 % with TiO2, K2O, Na2O and SO3 (0.13 %)
as one inert, 0.43 %; CaCO3 the balance, 97.306 %. Plus 2 wt% moisture (ASSUMED). Size 30 to about
100 mm with a ratio of at most 2:1 (ASSUMED inside SRC-1's PFRK limits, p. 205).

Reason: the only complete open analysis of a lime-kiln stone found in SRC-1, and inside its typical
ranges (more than 90 % CaCO3, a few per cent MgCO3; Table 2.10's impurity ranges). CaCO3 by
difference implies 43.78 % CO2 against the table's 43.05 % (and 54.52 % CaO against 54.94 %); the
analysis sums to 99.69 %, and taking CaCO3 from the CO2 instead would leave 1.35 % CaO without a
carbonate. The difference-based stone gives about 1.7 % more process CO2 than the measured CO2:
conservative. The moisture is ASSUMED: SRC-1 names stone humidity among the influences on heat use
(p. 223) but gives no content; 2 % costs 2.5 % of the fuel heat (D-007).

Rejected: pure CaCO3 (the Tier 1 basis: understated the rock and left out the residual CO2 and the
MgCO3's CO2).

## D-005 Process CO2 and fuel CO2 kept apart (2026-12-03)

Decision: two components for carbon dioxide, CO2P (from the carbonates, reactions CAL and MGC) and
CO2F (from the natural gas, COMB). Both are CO2 with one formula; they run through the balance
side by side and give two LCI keys, emission:CO2P and emission:CO2F.

Reason: the brief asks for process and fuel CO2 reported apart; SRC-1 (Table 2.25), IPCC and the
EU ETS all report them apart, and the benchmarks bind them (D-013). Per t of quicklime: 0.775 t
process CO2 (0.757 from CaCO3, 0.018 from MgCO3) and 0.198 t fuel CO2.

## D-006 Calcination degree and product quality (2026-12-03)

Decision: 98 % of the CaCO3 calcined (reaction CAL), all MgCO3 decomposed (MGC), complete
combustion (COMB). The kiln's lime then holds 1.5 wt% CO2 (3.41 % CaCO3), and the product is
93.6 wt% CaO, 3.41 % CaCO3, 1.59 % MgO, 0.75 % SiO2 and minor inerts, 0.47 % Al2O3, 0.16 % Fe2O3.

Reason: SRC-1 (p. 223) names about 1.5 % CO2 as the lime for flue-gas desulphurisation (about 5 %
for steel); PFRKs make lime with a low residual CO2 (p. 205); SRC-3's kiln reaches about 1 %. The
degree is an input, not predicted: neither the conversion step nor the furnace model has kinetics
(SRC-5, `not_claimed`). Correction of the Tier 1 entry: its "residual CO2 in the lime (0.5 to 5 %,
BREF p. 223)" read the list of influences on the energy use as a CO2 content; the 0.5-5 % there is
the effect of residual CO2 on the heat use. MgCO3 is complete because it decomposes far below the
calcining zone (500-750 C, SRC-1 p. 195).

## D-007 Kiln energy balance and fuel (2026-12-03)

Decision: the fuel is what closes the kiln's energy balance in core's furnace model
(`cheme process furnace`, method energy-balance, kiln_type parallel-flow-regenerative), on these
ASSUMED inputs: stone, gas and air at 298.15 K (the NASA data's lower end; design ambient), lime
drawn at 353.15 K (below 100 C, SRC-1 p. 196), exhaust at 373.15 K (about 100 C, SRC-3), air ratio
1.2 on the fuel (combustion, lance and cooling air together; SRC-3's example and SRC-4's optimised
20 % excess air), a shell loss of 5 % of the fuel heat (no open figure read), the calcining zone at
1173.15 K for the equilibrium check (the low end of the PFRK's 900-1100 C, the top of the calcite
data). `scripts/balance.py` writes `process/furnaces.yaml` from the propagated stone S1 and the
flowsheet's air ratio, iterates the shell loss with the fuel, and gives the fuel S2, the loss Q1
and the power P1, P2 to the flowsheet (balance-output contract, library ADR 0027).

Result, per hour (kiln lime 21 478 kg/h): fuel 1503 kg/h, 20 890 kW (LHV 50.025 MJ/kg).
Calcination 17 759 kW (85.0 %), moisture evaporation 521 (2.5 %), exhaust sensible heat 1064
(5.1 %), lime 257 (1.2 %), shell loss 1045 (5.0 %), MgCO3 decomposition and its CO2's heat 245
(1.2 %, L-1). Heat use 3.50 GJ per t of the kiln's lime, 3.61 GJ per t of quicklime: inside SRC-1's
3.2-4.2 GJ/t (Table 2.23), at 30 % of the range per t of kiln lime and 41 % per t of product, below
the Tier 1's midpoint 3.7. SRC-3's kiln, with less moisture and residual CO2, needs 3.48 GJ/t. The
exhaust holds 34.2 vol% CO2 dry (SRC-3: about 34 %) and 2.8 % O2 dry; normalised to SRC-1's 11 %
O2 it is 2640 Nm3 per t of quicklime against the BREF's typical 3000 (p. 226). The equilibrium CO2
pressure at 1173 K is 110.6 kPa against 29 kPa of CO2 in the off-gas, so calcination can proceed.

Sensitivities (by hand on the terms): every 1 % of stone moisture about 1.3 % of the fuel; 10 K of
exhaust about 0.7 %; each 1 % point of shell loss about 1 %.

Rejected: the BREF midpoint as the fuel (the Tier 1 way: not a balance); core's flowsheet duty on
the elements basis (ideal-gas data only, L-2).

## D-008 Exhaust, dust and the fabric filter (2026-12-03)

Decision: 1 % of the kiln's solids leaves with the exhaust as dust of the lime's composition
(ASSUMED); the fabric filter F-101 collects 99.8 % (ASSUMED), so 0.43 kg/h (21 g/t) leaves, about
7.8 mg/Nm3 at 11 % O2, below the fabric-filter BAT-AEL of 10 mg/Nm3 (SRC-1 Table 4.8). The
collected dust joins the by-product lime (SRC-1 p. 227: used as product).

Reason: no open dust load before the filter for a PFRK was read (SRC-1: it "varies widely"); 1 %
with the 2 % screen fines (D-009) makes the by-product 3 %, the midpoint of SRC-1's 1-5 %.

## D-009 Crushing, screening and by-product lime (2026-12-03)

Decision: the ROK lime is crushed to below 45 mm and screened at 5 mm in Z-201 (SRC-1 p. 197); 2 %
of the kiln's lime (ASSUMED) goes to fines. Fines and filter dust, 643.9 kg/h (3.0 % of the
kiln's lime, 0.031 kg per kg of quicklime), are by-product lime sold for other uses (SRC-1 p.
245-246), a co-product (D-011). The grain fractions themselves are not modelled (all one product).

## D-010 Electricity (2026-12-03)

Decision: 30 kWh per t of the kiln's lime for the kiln (blowers, exhaust fan, drives; the midpoint
of SRC-1's 20-40 kWh/t, Table 2.23; Table 2.19 gives 20-41), 644 kW; 3 kWh per t of ROK lime for the
crusher and screen (ASSUMED below the 4-10 kWh/t of coarse grinding, SRC-1 p. 224), 64 kW. Total
34.0 kWh per t of quicklime.

## D-011 Preliminary gate-to-gate LCI (2026-12-03)

Decision: `lca/lca.yaml` per kg of quicklime from the design case, cut-off, mass allocation between
the quicklime and the by-product lime (97.0 % to the quicklime; no open prices, so the WBCSD price
ratio cannot be computed: a recorded deviation, as the Tier 1 dataset had). Links (lca/mappings.yaml):
limestone to the shared limestone entry, natural gas to the shared natural-gas entry by mass;
electricity through the shared mapping. Stack emissions: CO2P and CO2F (fossil), and a combustion
estimate for NOx (300 mg/Nm3 ASSUMED, the midpoint of the shaft kilns' 100-500; a high reading, since around
80 % of PFRKs stay below 100), SO2 (50 mg/Nm3, the low end for gas, ASSUMED) and CO (250 mg/Nm3, the
midpoint of the PFRK's 100-400), each converted with this kiln's own 731 Nm3 (11 % O2) per GJ of
fuel. Gaps: the stack dust keys (no particulate identity in the crosswalk), the refractory
relining (no mass), and the CO, NOx, SO2 have no GWP factor. Declared exclusions: HCl, HF, TOC,
PCDD/F and metals (SRC-1 gives only all-kiln ranges), diffuse dust, the bunkers' bin-vent dust.

Result: 0.944 kg CO2-eq per kg of quicklime (allocated; 0.973 unallocated), 80 % process CO2,
20 % fuel CO2, before the upstream of limestone, gas and power, which the Atlas build links.

## D-012 Tier 1 against Tier 2, and the Tier 1 dataset (2026-12-03)

The hand-written Tier 1 dataset `lca/datasets/quicklime-pfrk-natural-gas.yaml` is **removed**: a
process keeps one dataset from its flowsheet (as vcm-1, adipic-acid-1, phthalimide-1 did). Its
sources are kept here (SRC-1, SRC-2, SRC-8) and in process.yaml. Per t of product, unallocated:

| | Tier 1 | Tier 2 | why |
|---|---|---|---|
| product | pure CaO | 93.6 wt% CaO, 1.5 wt% CO2 | the stone's impurities and the calcination degree (D-004, D-006) |
| limestone, t | 1.840 (pure CaCO3, dry) | 1.843 (2 % moisture) | real stone, residual carbonate, by-product |
| natural gas, kg (GJ) | 74.0 (3.70, BREF midpoint) | 72.2 (3.61, energy balance) | D-007 |
| electricity, kWh | 30 (kiln) | 34.0 (kiln 30.9, crushing 3.1) | D-010 |
| process CO2, kg | 809 | 775 | less CaO per t, MgCO3 added (D-005) |
| fuel CO2, kg | 203 | 198 | D-007 |
| by-product lime, kg | 30.9 | 30.9 | 3 % of production, both |
| NOx, SO2, CO, dust, kg | 0.9, 0.2, 0.75, 0.03 | 0.79, 0.13, 0.66, 0.021 | the same concentrations on this kiln's gas volume (D-011) |

## D-013 Hazards (2026-12-03)

- **Quicklime and water.** CaO reacts strongly exothermically with water (1.14 MJ per kg CaO,
  SRC-1 p. 198): wet lime in a bunker, a conveyor or a truck can heat up to the point of burns,
  steam and ignition of nearby combustibles; the product bunkers T-201 and T-202 and the transport
  stay dry and closed. CaO causes serious eye damage and skin and respiratory irritation (SRC-7:
  H318, H315, H335; some notifiers H314), so dust exposure at the crusher, screen, filter and
  loading is the main occupational hazard.
- **Natural gas at the lances.** Gas fed into a cold or not yet ignited stone bed, or left under the
  lances at reversal, can form a flammable mixture in the shaft: SRC-1 (p. 236) describes the fuel
  that remains under the lances burning after each reversal and giving CO peaks. Burner management
  (purge before light-off, flame and temperature permissives at each reversal) is needed; not
  designed at concept.
- **Carbon monoxide and CO2 in the exhaust.** The exhaust holds 34 vol% CO2 (dry) and CO peaks
  after each reversal (100-400 mg/Nm3, SRC-1): kiln, filter and duct entry is a confined-space and
  toxic-gas hazard. This entry has a fabric filter, not an ESP, so the CO trips that matter for ESPs
  (SRC-1 BAT 49) do not apply.
- **Hot surfaces and refractory.** About 1050 C in the crossover channel (SRC-1, p. 205); refractory
  failure gives hot spots on the shell; the shell loss (D-007) is the normal leakage.
- Not done: HAZOP, relief and SIL; the reactor-hazards screening does not apply (no liquid
  runaway: calcination is endothermic).

## D-014 Consumers (2026-12-03)

`grep` of `processes/*/lca/mappings.yaml` for lime-1 finds eight consumers, all of which linked the
Tier 1 dataset by `product:quicklime`, kg for kg: alumina-1 (feed:LIME), bioethanol-1
(consumable:lime), hydrogen-fluoride-1 (feed:LIME), iron-steel-1 (feed:lime), kraft-pulp-1
(feed:CAO), lactic-acid-1 (feed:LIMEF), titanium-dioxide-1 (feed:LIME), waste-incineration-1
(feed:quicklime). Each now links `processes/lime-1/lca/dataset.yaml` with the same product key and
unit (kg). The basis changed: the Tier 1 product was pure CaO, the Tier 2 product is commercial
quicklime with 93.6 wt% CaO. Six consumers count pure CaO in their own flowsheets (alumina-1,
hydrogen-fluoride-1, kraft-pulp-1, lactic-acid-1, titanium-dioxide-1, waste-incineration-1), so
kg for kg their lime burden is now understated by about 7 % (1/0.936); a mapping cannot carry a
CaO-equivalent factor, and the consumers' flowsheets are theirs to change (they would need about
1.07 kg of this lime per kg of CaO, with its inerts).

Choice (after the review of #627): the link stays kg for kg, with the gap made visible. Expressing
lime-1's reference product as 1 kg of CaO contained in the quicklime (option A) is not possible
cleanly in core 1.13.0: the lca.yaml functional unit and the dataset's product exchange are in kg of
the product stream, with no component basis, and a mapping `dataset:` link has no factor or content
(an ADR 0039 estimate proxy with `content` would be overridden by lime-1 as the library producer of
calcium-oxide). So each of the six consumers states the understatement (about 7 %, 1.068 kg of lime
per kg of CaO) in its lca/lca.yaml lime flow and in its mapping source, and process-library#631
proposes a `content` on mapping `dataset:` links to relink them at 1.068 kg/kg. waste-incineration-1
(manifest-only, rewritten in PR #628) carries the note in its mapping source only. iron-steel-1
counts commercial burnt lime and now matches the basis (its previous 5 % overstatement is gone);
bioethanol-1 counts "lime" kg for kg. In every consumer with a plant.yaml (alumina-1,
bioethanol-1, hydrogen-fluoride-1, kraft-pulp-1, lactic-acid-1, titanium-dioxide-1) `cheme assess
lca --check` is current; lactic-acid-1's dataset was already stale on main (equipment tags of its
basic-engineering change, #568) and is rewritten, without a lime-related change. iron-steel-1 and
waste-incineration-1 are manifest-only (no folder LCA to check).

Amended 2026-12-03 (process-library#659): iron-steel-1 is now a Tier 2 engineering entry. Its
quicklime key is `feed:LIME` (was `feed:lime`), still linked kg for kg on `product:quicklime`, and
its flowsheet charges lime-1's quicklime composition (its stream S27), so the bases match; its
`cheme assess lca --check` is current.

Amendment (2026-12-03, process-library#631, ADR 0043): a mapping `dataset:` link may now carry
`content: {component, fraction}`, checked against this dataset's stated composition. The six
CaO-counting consumers link `product:quicklime` with `content: {component: CAO, fraction:
0.936117}` (the CAO fraction of `composition.fractions`, stream S9), so the Atlas build takes
1/0.936117 = 1.068 kg of quicklime per kg of CaO and their lime burden is no longer understated.
The factor acts in the Atlas LCI build (`scripts/build_lci.py`) only: each consumer's own
`lca/dataset.yaml` still counts kg of CaO, and its `lca.yaml` note says the link carries the
content. waste-incineration-1's exchange is `feed:CAO` (named `feed:quicklime` above), and it has a
plant.yaml now; its `cheme assess lca --check` is current too. If this plant's calcination degree
or stone changes the CaO fraction by more than 0.0001, the build refuses the six links until their
`fraction` is updated.

## D-015 Refractory lining, cut off with an amount (2026-12-13)

Decision: the refractory relining of the burning zones and the crossover channel is **22.5 t/a
(0.135 kg per t of quicklime)**, ASSUMED, and is cut off with that amount (`cutoff:` refractory-lining)
instead of a consumable with 0 kg. No open source gives a refractory mass per t of lime: the CLM BREF
(2013) gives the campaign (4 to 8 years, p. 205; "long campaign life, stopped only after 5 to 7 years",
Table 2.19) and the shape of the kiln (two or three vertical refractory-lined shafts connected by a channel;
shaft kilns up to 6 m in diameter, section 2.2.7.1) but no mass; the literature searched (the BREF, AP-42
11.17, a CC-licensed LCA of lime in Cuba) gave none either.

Estimate (ours, all dimensions ASSUMED): two shafts of 3.5 m inner diameter (250 t/d each), a 5 m burning
zone, 0.35 m of lining, bricks at 2.9 t/m3: pi x 3.85 x 0.35 x 5 x 2.9 = 61.4 t per shaft; with 10 % for
the crossover channel 135 t per campaign; 6 years (the middle of 4 to 8) gives 22.5 t/a against 166 667
t/a of quicklime (500 t/d, 8000 h). Relining mass is about 0.01 % of the stone input, so it is far below
the 1 % rule and is cut off; the library has no refractory background (basic magnesia or alumina
bricks) to link, and none was invented. The spent lining's disposal is not inventoried.

## Method and dependency table

| quantity | method | depends on |
|---|---|---|
| S1 | design specification `rate` (core ADR 0070) | 500 t/d of S9 (D-002), the conversions and splits |
| S3 | design specification `air` | 2.4 mol O2 per mol CH4 of S2 (D-007) |
| S4 to S11 | conversion step R101, separators V101, F101, Z201, mixer M201 (`cheme process propagate`) | D-004 to D-009 |
| S2, Q1 | scripts/balance.py over core's furnace model (process/furnaces.yaml) | S1, the air ratio, D-007 |
| P1, P2 | scripts/balance.py | D-010 |

## Core features used (core 1.13.0)

A conversion step with three reactions (calcination of two carbonates and combustion), component
separators with ASSUMED splits, two design specifications (a flow target and a ratio target), the
furnace model (`cheme process furnace`, method energy-balance, the fuel solved, the BREF range
check, the calcination equilibrium check), BFD/PFD generation, the LCA dataset with allocation,
a combustion estimate, exclusions and a consumable.

## Core limits hit (each a candidate core issue)

- **L-1** The furnace model decomposes only CaCO3; MgO is inert, MgCO3 is not a feed component
  (`not_claimed`: dolomite calcination). Worked around: the stone's MgCO3 enters as its MgO, the
  furnace feed is the stone less the MgCO3's CO2, and the MgCO3's decomposition heat (from SRC-6)
  and its CO2's sensible heat are added to `losses.heat` with the shell loss (245 kW, 1.2 % of the
  fuel heat). Opened **ChemE-as-Code/core#412**.
- **L-2** The flowsheet's thermochemistry is ideal-gas only (`ideal_gas` formation data): no
  condensed-phase enthalpy for the solids, so the kiln step carries no conversion duty and its
  energy balance is the furnace model's (D-007). Part of the roadmap's solids item (core#9).
- **L-3** The furnace's solved fuel does not flow into the flowsheet, and its feed is copied from the
  flowsheet: `scripts/balance.py` does both, under the balance-output contract. Part of
  core#412 (with core#409, a design specification on an energy target).
- **L-4** No shaft-kiln model: the regenerative cycle, the burning-zone temperature and the
  calcination degree are not predicted (D-003, D-006).

## Open inputs

- An open PFRK heat balance (shell loss, exhaust temperature over the cycle, the cooling-air share)
  and an open dust load before the filter.
- The stone's real moisture and size distribution at the chosen quarry; a second stone (higher
  MgCO3) or dolime case once core#412 is done.
- Prices of quicklime and by-product lime for the economic allocation.
- A measured refractory relining mass per campaign and a refractory background (D-015 is an estimate).
- Burner management and the reversal sequence; HAZOP.
