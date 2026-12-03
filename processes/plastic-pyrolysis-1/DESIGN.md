# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Raw pyrolysis oil by continuous thermal pyrolysis of sorted mixed polyolefin packaging waste,
issue ChemE-as-Code/process-library#647. The folder held a Tier 1 manifest-only entry (README,
process.yaml, a hand-written LCI dataset `plastic-pyrolysis-mixed-polyolefins` per t of raw oil,
the feed modelled as pure (CH2)n, JRC 2026 yield and heat share, US survey electricity). This
change upgrades it in place to a concept-stage Tier 2 entry: design basis, a balanced BFD/PFD
solved by core, an energy balance from a balance script, hazards and a preliminary gate-to-gate
LCI written from the flowsheet. The folder id and the coverage rank (46) are kept. Out of scope
here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at 3c0dfa80 with the core pin v1.13.0. Templates:
`waste-incineration-1` (an in-place upgrade of a waste entry: the waste burden-free under
cut-off, lumped model components, a combustion step with an air design specification, a balance
script), `polyethylene-1` and `polypropylene-1` (polymers per repeat unit, the extruder's
energy from the polymer's enthalpy rise). Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. Figures are quoted as the sources give
them. "Read for the Tier 1 entry" means the locator was read when the Tier 1 dataset was written
(2026-11-05) and is quoted here as that dataset quoted it; it was not re-read in this work. The
`chemicals` and `thermo` packages were queried for single values (library ADR 0037).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Gaudillat, P., Marschinski, R., Saveyn, H. (2026) Economic viability of chemical recycling: current and future perspectives. JRC147061, EUR 40766, doi:10.2760/6105801 | Annex A.5, 'Outputs and yield', p. 99: literature and stakeholder input converge on an operational yield of input feedstock to raw pyrolysis oil of 67-71 % (69 %); the other outputs are solids (wax, char) and gases, which may be burnt in the process; the report assumes a target of naphtha-like output. Annex A.5, 'Opex', p. 99: Netsch et al. (2024) report a theoretical heat demand of 5 % (4-6 %) of the calorific value of the plastics; with real reactors more likely close to 10 %. Section 2.3.4.1, pp. 23-24: pyrolysis is sensitive to inorganics and halogens; technology providers are understood to tolerate up to about 2 % PVC by weight (an ARCUS demonstration 10 %); Kusenberg et al. (2022) find chlorine in pyrolysis oils above steam-cracker specifications by a factor of up to 485. Annex A.4, p. 97: mixed polyolefins may need washing and shredding or extrusion. Annex A.3, p. 96: 65 % sorting yield from mixed plastic waste to mixed polyolefins (baseline). Table 3, p. 19 (read for the Tier 1 entry): pyrolysis 71-90 % of the installed capacity counted | read (PDF, 2026-12-03); EU publication, reuse authorised with acknowledgement; facts only | D-001 to D-005, D-008 |
| SRC-2 | Petrik, J., Genuino, H.C., Kramer, G.J., Shen, L. (2024) Pyrolysis of Dutch mixed plastic waste: Lifecycle GHG emissions and carbon recovery efficiency assessment. Waste Manag. Res. 43(8):1219-1233, doi:10.1177/0734242X241306605 (PMC12301508) | Life cycle inventory, DKR-350 feedstock: 42-45 % PE, 17-18 % PP, 7-11 % PET, 8 % paper and cardboard; moisture 14 wt%. Pyrolysis: continuous fluidised bed, about 500 degC, nitrogen, 5 kg/h; unwashed oil 40 wt%, gas 25.4 wt%, solids 6.6 wt% (washed 43.9, 28.3, 7.5; collected 72 to 80 wt%; the uncollected mass taken as oil); heat demand assumed 15 % of the feed's calorific input. Table 2: gas composition (wt%, unwashed) H2 2.23, CO 6.64, CO2 24.52, CH4 9.99, ethylene 15.62, ethane 3.58, propylene 30.86, propane 4.16, benzene 2.11, toluene 0.29; HHV 37.52 MJ/kg. Table 1: oil (unwashed) C 87.09, H 11.34, O 1.27 wt%. Pre-treatment: shredding 0.077 kWh per kg of waste; washing 0.1 kWh/kg; agglomeration at 170 degC 0.55-0.75 kWh/kg | read (PMC full text, 2026-12-03); CC BY 4.0; facts only | D-003 to D-005, D-008, D-009 |
| SRC-3 | Genuino, H.C., Ruiz, M.P., Heeres, H.J., Kersten, S.R.A. (2023) Pyrolysis of mixed plastic waste: Predicting the product yields. Waste Manag. 156:208-215, doi:10.1016/j.wasman.2022.11.040 | Table 1 (fixed-bed batch, 500 degC, 17 degC/min, held 60 min, wt% of dry feed, gas / oil-wax / solid): DKR-350 categories PE rigid 4 / 91 / 0, PE film 5 / 80 / 0, PP rigid 7 / 89 / 0, PP film 5 / 88 / 0, PET 18 / 54 / 23; virgin HDPE 4 / 94 / 0, PP 4 / 96 / 0, PET 9 / 54 / 32. Section 3.2: no solid from virgin polyolefins; PET raises the solid of mixtures | read (PDF, 2026-12-03); CC BY 4.0; facts only | D-005, D-006 |
| SRC-4 | Genuino, H.C. et al. (2022) Pyrolysis of mixed plastic waste (DKR-350): Effect of washing pre-treatment and fate of chlorine. Fuel Process. Technol. 233:107304, doi:10.1016/j.fuproc.2022.107304 | abstract (ISPT publication page): fixed bed at 500 degC; washing does not change the oil/wax yield (66 to 69 wt%); chlorine in the oil/wax still above 150 ppm | abstract read (2026-12-03), full text not read; facts only | D-006 |
| SRC-5 | Der Gruene Punkt (2024) Rohstofffraktionsspezifikation 323-2 flexible PO-Artikel, DOC-23-50738 v1.00.0001, valid from 2024-04-16 | p. 1: purity >= 90.0 wt%; total impurities < 10.0 wt%; paper and board < 3.0 wt%; PET items < 5.0 wt%; EPS < 0.5 wt%; other metal items < 1.0 wt%; other impurities < 3.0 wt%; p. 2: bales, dry storage | read (PDF, 2026-12-03); public specification; facts only | D-003 |
| SRC-6 | Channiwala, S.A., Parikh, P.P. (2002) A unified correlation for estimating HHV of solid, liquid and gaseous fuels. Fuel 81(8):1051-1063, doi:10.1016/S0016-2361(01)00131-4 | the HHV correlation on the elemental composition | read for the Tier 1 entry; the correlation as a fact | D-002, D-008 |
| SRC-7 | IPCC (2006) Guidelines for National Greenhouse Gas Inventories, Vol. 2 Energy, ch. 2, Table 2.3 (manufacturing industries and construction: refinery gas CH4 1 kg/TJ, N2O 0.1 kg/TJ) | read for the Tier 1 entry; IGES, free to use with citation | D-008 |
| SRC-8 | Benavides, P.T., Sun, P., Han, J., Dunn, J.B., Wang, M. (2017) Life-cycle analysis of fuels from post-use non-recycled plastics. Fuel 203:11-22, doi:10.1016/j.fuel.2017.04.070 (OSTI 1353191) | Table 1: 1775 MJ purchased energy per t of liquid, 87 % electricity (429 kWh/t), median of five US companies; section 3.2: 60-80 % liquid (median 75 %) after on-site upgrading; section 3.3: char median 9 wt% | read for the Tier 1 entry; accepted manuscript; facts only | D-009, D-012, D-013 |
| SRC-9 | Garcia-Gutierrez, P. et al. (2023) Environmental and economic assessment of plastic waste recycling. JRC132067, EUR 31423 EN, doi:10.2760/0472 | section 3.4.4: continuous feeding of the viscous melt the first design challenge; of the reactor types only fluidised beds and screw kilns free of scale-up problems; section 3.2.2.1.4: PE film bales about 34 GJ/t | read for the Tier 1 entry; EU publication; facts only | D-001 |
| SRC-10 | processes/polyethylene-1, polypropylene-1, chlor-alkali-1, asu-1, waste-incineration-1 (this library) | polymers per repeat unit (core#410); HDPE heat capacities and heat of fusion (polyethylene-1 scripts/balance.py, ASSUMED there); caustic soda 50 wt% (product NAOH); gaseous nitrogen (product GANP); the cut-off treatment of a waste input (waste-incineration-1 D-002) | library | D-002, D-003, D-006, D-011 |
| SRC-11 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Caleb Bell, MIT) | ideal-gas formation enthalpies (Hfg) of H2, CH4, C2H4, C2H6, C3H6, C3H8, CO2, H2O; ideal-gas heat capacities (HeatCapacityGas); normal boiling points, heats of vaporisation at the boiling point and liquid heat capacities of n-hexadecane, n-triacontane, benzoic acid and chloroprene (surrogates of the lumps); auto-ignition temperatures (`chemicals.safety.T_autoignition`, from IEC 60079-20-1 (2010) and NFPA 497 (2008)): n-decane 508 K, propylene 728 K (NFPA 733 K), propane 723 K, ethylene 713 K | queried; single facts (library ADR 0037) | D-005, D-008, D-010, scripts/balance.py |
| SRC-12 | PubChem, n-hexadecane (CID 11006), Safety and Hazards, Autoignition Temperature | 202 degC (396 degF), from the Hazardous Substances Data Bank; 401 degF from CAMEO Chemicals (NTP 1992) | read (PubChem PUG View, 2026-12-03); public-domain US government data; facts only | D-010 |

## D-001 Route (2026-12-03)

**Decision.** Continuous thermal (non-catalytic) pyrolysis of sorted mixed PE/PP packaging waste
in one line: bale breaker and shredder (X-101), belt dryer heated by the flue gas (D-101), a
single-screw melt extruder with a degassing zone (X-102), an **indirectly gas-fired rotary
kiln at 748 K (475 degC)** (R-201) with a char discharge and a water-cooled, nitrogen-blanketed
char screw (E-205), a hot condenser at 573 K whose wax returns to the kiln (E-301, V-301), a
water-cooled oil condenser at 313 K (E-302, V-302), a caustic scrubber for the gas and the
extruder vent (C-401), and a splitter that sends a third of the clean gas to the kiln's burners
(H-201, air preheated in E-202) and exports the rest. The product is raw oil, not upgraded.

**Reactor: rotary kiln, not a stirred tank.** The bales carry inerts, PET and PVC, and those
end as char (D-006). A kiln moves the char and the inerts continuously to its discharge end and
its heated wall grows with its length; a melt-phase stirred tank accumulates char and inerts in
the melt, fouls its heated wall and must be drained or run in batches, and its heat transfer
area grows only with the square of its size. SRC-9 (section 3.4.4) names continuous feeding of
the melt the first design challenge and counts fluidised beds and screw kilns as the reactor
types free of scale-up problems; a rotary kiln is the screw kiln's larger relative. The
temperature, 475 degC, is the middle of the 450-500 degC asked for in #647, below the 500 degC
of SRC-2 and SRC-3 (which favours liquid over gas, not quantified here).

**Rejected.** A stirred-tank reactor (above). A fluidised bed (SRC-2's pilot): it dilutes the
pyrolysis gas with fluidising gas and needs a sand and char separation, and its short vapour
residence gives a different product slate than the sources used here. An auger (screw) reactor:
the same function as the kiln at a smaller scale. Catalytic pyrolysis, hydrothermal liquefaction
and gasification: other technologies (SRC-1 Annex A.5). Upgrading of the oil (hydrotreating,
fractionation) and steam cracking: downstream, outside the boundary, as in the Tier 1 entry.
Selling the wax: SRC-1 assumes a naphtha-like target, so the wax is cracked to extinction (D-005).
Washing of the bales: not modelled (D-004).

## D-002 Capacity, functional unit, cut-off and multi-functionality (2026-12-03)

**Capacity.** One line of 5 t/h of bales as received (ASSUMED), 40 kt/a in 8000 h (ASSUMED). SRC-1
(Annex A.5) notes that no plant above 50 kt/a operated so far. A normalisation basis: every
exchange scales with the feed.

**Functional unit.** 1 kg of raw pyrolysis oil at the oil-gas separator (stream S18), 0.690 kg
per kg of dry feed, 1.525 kg of bales per kg of oil.

**The waste input and the cut-off (an open maintainer decision).** The library's cut-off model
(docs/system-model.md section 3) lets material sent to recycling leave its producer without
burden and makes the recycler carry the treatment, without credit for avoided primary material.
The bales therefore enter free (`feed:MPO`, `free: true`), as waste-incineration-1 (D-002, merged
tonight) takes its waste and sulfur-recovery-1 (D-010, merged tonight) its acid gas. The cut-off point
is put at the **sorted bale at the plant gate**: collection, transport and sorting to the DKR
323-2 fraction (SRC-1 Annex A.3: about 65 % yield from mixed plastic waste, 20-50 EUR/t) stay
with the waste system, and everything from the bale on (shredding, drying, the plant) is this
entry's. That point is a reading of section 3, which does not say where sorting belongs; it is
recorded here and in the PR as **open for the maintainer**: if sorting is to be carried by the
recycled material, a sorting step (electricity, the rejects to incineration) must be added in
front of `feed:MPO`. The polymers' producers (polyethylene-1, polypropylene-1, pet-1, which
coverage.yaml lists as feeding this entry) are therefore **not** linked: their burden stays with
the first life under cut-off.

**Multi-functionality.** The raw oil and the exported gas are co-produced fuels and feedstocks:
energy (LHV) allocation (docs/system-model.md section 2, step 2), as the shared lci/mappings.yaml
`allocation.plastic-pyrolysis-1` decides. The LHVs are now the model's: the oil 42.0 MJ/kg
(Channiwala and Parikh on the oil lump, benzoic acid and organic chlorides), the gas 46.4 MJ/kg
(formation enthalpies of its components, with its CO2 and N2); the Tier 1 entry took IPCC
category defaults (naphtha 44.5, ethane 46.4). Shares: 76.6 % to the oil, 23.4 % to the gas
(mass allocation 78.3 %, lca/results.md). The char is a residue to treatment (a gap, D-011), the
scrubber bleed a wastewater.

## D-003 The feed (2026-12-03)

**Decision.** Bales of sorted flexible and rigid PE/PP packaging (the DKR 323-2 fraction, SRC-5)
as received, wt%: water 5.0, PE 63.5, PP 25.5, PET 3.0, PVC 1.0, inerts 2.0.

- Polyolefins 89.0 % as received, 93.7 % of the dry matter: inside DKR 323-2's purity of at least
  90.0 wt% (SRC-5).
- PE:PP 2.5:1, the ratio of DKR-350's 42-45 % PE to 17-18 % PP (SRC-2; 43.5 / 17.5 = 2.49).
- PET 3.0 wt%: below DKR 323-2's limit of 5.0 wt% for PET items.
- PVC 1.0 wt% (ASSUMED): DKR 323-2 sets no PVC limit (it falls under the other impurities, < 3.0
  wt%); SRC-1 (section 2.3.4.1) understands technology providers to tolerate up to about 2 wt%.
- Inerts 2.0 wt% (ASSUMED): metals (DKR 323-2: < 1.0 wt% other metal items), glass, stones and
  the mineral fillers of the films, lumped as silica (ASH).
- Water 5.0 wt% (ASSUMED): the specification asks for dry storage and gives no limit; DKR-350, a
  mixed stream with 8 % paper and board, had 14 wt% (SRC-2).

**Left out**, so the feed is cleaner than real bales: paper and board (DKR 323-2: < 3.0 wt%),
EPS and other plastics, food residues, additives, aluminium laminates. They would add char,
water, CO and CO2 to the gas, oxygen and nitrogen to the oil (SRC-2's oil has 1.27 wt% O against
0.76 here). The polymers are per repeat unit (PEU C2H4, PPU C3H6, PET C10H8O4, PVC C2H3Cl), their
chain ends neglected, as polyethylene-1 and polypropylene-1 carry them (core#410, L-1). All
carbon is fossil.

## D-004 Pretreatment (2026-12-03)

- **Shredding** (X-101): bales to flakes, mass unchanged (core's propagate does not pass a
  Crushing step through, so S2 is typed as S1, L-4). Coarse metals taken out are recyclables
  inside the inerts' mass (an output cut-off, lca.yaml).
- **Drying** (D-101): from 5 to 0.5 wt% water (ASSUMED), on a belt dryer whose air is heated by
  the flue gas (E-203, Q7). Heat: the water evaporated (2442 kJ/kg at 298 K plus the vapour's
  warming to 373 K) over a dryer efficiency of 70 % (ASSUMED), 231.8 kW. The drying air is not
  counted (only the water it carries away, S3 to DRYV).
- **Washing: not modelled.** SRC-1 (Annex A.4) says mixed polyolefins may need washing; SRC-4
  found that washing does not change the oil/wax yield but lowers the halogens and inerts. It
  would add water, a wastewater and about 0.1 kWh/kg of electricity (SRC-2). The feed here is
  taken as clean enough (D-003); a washing line is an open input.

## D-005 Pyrolysis yields, the wax reflux and the condensation train (2026-12-03)

**Raw oil yield: 0.690 kg per kg of dry feed** (S18, 3279.2 kg/h from 4750 kg/h of dry matter),
the central value of SRC-1's 67-71 % (69 %) operational yield to raw oil. SRC-1 calls it the
yield of "input feedstock"; it is taken here per kg of the dried feed entering the extruder
(ASSUMED reading). The script sets the polyolefins' oil share so that the oil, with PET's benzoic
acid and the organic chlorides, reaches 0.69; the rounding of the oil lump to whole atoms moves
it to 0.6904. Per kg of bales as received: 0.656.

**What else comes out.** SRC-1 names the other outputs (wax, char and gases) but gives no split.
Here: no polyolefin char (SRC-3, Table 1: 0 wt% solid for PE and PP at 500 degC); the
polyolefins' non-oil part is gas, 28.5 % of them; the wax is cracked to extinction (below); char
only from PET, PVC and the inerts (D-006). The non-condensable gas without the nitrogen is 1307
kg/h, **27.5 % of the dry feed**, between SRC-2's 25.4 % (unwashed) and 28.3 % (washed) for
DKR-350 in a continuous fluidised bed at 500 degC. SRC-3's laboratory batch runs give 4-7 % gas
and 80-91 % oil/wax for the polyolefin categories: the long vapour residence of a kiln cracks
more to gas, which SRC-1's industrial 67-71 % reflects.

**Gas composition.** The polyolefins' gas takes the hydrocarbons and hydrogen of SRC-2's Table 2
(unwashed DKR-350, wt%: H2 2.23, CH4 9.99, C2H4 15.62, C2H6 3.58, C3H6 30.86, C3H8 4.16; renormalised
over their 66.44 %); CO and CO2 there come from PET and paper, benzene and toluene would condense.
Applying it to pure polyolefins is ASSUMED; SRC-2 reports no C4. The hydrogen is the closing
term of the element balance and ends 4.0 % below its source share. PE and PP take the same slate
per CH2 (ASSUMED; SRC-3 shows a little more gas from PP).

**Oil lump.** One component, C16H27 (H/C 1.69): the carbon the gas leaves, the hydrogen the gas
leaves. Real raw oil is a C5 to C30 mixture; an H/C below 2 means dienes, naphthenes and some
aromatics (SRC-3's 13C NMR: 1.3-2.5 % aromatic carbon for the polyolefin categories). The oil's
hydrogen, 12.2 wt%, lies above SRC-2's 11.34-11.95 % for oils from DKR-350 (with PS and PET).

**Wax reflux.** A quarter of the polyolefin goes to wax (C30H60) in a pass, and 60 % of the
refluxed wax cracks per pass (both ASSUMED, no source): the hot condenser at 573 K (E-301)
condenses it and V-301 returns it to the kiln (S9, a tear, 1854 kg/h). The two numbers set the
reflux and its re-evaporation heat (346 kW, D-008), not the net yields, because the cracked wax
gives the same slate per CH2.

**Condensation.** Sharp component splits (ASSUMED): the wax at 573 K; the oil lump, the benzoic
acid and the organic chlorides at 313 K; H2, C1-C3, CO2, HCl and N2 stay gaseous. A real oil
condenser shares the C4-C6 between gas and oil, and the oil's heavy end overlaps the wax (core
cannot flash the lumps, L-2). Condenser duties from the script with n-hexadecane (oil) and
n-triacontane (wax) as surrogates (SRC-11): 1054.9 and 1088.7 kW.

## D-006 Contaminants, the extruder, char and nitrogen (2026-12-03)

- **Extruder** (X-102): melts the dry flakes to 573 K; its degassing zone under slight suction
  draws off the residual water and the HCl of **90 % of the PVC** (ASSUMED), which loses its HCl
  in its first decomposition step at these temperatures; the polyene left (PVCR) chars in the
  kiln. The vent joins the pyrolysis gas in C-401: an air-ingress path into the fuel gas,
  named in D-010 with its safeguards. Drive: the feed's enthalpy rise (polyethylene-1's HDPE heat capacities 2.3 and 2.6 kJ/(kg
  K) and heat of fusion 188.6 kJ/kg, ASSUMED there and applied to the whole dry feed) over a 93 %
  drive: 1235.2 kW. Sending the HCl to the scrubber before the kiln keeps it out of the
  condensers (D-010).
- **PVC in the kiln** (the other 10 %): 60 % gives HCl and char (DHC_KILN), 40 % organic
  chlorides (OCL, counted as chloroprene). That puts 2 % of the feed's chlorine into the oil,
  **173 mg Cl per kg of oil** (ASSUMED), the order of SRC-4's "above 150 ppm" for oil/wax from
  washed DKR-350. SRC-1 quotes chlorine in such oils above steam-cracker specifications by a
  factor of up to 485: the oil needs dechlorination in upgrading (outside the boundary).
- **PET** (3 wt%): model stoichiometry C10H8O4 -> C7H6O2 (benzoic acid) + CO2 + 2 C + H2:
  63.5 wt% condensable, 23.9 % gas, 12.5 % char. SRC-3's DKR-350 PET category gave 54 % oil/wax,
  18 % gas and 23 % solid: the model gives less char and more condensable (ASSUMED stoichiometry;
  PET is 3 % of the feed). Its benzoic acid puts 0.76 wt% oxygen into the oil and sublimes and
  plugs cold lines (D-010).
- **Char**: 137.2 kg/h, **2.9 % of the dry feed** (CHR 37.2, inerts 100 kg/h), 41.8 g per kg of
  oil. Lower than SRC-2's 6.6 % solids (DKR-350, with PET and paper) and SRC-8's US survey median
  of 9 wt%: the modelled bales are cleaner (D-003). It leaves the discharge end at 748 K and is
  cooled below 333 K under nitrogen in the screw (Q10 at 1.0 kJ/(kg K), ASSUMED).
- **Nitrogen**: 10 kg per t of bales (ASSUMED) for the feed hopper, the extruder throat, the
  kiln's rotary seals and the char screw; it ends in the gas (burnt or exported).

## D-007 Gas cleaning (2026-12-03)

The gas from V-302 and the extruder vent (water vapour and HCl) go to a packed caustic scrubber
(C-401). NaOH 50 wt% (chlor-alkali-1) is dosed under pH control at 1.02 mol per mol of HCl
(ASSUMED); 99.9 % of the HCl is absorbed (ASSUMED), the rest is burnt or exported with the gas.
At a pH held near neutral the caustic takes up little CO2 (ASSUMED; the CO2 absorption is not
modelled, so the caustic is a lower value). Make-up water keeps the bleed at 8 wt% NaCl
(ASSUMED): 572 kg/h to wastewater treatment. The scrubber is adiabatic in the model
(process/simulation.yaml); the gas leaves dry (its water saturation not modelled). The real gas
of mixed bales also holds CO (SRC-2: 6.64 wt%), which the modelled feed does not form (D-003).

## D-008 Energy balance of the kiln and the furnace (2026-12-03)

**Heat demand.** SRC-1 (reporting Netsch et al. 2024, not read) gives the theoretical heat
demand of pyrolysis as 5 % (4-6 %) of the calorific value of the plastics and the practical
demand of real reactors as close to 10 %. The kiln's heat is read as **10 % of the dry feed's LHV
(41.8 MJ/kg dry, Channiwala and Parikh), less the extruder's melt heat (1148.7 kW), plus the
wax reflux's re-evaporation (345.6 kW): Q4 = 4714.4 kW** delivered by the furnace (ASSUMED
reading). The Tier 1 entry read the 10 % as fuel fired.

**Cross-check from the model.** The plastic's physical demand (the products' LHV over the
feed's, the vent's vapour, the condensers and the char cooler, on the model's LHVs) is 3055 kW,
5.5 % of the feed's LHV, or 4.9 % without the wax reflux: inside SRC-1's 4-6 %. The difference
between the practical and the physical demand, **2808 kW, is carried as the kiln's losses (Q11,
the closing term)**: wall and radiation losses, heat-up and the uneven heat transfer of a real
reactor. It is large (48 % of the 5863 kW put into the plastic by the furnace and the extruder) and is the main uncertainty of the
energy side. With the theoretical 5 % instead, the fuel would be about half.

**Furnace.** The clean gas is burnt completely (CO and unburnt hydrocarbons not modelled) with
air preheated to 573 K (E-202, 614.6 kW) at 3 mol% O2 in the wet flue gas (core's design
specification `air`, ASSUMED); the flue gas leaves the kiln's heating jacket at 873 K (ASSUMED,
125 K above the kiln) and the casing loses 2 % of the heat fired (ASSUMED). The script solves the
fuel: **445.7 kg/h of gas, 32.9 % of the clean gas (the split of S401), 5739.7 kW fired, 10.4 %
of the feed's LHV** (12.5 % with the extruder's melt heat); SRC-2 assumed 15 % for its pyrolysis
from a technology provider. The flue gas gives the air preheat and the dryer's heat and leaves at
564 K (S32): a further 0.4 MW could be recovered (an open item). The adiabatic flame of the
preheated air is 2398 K; burner design (flue-gas recirculation, the jacket's temperature limits)
is beyond the concept.

**Emissions of the firing.** The flowsheet's flue gas carries CO2 (fossil, 379 g per kg of oil
unallocated), water, N2, O2, Ar and the HCl slip. CH4 and N2O come from an emission estimate
with the IPCC 2006 refinery-gas defaults (1 and 0.1 kg/TJ, SRC-7) on the fired LHV, as the Tier
1 entry counted them. NOx, CO and particulates are an emission exclusion (no open source).

**Closure.** scripts/balance.py closes the plant's energy on the LHV basis to 0.00 kW (in: the
dry feed's LHV less its water's latent heat, and the electricity; out: the products' LHV, the
stack, the condensers, the char cooler, the losses and the dryer's exhaust), with the scrubber's
neutralisation heat left out.

## D-009 Electricity and utilities (2026-12-03)

Electricity 1720.2 kW, **344 kWh per t of bales, 525 kWh per t of oil**: shredder 385 kW (0.077
kWh/kg, SRC-2), extruder 1235.2 kW (D-006), other drives 100 kW (kiln drive, conveyors, wax
reflux pump, scrubber pumps, gas blower, air and ID fans; 20 kWh/t ASSUMED). SRC-8's US survey
gives 429 kWh per t of liquid (median, with upgrading, about 2016); the extruder that melts the
whole feed electrically puts this design above it. SRC-2's agglomeration (0.55-0.75 kWh/kg at 170
degC) is a different step. Cooling water (25/35 degC, ASSUMED) takes 2159.4 kW: the hot
condenser (in practice tempered water above the wax's pour point), the oil condenser and the char
screw.

## D-010 Hazards (2026-12-03)

- **Flammable pyrolysis gas.** About a third of its moles is hydrogen, the rest C1-C3; it is
  flammable over a wide range. The kiln runs at a slight overpressure with nitrogen-purged
  rotary seals so that air cannot enter; an oxygen analyser on the vapour line and a nitrogen
  purge before start-up and after a trip; a flare (not modelled) takes the gas at start-up,
  upsets and when export is not possible. Gas leaks at the seals, the condensers and the
  blower are fire and explosion sources (area classification at basic engineering).
- **Air ingress through the extruder's degassing vent into the fuel gas.** The degassing zone
  runs under slight suction (D-006), and its vent (S6) joins the pyrolysis gas in the scrubber
  C-401, whose clean gas fires the kiln burners and is exported. A vacuum vent on a melt
  extruder draws air through the feed throat, a starved screw or a leaking vent seal, so air
  could enter the fuel-gas system and form a flammable mixture with its hydrogen and C1-C3.
  Concept-level answer (to be fixed at basic engineering): a nitrogen sweep at the vent port and
  the feed throat so the vent carries nitrogen rather than air; an O2 analyser on the vent line
  and one on the scrubber outlet (S25) with a trip that diverts the vent to the flare (or to its
  own caustic scrubber and atmosphere) and isolates the fuel gas from the burners and the export
  on high O2; flame arresters on the vent line. The alternative, a vent with its own scrubber
  that never joins the fuel gas, removes the path and is the option to compare first. The
  flowsheet keeps the joined route and models S6 without air (an ASSUMED leak-free, nitrogen-swept
  vent).
- **Wax and oil fires: above the auto-ignition temperature.** The wax at 573 K and the vapour
  leaving the kiln at 748 K are not only above their flash points but above their auto-ignition
  temperatures. Long-chain paraffins auto-ignite low: n-hexadecane, the oil's surrogate, at 202
  degC (475 K; HSDB via PubChem CID 11006; 401 degF, 478 K, in CAMEO Chemicals; SRC-12), n-decane
  at 508 K (IEC 60079-20-1 (2010) via `chemicals` 1.5.2, SRC-11). The 748 K vapour is above even propylene's 728 K
  (IEC 60079-20-1 via `chemicals`; NFPA 497: 733 K) and propane's 723 K. **A leak from the kiln
  outlet, the vapour line, the hot condenser, the wax drum, the reflux pump or the heat-traced wax
  lines ignites on contact with air, without an ignition source**, so ignition-source control
  (area classification) gives no protection there. The protection is leak-tight construction
  (welded joints, few flanges, seal-less or double-sealed reflux pump), the kiln's slight
  overpressure kept low and its nitrogen-purged seals, leak and fire detection, emergency
  isolation and depressuring of the kiln to the flare, and passive and active fire protection
  of the hot section (basic engineering). The oil tanks (313 K, below the oil's auto-ignition
  temperature) take a nitrogen blanket and vapour return. Benzoic acid and terephthalic fragments from PET sublime and plug cold lines and the
  condenser, which can block the vapour path and pressurise the kiln: relief and plugging
  detection (differential pressure) at basic engineering.
- **HCl from PVC.** HCl is toxic and, with water, highly corrosive: the extruder's vent line is
  heat-traced above the acid dew point; the scrubber's pH and caustic supply are monitored; a
  scrubber failure sends HCl to the burners and the stack. Chlorine that reaches the kiln corrodes
  the condensers (materials selection at basic engineering). Caustic soda is corrosive to skin
  and eyes.
- **Char self-heating.** Fresh char is reactive and can self-heat or ignite on contact with air:
  it is cooled below 333 K under nitrogen in the screw and stored in an inerted bin with
  temperature and CO monitoring.
- **Others.** Dust explosions in the shredder and the flake handling; nitrogen asphyxiation in
  enclosed spaces; hot surfaces of the kiln and the furnace (748-873 K); a burner management
  system with flame supervision for the gas burners; CO in the gas of real bales (D-007).

## D-011 Preliminary gate-to-gate LCI (2026-12-03)

Generated with `cheme assess lca --write` from the flowsheet (lca/lca.yaml, per kg of raw oil,
energy allocation, D-002).

- **Free:** the bales (cut-off, D-002) and the combustion air; the losses (AMBIENT).
- **Linked in the Atlas build (lca/mappings.yaml):** caustic soda 50 wt% to chlor-alkali-1
  `product:NAOH`, kg for kg of solution; nitrogen to asu-1 `product:GANP`. Through the shared
  vocabulary by their slugs: electricity, process water, cooling water, wastewater (the bleed,
  a unit proxy that does not see its salt).
- **Gap:** the char's treatment (landfill or incineration not decided; no shared treatment
  entry).
- **Emissions:** CO2 (fossil), HCl, CH4 and N2O (estimate) to air, high stack; water, N2, O2, Ar
  free; the template's other components at 0 kg, as elementary flows where they have a CAS
  number and as `missing:` lumps otherwise (as npk-fertilizers-1), so the strict build lists
  them as gaps of 0 kg rather than needing new shared pass-through decisions.
- **The oil's LHV** (42.0 MJ/kg) differs from the registry's 44.5 MJ/kg (an IPCC naphtha
  default): lca/mappings.yaml gives the `properties_reason`.
- **Excluded, declared:** NOx, CO and particulates of the furnace; dust, odour and VOC of the
  shredder and the dryer; fugitives; flaring; the bleed's organics; natural gas for start-up;
  collection and sorting (cut-off); upgrading. The energy is not far below the open figures
  (D-008, D-009), so no energy gap is hidden.
- `cheme assess lca --balance` closes mass and C, H, O, N, Cl, Na, Si and Ar to better than
  0.001 %. The screening carbon footprint (open DESNZ factors, climate only, partial) is 0.291 kg
  CO2-eq per kg of oil with energy allocation: the furnace's CO2 only, every purchased input a
  gap in core's own LCA (lca/results.md).

## D-012 Tier 1 against Tier 2, and the Tier 1 dataset (2026-12-03)

The Tier 1 dataset `lca/datasets/plastic-pyrolysis-mixed-polyolefins.yaml` is removed, as
waste-incineration-1, vcm-1 and adipic-acid-1 removed theirs (same product, superseded); its
sources are kept above (SRC-1, SRC-6 to SRC-9). Per t of raw oil:

| | Tier 1 | Tier 2 |
|---|---|---|
| feed | 1449 kg of pure (CH2)n | 1525 kg of bales (1449 kg dry, 5 % water, PET, PVC, inerts) |
| electricity | 429 kWh (US survey) | 525 kWh (shredder, extruder, drives) |
| gas fired | 137 kg | 136 kg (10 % reading now net of the extruder's heat, plus the wax reflux) |
| gas exported | 185 kg | 277 kg (more gas: 27.5 % of the dry feed against 22 % from the model compounds) |
| char | 128 kg (model compounds) | 42 kg (PET, PVC, inerts; no polyolefin char, SRC-3) |
| fossil CO2 | 399 kg | 379 kg |
| new | | HCl to the scrubber, 19.5 kg caustic 50 wt%, 139 kg water, 175 kg bleed, 15 kg nitrogen, 0.66 MWh cooling water |
| allocation to the oil | energy, IPCC category LHVs | energy, the model's LHVs: 76.6 % |

## D-013 Benchmarks (2026-12-03)

`benchmarks/chemical-recycling.yaml` keeps its two KPIs, re-bound to the new dataset keys:

- **Oil per mass of plastic waste fed** (`product:OIL / feed:MPO`): 0.656 kg/kg against SRC-8's
  US range of 0.60-0.80 (liquid after upgrading): **inside**, in its lower third. Not independent
  of the design in spirit (the yield is SRC-1's), but SRC-8 is not the yield's source.
- **Electricity per t of raw oil**: 525 kWh/t; `no_open_reference` stays (no second open figure;
  SRC-8 is the Tier 1 value's own source).

## D-014 Consumers and related work (2026-12-03)

A grep of `processes/*/lca/mappings.yaml` for the oil, the gas and this entry's id finds no
consumer: no library process cracks naphtha or upgrades pyrolysis oil yet (ethylene-1 cracks
ethane). Issue #339 (linked LDPE and PP recycling inventories) reproduces a PE pyrolysis to
olefins at another severity in `benchmarks/reproductions/recycling-symbiosis-lci/`; this entry
gives raw oil, not olefins, and leaves #339 open. polyethylene-1's DESIGN.md (D-010) says this
entry takes post-consumer waste burden-free under cut-off, which stays true (D-002).

## Method and dependency table

| quantity | method | where |
|---|---|---|
| flows and compositions | core propagate: conversion steps, component separators, mixer, splitter, a tear (wax), a design specification (air) | process/flowsheet.yaml |
| cracking stoichiometry | element balance on a sourced yield and gas composition | scripts/balance.py, process/reactions.yaml |
| caustic and water | chlorine balance | scripts/balance.py |
| energy streams, flue temperatures, the fuel split | LHVs (Channiwala-Parikh, Hfg), ideal-gas enthalpies, surrogates | scripts/balance.py |
| LCI | core assess lca | lca/ |

## Core features used (core 1.13.0)

Conversion steps with lumped reactions; component separators (`recovery:`); a mixer and a
splitter; a tear on the wax reflux (converged by Broyden with the specification); a design
specification for the combustion air; `simulation.yaml` adiabatic mode for the scrubber;
`assess lca` with an emission estimate, energy allocation and the element balance.

## Core limits hit (each a candidate core issue)

- **L-1 No yield model for a cracked polymer.** Pyrolysis gives a product distribution; a
  conversion reaction needs fixed coefficients, so the script computes them from the yield and
  the gas composition (exact decimals so the element balance closes), and the wax cracks one pass
  later than it forms (reactions act on a step's inlet). Commented on **core#410**.
- **L-2 No pseudo-components or lump properties.** The oil and wax lumps have no vapour pressure
  or enthalpy, so the condensers are sharp splits and every duty is the script's with
  surrogates; the polymers and the char have no enthalpy either. Commented on **core#44**.
- **L-3 Rounded mole fractions.** Calculated compositions written to 6 significant digits sum to
  1.000001 for four gas streams, and the built BFD/PFD then carry 7 `pydexpi_composition_fractions`
  warnings in `cheme validate`. Opened **core#418**.
- **L-4 Crushing is not a pass-through step** in propagate: S2 is typed as S1. Commented on
  **core#407**.

## Open inputs

- The cut-off point (sorted bale or mixed waste before sorting): a maintainer decision (D-002).
- An open, sourced split of oil, wax, gas and char for a continuous kiln on DKR 323-2 bales, and
  a measured composition of its oil (C, H, O, Cl) and gas (CO, C4).
- The practical heat demand (D-008): the 2.8 MW of kiln losses rest on SRC-1's "close to 10 %".
- Washing of the bales; paper and other plastics in the feed; NOx and CO of the burners; the
  char's fate; heat recovery from the 564 K stack.
