# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
NPK 15-15-15 by the nitrophosphate (ODDA) route, issue ChemE-as-Code/process-library#617, a
continuous Tier 2 entry of the library. Concept stage: design basis, balanced BFD/PFD solved by
core, duties, equipment list, hazards at concept level and a preliminary gate-to-gate LCI. Out of
scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at 265a0d4a with the core pin v1.13.0, and the
manifest-only entry of this folder (`process.yaml`, `README.md`, one hand-written Tier 0 dataset
`npk-nitrophosphate-odda`, a stoichiometric screening with BREF utilities). This change keeps the
entry's id, coverage rank (42), family and registry slug, replaces the Tier 0 dataset by a
flowsheet of the same route and removes it (its sources are SRC-1, SRC-2 and SRC-8 below).

## Source register

| id | source | what was taken | status and licence | used in |
|---|---|---|---|---|
| SRC-1 | European Commission, JRC (2007) Reference Document on Best Available Techniques for the Manufacture of Large Volume Inorganic Chemicals - Ammonia, Acids and Fertilisers (LVIC-AAF BREF), https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/lvic_aaf.pdf | Table 5.2 (Khouribga: 33.4 % P2O5, 50.6 % CaO, 1.9 % SiO2, 4 % F, 4.5 % CO2); 7.1 (five ODDA plants in Europe; a typical plant about 50 t/h, 1200 t/d); 7.2.2.1 and Figure 7.2 (digestion with 60 % HNO3 at 60-70 degC, cooling and crystallisation at 0-20 degC, return acid); 7.2.6 (dryer inlet about 320 degC for NPK 15-15-15); 7.2.7 (CNTH conversion: NH3 and CO2 to ammonium carbonate in AN solution, exothermic, cooled; excess carbonate neutralised with HNO3; approx. 65 % AN separated from the lime and concentrated in a two-stage evaporator); Table 7.3 (nitrophosphate route: electricity AMI Linz 109, infoMil 50 kWh/t; natural gas AMI Linz 23 Nm3/t, infoMil 116 kWh/t; steam AMI Linz 170, infoMil 310 kg/t; compressed air AMI Linz 38 Nm3/t); Table 7.4 (cooling water AMI Linz 17 m3/t); Table 7.6 (AMI Linz effluent 3450 m3/d at 1200 t/d NPK); 7.4.1 (NOx and the rock's organics and iron); 7.4.2 and Table 7.7 (spherodiser: slurry 10-20 % water, air up to 400 degC, granules below 1.5 % water; raw gas about 245 000 Nm3/h with 37 kg/h dust, 37 kg/h NH3, 6 kg/h NOx); 7.4.5 (plate bank cooler); 7.4.10 and Table 7.12 (AMI Linz combined scrubber: about 250 000 Nm3/h, 1800 m3/h liquor circulated, about 1 m3/h drawn off with about 25 % AN; raw dust 150 and NH3 200 mg/Nm3; after it dust 6.7, NH3 1.9, NOx 5.6, HF 0.4 kg/h) | read (PDF text, 2026-12-03); EU document, reuse with attribution (Commission Decision 2011/833/EU), facts only | D-001 to D-012, benchmarks |
| SRC-2 | EFMA (2000) Best Available Techniques for Pollution Prevention and Control in the European Fertilizer Industry, Booklet No. 7 of 8: Production of NPK fertilizers by the nitrophosphate route (Fertilizers Europe), https://www.fertilizerseurope.com/wp-content/uploads/2019/08/Booklet_7_final.pdf | 1 (reference plant 200 t/d P2O5, about 700 t/d rock, 1300 t/d NPK 15-15-15); 2.1 (the digestion and conversion reactions; around 2.2 t CaCO3 or 3.6 t calcium nitrate per t P2O5); 2.2.1 (liquid NH3 cools the crystallisers; CO2 from the ammonia plant); 2.2.3 (rock 30-40 % P2O5 in about 60 % HNO3, about 70 degC because corrosion rises above 70-75 degC, sand removed by centrifuges, hydrocyclones or lamella separators, batch crystallisers cooled with water and liquid NH3, CNTH filtered on centrifuge, drum or belt filter; NP solution CaO/P2O5 0.21-0.65, typical at 0.25: 23 % P2O5, 5.8 % CaO, 6 % NO3-N, 33 % H2O); 2.2.4.1 (CNTH dissolved in AN solution; around 1.0 t CO2 per t P2O5; AN solution 50-65 % AN; no liquid effluent, water recycled; off-gas scrubbed); 2.2.4.2 (second filtration, excess carbonate neutralised with HNO3, falling-film evaporators, double or triple effect, saturated steam of at most 9 bar); 2.2.5.1 (neutralisation to around pH 5 in stainless steel reactors in stages, around the boiling point 125-145 degC, the heat used to evaporate and cool the slurry; spherodiser 10-28 % water); 2.2.5.2 (spherodiser: liquor 115-120 degC, air 300-400 degC, granules below 1.5 % water, about 100 000 Nm3/h through high-performance cyclones); 2.2.5.3 (cooling and coating); 4 (environmental advantages: no gypsum, cooling energy from the ammonia; 1 t CO2 per t P2O5); 4.1 (NOx below 500 mg/Nm3, fluorides below 5 mg/Nm3, ammonia 60 to below 150 mg/Nm3, dust 50 mg/Nm3); 4.2 (scrubber liquor and sand washing as the sources to water; recycling them lowers P2O5 from 0.4 to 0.02 kg/t P2O5 and N and F from 1.2 and 0.7 to 0.6 and 0.02 kg/t P2O5); 6 (hazards: nitric acid, ammonia, AN above 90 %, inventory of hot AN below 100 t for new plants, pump explosions, self-sustaining decomposition above 130 degC); 8.1 (acid and conversion units: NH3 0.2, NOx 0.2, F 0.02, particulates 0.2 kg/t NPK to air; N 1.2, P2O5 0.4, F 0.7 kg/t P2O5 to water); 8.2.2 (NPK unit: N 0.2, F 0.03 kg/t NPK to water) | read (PDF text, 2026-12-03); trade association booklet, openly downloadable, facts only | D-001 to D-012, benchmarks |
| SRC-3 | Robie, R. A. and Hemingway, B. S. (1995) Thermodynamic properties of minerals and related substances at 298.15 K and 1 bar pressure and at higher temperatures, U.S. Geological Survey Bulletin 2131, https://pubs.usgs.gov/bul/2131/report.pdf | fluorapatite: dHf -6872.0 kJ/mol, Cp 375.94 J/(mol K) at 298.15 K; dolomite: dHf -2324.5 kJ/mol, Cp 157.51 J/(mol K); calcium nitrate -938.4 kJ/mol (compared with CRC's -938.2) | read (PDF text, 2026-12-03); US government work, public domain; single facts | scripts/balance.py, D-008 |
| SRC-4 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | formation enthalpies (CRC: HNO3 l -174.1, H3PO4 l -1271.7, Ca(NO3)2 s -938.2, CaCO3 -1207.6, CaF2 -1228.0, SiO2 -910.7, NH4NO3 s -365.6, KCl -436.5, NaCl -411.2; ATcT: NH3 g -45.56, CO2 -393.47, H2O l -285.825 and g -241.826, HF l -302.43 and g -272.71, NO2 34.02, CH4 -74.53 kJ/mol) and CRC heat capacities; thermo: water's and ammonia's heats of vaporisation (HEOS fits: water 42 030 J/mol at 343.15 K, 36 580 at 448.5 K; ammonia 22 075 J/mol at 263.15 K, vapour pressure 290.6 kPa), ammonia's liquid heat capacity 76.8 J/(mol K) | open-source packages queried 2026-12-03; single values with their source, not open data (library ADR 0037); the underlying works were not read here | scripts/balance.py, D-005, D-008 |
| SRC-5 | National Bureau of Standards (1968) Selected Values of Chemical Thermodynamic Properties, Technical Note 270-3, via the Wikipedia article "Monoammonium phosphate" (chembox, read 2026-12-03) | NH4H2PO4 (s) dHf -1445.07 kJ/mol | the NBS note itself downloaded (nvlpubs.nist.gov) but its scanned text is not machine-readable, so the value was taken from the article that cites it; US government work; single fact | scripts/balance.py, D-008 |
| SRC-6 | NIST Chemistry WebBook, SRD 69, water, Antoine equation parameters, https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185&Mask=4 | log10(P/bar) = 4.6543 - 1435.264 / (T - 64.848), 255.9 to 373 K (Stull 1947, coefficients calculated by NIST) | read 2026-12-03; facts | scripts/balance.py (the scrubber's saturation), D-010 |
| SRC-7 | processes/nitric-acid-1, ammonia-1, potassium-chloride-1 and phosphoric-acid-1 (this library) | nitric-acid-1's 60 wt% acid at 313.15 K; ammonia-1's refrigerated liquid at 240.15 K; potassium-chloride-1's dried product (its S16: 99.07 wt% KCl, 0.83 wt% NaCl, 0.10 wt% water); phosphoric-acid-1's five-mineral model of the Khouribga rock (its flowsheet, process-library#612) | library, internal | D-003, D-005, D-009, D-012 |
| SRC-8 | processes/npk-fertilizers-1 at 265a0d4a, the Tier 0 dataset npk-nitrophosphate-odda | its product model (NH4NO3, NH4H2PO4, CaHPO4, CaF2, KCl, residual gangue, dolomite filler at about pH 5), its reading of the EFMA and BREF emission levels and its allocation discussion | library, removed in this change (git history keeps it) | D-009, D-012 |
| SRC-9 | NBS Tables of Chemical Thermodynamic Properties (Wagman et al. 1982, J. Phys. Chem. Ref. Data 11 Suppl. 2) and NBS TN 270-6 (1971) for Ca(NO3)2.4H2O, CaHPO4 and the aqueous species | - | downloaded, scanned PDFs without usable text: not read; named for the next stage (L-2) | leads only |

## D-001 Route, product and boundary (2026-12-03)

Decision: the **nitrophosphate (ODDA) route** with the **calcium nitrate converted to ammonium
nitrate and lime**, as SRC-2 (2.1, 2.2) and SRC-1 (7.2.2.1, 7.2.7) describe it: rock digestion in
about 60 wt% nitric acid, sand removal, cooling crystallisation of calcium nitrate tetrahydrate
(CNTH) on liquid ammonia and its filtration with a nitric acid wash, neutralisation of the
nitrophosphoric acid with ammonia, addition of potassium chloride, particle formation in a
**spherodiser** on natural-gas-heated air, combined scrubbing, product cooling; the CNTH converted
with ammonia and CO2 to lime and AN solution, the AN solution evaporated to 95 wt%. Product
**NPK 15-15-15**, the reference grade of SRC-2 (4). Boundary: rock, 60 wt% nitric acid, liquid
ammonia, CO2, potash, filler, water, natural gas, steam and power at the gate; the NPK uncoated
at the cooler outlet, the AN solution and the lime cake to a CAN plant, sand, effluent and three
gas outlets. The ammonia, nitric acid and CAN plants of the complex are outside.

Reason: the issue names the route; the nitrophosphate route makes no phosphogypsum and uses the
whole rock (SRC-2, 4), and it is the one route whose co-products the library's CAN chain can take.
The spherodiser is AMI Linz's particle formation (SRC-1, 7.4.10), the plant whose energy and
emission figures the BREF reports for this route, so the entry's numbers can be compared with one
plant's.

Rejected and recorded:
- the **mixed acid route** (SRC-1, 7.2.1; EFMA booklet No. 8): another variant of the coverage
  entry, with sulfuric and phosphoric acids; a later `npk-fertilizers-2`;
- **calcium nitrate fertiliser** instead of the conversion (SRC-2, 2.2.6; SRC-1, 7.4.8): the issue
  asks for the conversion; the CN route would make another co-product;
- **prilling** (0.5 % water, no dryer gas, SRC-2, 2.2.5.2) and **drum granulation with a drying
  drum** (4-12 % water): either is possible; the spherodiser keeps the comparison with AMI Linz;
- keeping the Tier 0 stoichiometric dataset beside the flowsheet: it is the same product and route,
  so it is removed (D-012).

## D-002 Capacity and operating hours (2026-12-03)

Decision: **50 t/h of NPK 15-15-15** (1200 t/d), 8000 h/a (400 kt/a), ASSUMED.

Reason: SRC-1 (7.1) calls about 50 t/h (1200 t/d) a typical plant, and AMI Linz's effluent is
stated for 1200 t/d (Table 7.6); its combined scrubber's loads in kg/h (Table 7.12) then apply per t
without scaling. SRC-2's reference plant is similar (1300 t/d of 15-15-15). 8000 h is ASSUMED.

## D-003 The rock: a defined composition (2026-12-03)

Decision: the **Khouribga (Morocco)** analysis of SRC-1 Table 5.2 written as five minerals, the
same model phosphoric-acid-1's flowsheet uses (SRC-7): fluorapatite 79.11 wt% (all 33.4 % P2O5,
2.98 % F), fluorite 2.10 wt% (the rest of the 4.0 % F), calcite 10.23 wt% (all 4.5 % CO2), quartz
1.90 wt%, and one inert lump of 6.66 wt% for the other constituents (Al, Fe, Mg, Na, K oxides,
1.6 % SO3, organics), written as SiO2 so that the element balances close.

Reason: AMI Linz runs on Moroccan rock (the Tier 0 entry's reading, SRC-8); one rock model shared
by the two phosphate users of the library. In nitric acid the minor oxides dissolve (SRC-2, 2.2.3
names only "mostly quartz sand" as suspended solids), so the lump is a dissolved, inert component
here and goes to the product (in phosphoric-acid-1 it leaves with the gypsum).

Assumptions: the model carries 51.2 % CaO against the analysis's 50.6 %, so the CNTH, the lime
and the conversion's ammonia and CO2 are about 1 % high. The rock's organics and iron, which
reduce nitric acid to NOx (SRC-1, 7.4.1), and its trace metals (Cd) are not modelled (D-007,
lca cut-off).

## D-004 Digestion and sand removal (2026-12-03)

Decision: the rock dissolves **completely** in R-101 at **343 K** (SRC-2, 2.2.3: about 70 degC;
SRC-1 Figure 7.2: 60-70 degC): fluorapatite + 10 HNO3 to 3 H3PO4 + 5 Ca(NO3)2 + HF (SRC-2, 2.1),
calcite to Ca(NO3)2 and CO2, fluorite to Ca(NO3)2 and HF (ASSUMED complete). The off-gas takes the
CO2, the NOx (D-007) and a small share of the HF (D-007). The quartz is separated and washed in
F-101 (a specified filter with a displacement wash, 0.06 kg of liquor per kg of sand, ASSUMED,
0.1 t/h of wash water); the wash liquor goes to the effluent.

Reason: SRC-2 (2.2) states that all nutrients are used and the route has no gypsum to lose P2O5
to; no open figure for undissolved apatite was found, so complete dissolution is the model and
the P2O5 losses are the ones the flowsheet can name: the sand wash liquor (0.39 kg P2O5 per t
P2O5, against SRC-2's 0.4 kg for a plant that does not recycle it, 8.1.2), the CNTH cake's
liquor (to the lime, D-006) and the dust. **99.7 % of the rock's P2O5 reaches the NPK.**

Assumptions: all the quartz is removed, while SRC-2 says the liquor to the crystallisers still
holds minor amounts; core's crystalliser takes no second solid (L-3). The acid is not preheated;
the digester's surplus heat, 0.67 MW, goes to cooling water (D-008), which agrees with SRC-2's
temperature control of an exothermic digestion.

## D-005 CNTH crystallisation, filtration and the ammonia as refrigerant (2026-12-03)

Decision: the liquor is cooled to 303 K (E-200: cooling water, then ammonia), then in batch
crystallisers K-201, run in turn and modelled as their year average, to **278 K** (ASSUMED inside
SRC-1's 0-20 degC) by evaporating **the plant's whole liquid-ammonia feed** in their coils at about
263 K and 290 kPa(a). CNTH crystallises with an **imposed yield of 0.8100** of the calcium nitrate,
set so that the NP solution has **SRC-2's typical CaO/P2O5 of 0.252** (5.8 % CaO over 23 % P2O5).
The crystals are filtered on a belt filter F-201 (0.15 kg of liquor per kg of crystal, ASSUMED)
and washed with 60 wt% nitric acid (0.25 kg per kg of washed cake, wash efficiency 0.9, both
ASSUMED); the wash filtrate returns to the digesters (SRC-1 Figure 7.2: return acid; tear S07).
The nitric acid feed is solved for the NP solution's **free acid of SRC-2's typical composition**
(6 % NO3-N less the calcium nitrate's: 0.6835 mol HNO3 per mol H3PO4).

Result: the NP solution has 24.0 % P2O5, 6.06 % CaO, 6.27 % NO3-N and 26.7 % water, the typical
ratios of SRC-2 at about 4 % higher strength and less water (33 % in the source): the model has no
other water in the acid section than the acid's. The crystallisers' heat (Q03, core's crystalliser
balance, 2.84 MW) and part of the precooler's (Q02N, 1.42 MW) evaporate the 11.0 t/h of ammonia
(4.26 MW); the precooler's rest, 0.33 MW, goes to cooling water. So the ammonia the plant needs
anyway covers the crystallisers' cold, as SRC-2 (2.2.1, 4) says, with no compression chiller.

Assumptions: liquor heat capacity 2.3 kJ/(kg K) and heat of crystallisation -142 kJ per kg of CNTH
(-33.5 kJ/mol), both ASSUMED: no open value of the tetrahydrate's heat of solution was read (SRC-9,
L-2). The wash acid enters at 313 K; its heat is not in the crystalliser's balance.

## D-006 CNTH conversion and AN evaporation (2026-12-03)

Decision: the washed cake is dissolved (R-301; its acid, fluoride and phosphate neutralised with
ammonia to AN, CaF2 and CaHPO4) and converted with ammonia and CO2 (R-302): Ca(NO3)2 + 2 NH3 +
CO2 + H2O to CaCO3 + 2 NH4NO3, written as one step (SRC-1 7.2.7 and SRC-2 2.2.4.1 write it through
ammonium carbonate). The **ammonium carbonate is 2 % in excess** (ASSUMED; the sources say only
that an excess is neutralised): the CO2 feed is solved for 1.02 mol per mol CNTH and the ammonia
for 2 mol per mol of excess CO2. The excess CO2 leaves with the conversion off-gas; the excess
ammonia is neutralised with nitric acid, 1 % in excess (R-303, SRC-1 7.2.7). The lime is filtered
and washed on F-301 (0.25 kg of liquor per kg of solid, 9.5 t/h of wash water, efficiency 0.8,
ASSUMED); the wash water is set so that the **AN solution has 65 wt%** (SRC-1 7.2.7: approx. 65 %;
SRC-2: 50-65 %), and stands for the water that dissolves the CNTH and carries the carbonate in
recirculated AN solution (not drawn). The solution is evaporated in a **two-effect falling-film
evaporator** (E-301) on saturated 900 kPa(a) steam (SRC-2 2.2.4.2: at most 9 bar) to **95 wt%**
(ASSUMED for CAN granulation); 0.199 of it returns to the NPK (D-009), the rest is the co-product.

Result per t of P2O5 in the NPK: 2.29 t CaCO3 (SRC-2: around 2.2) and 1.03 t CO2 (around 1.0); per t
of NPK 0.549 t of 95 wt% AN solution and 0.430 t of lime cake (79.8 wt% CaCO3, 18.8 wt% water,
1.2 wt% AN). The cake's wash acid ends as AN in the co-product, and its phosphate (0.68 kg CaHPO4
per t NPK) goes to the CAN.

Assumptions: the conversion is complete; the AN solution's other components (the lump, the acid
excess) stay in it; the first effect evaporates half of the water (L-2: no boiling point of AN
solutions).

## D-007 Emissions of the acid and conversion units (2026-12-03)

Decision: the emissions are set to **SRC-2's BAT levels** for the nitrophosphoric acid and
conversion units (8.1.1, 8.1.2), per t of NPK: **NOx 0.2 kg** (as NO2, from a small decomposition of
nitric acid in the digester, conversion 0.00043649, which stands for the reduction by the rock's
organics and iron), **F 0.02 kg** to air and **0.7 kg F per t P2O5** to water (the digester off-gas
takes 0.55 % of the HF, the water scrubber C-101 absorbs 83 % of it, the liquor to the effluent),
**NH3 0.2 kg** from the conversion off-gas (8 % of the excess ammonia). The shares and the
conversion are entered by hand from scripts/balance.py (L-1). The sand wash liquor gives 0.39 kg
P2O5 per t P2O5 (SRC-2: 0.4 without its recycle).

Result: N to water from the acid units is 0.047 kg per t NPK, well below SRC-2's 1.2 kg per t P2O5
(0.18 per t NPK): the nitrate the scrubber liquor takes up from NOx and acid mist is not modelled.
The BAT particulates of these units (0.2 kg/t, rock and lime handling) are outside the flowsheet
(lca emission exclusion). CO2: the rock's carbonate leaves with the digester off-gas (20.3 kg/t),
the conversion's excess with its off-gas (3.2 kg/t).

## D-008 Heat and power: every energy flow (2026-12-03)

Decision: core writes the crystallisers' duty (Q03); scripts/balance.py gives every other duty
from the propagated streams on one enthalpy basis: each component in its standard state at
298.15 K with its formation enthalpy and a constant heat capacity (SRC-3, SRC-4, SRC-5; CNTH and
CaHPO4 ASSUMED), water, HF and nitric acid as gases in the vapour streams. Heats of solution and
dilution are left out (L-2), so the reaction heats are those of the pure substances.

| energy stream | what | kW | per t NPK |
|---|---|---|---|
| Q01 | digesters' surplus heat to cooling water | 666 | 13 kWh |
| Q02 / Q02N | liquor precooler to cooling water / to the ammonia | 327 / 1419 | |
| Q03 | crystallisers to the ammonia (core) | 2844 | |
| Q04 | conversion (dissolver, carbonation, neutraliser) to cooling water | 10 657 | 213 kWh |
| Q05 | MP steam to the AN evaporator | 7249 | 145 kWh (257 kg) |
| Q06 | AN evaporator's condenser | 5253 | 105 kWh |
| Q07 | NPK neutraliser's surplus heat to cooling water | 4813 | 96 kWh |
| Q08 | product cooler | 947 | 19 kWh |
| P1 / P2 / P3 | fans / drive allowances / pumps | 190 / 1050 / 294 | 30.7 kWh |

The neutraliser's heat is larger than what boils its slurry to 12 wt% water; the surplus goes to
cooling water (SRC-2 2.2.5.1: the heat evaporates and cools the slurry). The AN evaporator is two
effects with half the water evaporated in each (ASSUMED). Fans: the gas volumes times ASSUMED
pressure drops (7 kPa for the spherodiser line, 3 kPa for the digester off-gas) over 0.75;
pumps: every process liquid once at 300 kPa plus the combined scrubber's 1800 m3/h (SRC-1
7.4.10) over 0.65; drives: ASSUMED allowances (spherodiser drum 300, screens, crusher, elevators
and conveyors 350, belt filters with their vacuum 250, agitators 150 kW). Not counted: rock
handling and grinding; product screening and crushing outside G-501, coating, conveying, storage
and loading; compressed air (AMI Linz 38 Nm3/t, SRC-1 Table 7.3). They are the LCI's declared
cut-off `handling-and-auxiliary-power` (kWh, no amount: the BREF gives no breakdown) and, with the
cooling-water pumps (in the shared cooling-water proxy), why the 30.7 kWh/t lie below the BREF's
50 (infoMil) and 109 kWh/t (AMI Linz).

## D-009 Neutralisation, product model and grade (2026-12-03)

Decision: the NP solution, with the combined scrubber's liquor (tear S58), is neutralised with
ammonia gas in three conversion steps in series, so that the reactions that compete for calcium
and phosphate act in turn: R401 the free acid (NH4NO3) and the fluoride (CaF2, 99.79 %, the rest
leaves as HF, D-010), R402 the remaining calcium as CaHPO4, R403 the rest of the phosphate as
NH4H2PO4 (about pH 5, SRC-2 2.2.5.1). This is the Tier 0 entry's product model (SRC-8); in the
real product KCl and NH4NO3 partly exchange to KNO3 and NH4Cl, which changes no element. The
ammonia is solved for **50 kg/h of free ammonia** after the neutraliser: AMI Linz's raw ammonia to
its combined scrubber (SRC-1 Table 7.12: 200 mg/Nm3 in about 250 000 Nm3/h), 13 kg/h with the
neutraliser vapour and 37 kg/h with the spherodiser (Table 7.7). The neutraliser boils at **403
K** (SRC-2: 125-145 degC) to **12 wt% water** in the spherodiser feed after mixing (SRC-1 7.4.2:
10-20 %).

The grade is held by design specifications: KCl's mass fraction for 15 % K2O, and the mass
fractions of NH4H2PO4 (0.21955) and NH4NO3 (0.35220) for 15 % P2O5 and 15 % N, entered by hand from
scripts/balance.py because a spec cannot target an element content (L-1, core#415). The potash is
potassium-chloride-1's product (SRC-7); the **dolomite filler (84 kg/t) is ASSUMED** and closes the
mass: it stands for every product component the model leaves out (coating, MgO or sulfate salts of
other grades). Result: 15.000 % N, 15.000 % P2O5, 15.000 % K2O, 1.0 wt% water.

## D-010 Spherodiser, combined scrubber, cooling (2026-12-03)

Decision: the slurry (390 K after mixing, SRC-2: 115-120 degC) is granulated and dried in a
spherodiser G-501 on air heated to **593 K** (SRC-1 7.2.6: about 320 degC for 15-15-15) by a
direct-fired natural-gas heater H-501, to granules with **1.0 wt% water** (SRC-2: below 1.5 %) at
363 K; the exhaust leaves at 373 K (SRC-1 7.4.10: about 100 degC). Its raw loads are AMI Linz's
spherodiser (SRC-1 Table 7.7): 37 kg/h dust (0.074 % of every product component) and 37 kg/h
ammonia. The exhaust and the neutraliser vapour pass a combined scrubber S-501 (SRC-1 7.4.10)
with 2 t/h of make-up water (ASSUMED) that removes 82 % of the dust and 96 % of the ammonia
(Table 7.12) and 80 % of the HF (ASSUMED); its liquor, 0.93 t/h (AMI Linz: about 1 m3/h), returns
to the neutraliser. The gas leaves saturated with water at its adiabatic temperature, 336 K
(SRC-6). The stack carries AMI Linz's loads: **NH3 1.9, dust 6.6, NOx 5.6, HF 0.4 kg/h** (the NOx
from a small decomposition of nitric acid in R401; the NOx and HF are set to the table's outlet
values, L-1). The granules are cooled to 308 K in a plate bank cooler on cooling water (SRC-1
7.4.5: no air, no dust).

Result: 59.3 t/h of air and 359 kg/h of natural gas (0.36 GJ/t, LHV) from the heater's adiabatic
temperature and the spherodiser's heat balance with a 10 % loss (ASSUMED). The gas volume, 59 000
Nm3/h at the stack, is a quarter of AMI Linz's 250 000 Nm3/h: AMI Linz draws dedusting and cooler
air through its spherodisers and burns more gas (23 Nm3/t), which the model does not. So the
stack concentrations are about four times AMI Linz's: 6.6 kg/h of dust in about 59 000 Nm3/h is
about 112 mg/Nm3, against SRC-2's 50 mg/Nm3 (4.1.5). The loads per t in the LCI, which are what
the sources give, are unaffected; a real plant of this gas volume would need better dedusting
(or the dilution air the model leaves out) to meet the concentration.

Assumptions: the granulation loop (screens, crusher, fines return) is inside G-501 and not drawn;
the heater's thermal NOx and CO are inside AMI Linz's stack NOx (lca exclusion); coating is
outside.

## D-011 Hazards and safeguards (concept level) (2026-12-03)

Named for the basic engineering; not a HAZOP (SRC-2, 6 and 7; SRC-1 7.2.2.1):

- **Ammonium nitrate in hot slurries and solutions**: the AN evaporator (95 wt% at about 413 K),
  the neutraliser at 403 K and the spherodiser feed hold hot AN with chloride (from the potash)
  and organics, both decomposition catalysts. SRC-2 names self-sustaining decomposition of some
  NPK formulations above 130 degC and pump explosions in AN service. Safeguards to design:
  temperature and pH control of the neutraliser with independent trips, the 95 wt% solution's
  inventory below 100 t (SRC-2, 6, new plants), saturated steam only in E-301 (at most 9 bar),
  low-flow and high-temperature trips on AN pumps, no copper or zinc in AN service, the product
  cooled well below 130 degC (308 K here).
- **Self-sustaining decomposition of the product itself**: the granules (stream S62) hold 35.2 wt%
  NH4NO3 and 11.4 wt% chlorine from the potash. An NPK of this kind can sustain a decomposition
  front once a part of it is heated ("cigar burning"), so it must be tested for self-sustaining
  decomposition (the trough test), on which its classification depends; this entry has no test
  result. Where it can start: in the spherodiser, whose air enters at 593 K (deposits, a stopped
  drum, hot spots at the air inlet), in the crusher of the granulation loop and on hot conveyors,
  and in storage near heat sources (lamps, motors, hot equipment). SRC-2 (6) gives the levers:
  temperature control of the product during production, the formulation, and fewer impurities.
  Safeguards to design: product temperature measurement and trips at the spherodiser outlet and
  the cooler, interlocks of the air heater on a stopped drum, cleaning of deposits, storage
  rules of the IFA/EFMA handbook (SRC-2, 9, reference 1).
- **Toxic gases**: NOx from the digesters (urea addition and the lowest digestion temperature
  reduce it, SRC-2 4.1.1), HF and SiF4 (the rock's silica with the fluoride; the model counts the
  fluoride as HF, D-004) from the digesters, HF from the neutraliser, ammonia; decomposition of an
  NPK gives large amounts of toxic gases with delayed lung oedema (SRC-2, 7).
- **Ammonia as the refrigerant**: 11 t/h of liquid ammonia evaporating in the crystallisers' coils
  and the precooler: a coil leak puts ammonia into an acid liquor (heat, fumes) or the liquor into
  the ammonia side; leak detection and the pressure of the ammonia side are for the basic stage.
- **Corrosion**: nitric and nitrophosphoric acid above 70-75 degC (SRC-2, 2.2.3), fluoride service.
- **CO2** in the carbonation section (asphyxiant, SRC-2, 6) and hot air and gas in the spherodiser.

## D-012 Preliminary gate-to-gate LCI, co-products and links (2026-12-03)

Decision: `cheme assess lca --write` makes `lca/dataset.yaml` from the flowsheet; the Tier 0
dataset `lca/datasets/npk-nitrophosphate-odda.yaml` (same product, same route) is removed, its
sources kept here (SRC-1, SRC-2, SRC-8).

- **Linked** (`lca/mappings.yaml`): 60 wt% nitric acid to nitric-acid-1 (product:ACID, by mass of
  solution), liquid ammonia to ammonia-1 (product:NH3), potash to **potassium-chloride-1**
  (product:KCLP, kg for kg, its first consumer), MP steam as heat, natural gas (by mass) and process
  water to the shared entries. Electricity, cooling water and the effluent through the shared
  lci/mappings.yaml.
- **Reported gaps**: phosphate rock and dolomite (no producer, no shared entry); the CO2 feed
  (ammonia-1 vents its CO2; carbon-capture-1's dense-phase CO2 is another grade; under the
  co2-cutoff rule only conditioning would carry a burden); fertiliser dust to air (no particulate
  identity); NH3, NO2 and HF have no climate factor (not gaps in the build, warnings in core).
- **Co-products**: the 95 wt% AN solution (registry grade `ammonium-nitrate/solution-95`, by mass
  of the solution) and the lime cake are never linked to the supply of AN or limestone (library
  ADR 0042: an output links only to a treatment or a cut-off exclusion), so they carry a share
  instead of earning a credit. The **allocation is by shares** (lca/lca.yaml), a recorded
  deviation: **NPK 64.54 %, AN solution 35.46 % (their masses), lime cake 0**. The hierarchy's
  subdivision would need a set of datasets core does not make from one flowsheet (L-4), and the
  WBCSD price ratio needs prices of the products that no open source gave; it would very likely
  exceed 5 and so call for economic allocation, in which the wet lime cake, a CAN filler with no
  market price as such, would take a share near zero. The lime is therefore a low-value
  by-product with a 0 share (conservative for the NPK and the AN, as nitric-acid-1's shares 1/0
  for its exported steam). For comparison: plain mass would give the NPK 50.5 % and the lime
  21.7 %; nutrient content would give the NPK about 71 %. Economic shares with sourced prices
  stay an open input.
- The washed sand is a recyclable that leaves burden-free (cut-off).
- Consumers: no library plant consumes NPK (searched every `processes/*/lca/mappings.yaml`, the
  shared mappings and the markets), so no relink. The AN solution and lime are meant for a CAN
  plant of the complex; ammonium-nitrate-1's CAN dataset makes its own AN and takes limestone, so
  nothing links them yet (open input).

## Core limits hit (each a candidate core issue)

- **L-1** A design specification cannot vary a crystalliser's yield or a component separator's
  share, cannot hold an energy balance and cannot target an element content. Set by hand from
  scripts/balance.py (which prints the value each needs and flags a drift above 0.5 %): K201's
  yield (CaO/P2O5 0.252); the water shares of D401 (12 wt%), G501 (1.0 wt%), E301 (95 wt%) and
  S501 (saturation); the HF shares of D101 and C101, the NOx conversions DN and NX, R401's CaF2
  conversion, D301's ammonia and E301's AN share (emission levels); the air and gas of the
  spherodiser; the MAP and AN mass fractions for 15 % P2O5 and N. Commented on core#401 (yield and
  shares) and core#409 (energy target); opened **core#415** (a spec on an element or oxide content).
- **L-2** No property model covers the nitrate-phosphate liquors with solids, aqueous AN or the
  hydrates: no boiling points, solubilities or heats of solution and dilution; the reaction heats
  are those of the pure substances, the CNTH heat of crystallisation and CaHPO4's formation
  enthalpy are ASSUMED (SRC-9 not readable).
- **L-3** core's crystallizer refuses a second solid in its feed, so the sand separator removes all
  the quartz. Opened **core#416**.
- **L-4** One dataset per flowsheet: subdividing the conversion from the NPK finishing for the
  allocation would need several datasets from one flowsheet (D-012).

## Open inputs

- A subdivided or economically allocated LCI (prices of NPK 15-15-15, 95 wt% AN solution and
  precipitated lime from an open source); a CAN entry taking the AN solution and lime.
- Open heats of solution of CNTH, AN and MAP and the formation enthalpy of CaHPO4 (SRC-9).
- The rock's organics, iron and trace metals, and the NOx and N to water they cause.
- AMI Linz's spherodiser air (dedusting and cooler air) to explain its gas use.
- Producers of phosphate rock, dolomite and low-pressure CO2 for the links.
