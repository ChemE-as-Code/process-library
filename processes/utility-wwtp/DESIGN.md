# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.

Wastewater treatment by activated sludge, a library utility (process-library#45, #124): the
Atlas's treatment service for the wastewater of about 90 library plants. Upgrade of the Tier 1
dataset (a first-principles model at an ASSUMED design COD of 1 kg/m3, 2026-11) to a concept
entry: design basis, a flowsheet solved by core with closed mass and element balances, a
balance script for what core cannot model, and the Atlas LCI dataset written from the
flowsheet. Out of scope: P&IDs, layout, HAZOP, TEA, datasheets (concept stage, the data model
will change). Starting point 2026-12-03: library `main` 13392768, cheme-as-code 1.13.0.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Alex, J., Benedetti, L., Copp, J., Gernaey, K. V., Jeppsson, U., Nopens, I., Pons, M.-N., Rieger, L., Rosen, C., Steyer, J. P., Vanrolleghem, P., Winkler, S. (2008) Benchmark Simulation Model no. 1 (BSM1), technical report LUTEDX/(TEIE-7229)/1-62, Lund University, https://www2.iea.lth.se/publications/Reports/LTH-IEA-7229.pdf | section 2: two anoxic tanks of 1000 m3 and three aerated of 1333 m3, a 10-layer settler of 1500 m2 and 4 m, average dry-weather flow 18 446 m3/d; Table 2: i_XB 0.08, i_XP 0.06 g N/g COD; Table 5 (steady-state influent): S_I 30, S_S 69.50, X_I 51.2, X_S 202.32, X_B,H 28.17 g COD/m3, S_NH 31.56, S_ND 6.95, X_ND 10.59 g N/m3, S_ALK 7.00 mol/m3; Table 6: S_O 1.72, 2.43, 0.491 g/m3 in tanks 3 to 5, S_NO 10.4 g N/m3 in tank 5; Table 8 (settler, steady state): Q_e 18 061, Q_r 18 446, Q_w 385 m3/d, underflow X 6394 g SS/m3, discharge S_I 30, S_S 0.889, X_I 4.39, X_S 0.188, X_B,H 9.78, X_B,A 0.573, X_P 1.73 g COD/m3, S_NO 10.4, S_NH 1.73, S_ND 0.688, X_ND 0.0135 g N/m3, X 12.50 g SS/m3; underflow X_I 2247, X_S 96.4, X_B,H 5005, X_B,A 293, X_P 884, X_ND 6.90; S_ALK 4.13 mol/m3 in discharge and underflow; Table 9: effluent limits N_tot < 18 g N/m3, COD < 100, S_NH < 4, TSS < 30, BOD5 < 10 g/m3; section 6: aeration energy AE = S_O,sat / (1.8 x 1000) x sum(V_i K_La,i), valid for Degremont DP230 porous disks at 4 m immersion; pumping energy 0.004 Q_a + 0.008 Q_r + 0.05 Q_w kWh/m3; mixing 0.005 kW/m3 of an unaerated tank; Appendix 2 (open loop, dry weather): AE 3341, PE 388.2, ME 240 kWh/d | read; open technical report, facts only | D-002, D-003, D-007, D-012 |
| SRC-2 | processes/wwtp-mle of this library: inputs/reference-streams.json, the EXPOsan 1.5.3 / QSDsan 1.5.3 ASM1 run of the BSM1 plant (200 days, constant influent) | influent COD 381.19, TN 54.43 g/m3; effluent 18 061 m3/d, COD 47.55, TN 14.02, NH4 1.736 g/m3; WAS 385 m3/d, COD 8556, TSS 6394 g/m3; rerun in this work (same versions): K_La 240, 240, 84 1/d, DO_sat 8 g/m3, oxygen transferred 4634 kg/d (251.1 g/m3), N2 formed 27.52 g N/m3 | library (CC-BY-4.0), its notices kept in that folder | D-002, D-003 (cross-check) |
| SRC-3 | IPCC 2019 Refinement, Vol. 5 ch. 6, defaults as quoted by the US EPA: Inventory of U.S. Greenhouse Gas Emissions and Sinks 1990-2019 (2021), ch. 9 p. 9-2 (the domestic wastewater N2O update: the emission factor for centralized aerobic systems updated from 0 to 0.016 kg N2O-N/kg N, after the 2019 Refinement), and 1990-2022 (2024), ch. 7 p. 7-51, Eq. 7-47 (Tier 1 factor for wastewater discharged to aquatic environments, 0.005 kg N2O-N/kg N, IPCC 2019), ch. 7 pp. 7-36 to 7-37, Eq. 7-25 (industrial effluent, Tier 1: discharged COD times 0.028 kg CH4/kg COD, IPCC 2019); p. 7-45 and p. 7-51 use 0.015 kg N2O-N/kg N for aerobic plants, on p. 7-45 as a U.S.-specific factor, from the IPCC emission factor database (2022) | the IPCC chapter itself was not reachable (HTTP 403 from the IPCC server, 2026-12-03 and again 2026-12-25); the values are as the US EPA, a public-domain source, states them | read (EPA 2024 ch. 7 again 2026-12-25; the 2021 ch. 9 page on 2026-12-03 only); IPCC not read | D-005, D-017 |
| SRC-4 | US EPA GHG Inventory 2024, ch. 7, footnote 7 (p. 7-26) and footnote 9 (p. 7-34) | B0 0.25 kg CH4/kg COD for industrial wastewater; MCF 0.03 for aerobic domestic treatment (IPCC 2019 Table 6.3); MCF 0 for aerobic industrial systems in the EPA's industrial estimate | read | D-005 |
| SRC-5 | EXPOsan 1.5.3 / QSDsan 1.5.3 (open source), exposan/bsm1 ASM2d branch, as processes/wwtp-a2o uses it | the ASM2d influent of the same BSM1 flow (S_PO4 9.01 g P/m3, S_NH4 40.04 g N/m3, the same 381.19 g COD/m3); total phosphorus 12.5256 g P/m3 with QSDsan's default i_P (biomass 0.02, X_S 0.01, X_I 0.01, S_F 0.01 g P/g COD), evaluated in this work | software, run in this work; facts only | D-002, D-008 |
| SRC-6 | Prohaska, T. et al. (2022) Standard atomic weights of the elements 2021, Pure Appl. Chem. 94:573 | molar masses | as chemicals/chemicals.yaml | materials, dataset |
| SRC-7 | Council Directive 91/271/EEC concerning urban waste water treatment, OJ L 135, 30.5.1991, as amended, read in the legislation.gov.uk rendering of the EU text (https://www.legislation.gov.uk/eudr/1991/271/annex/I) | Article 2(6): 1 p.e. is 60 g BOD5 per day; Annex I Table 2 (discharges to sensitive areas): total P 2 mg/l (10 000 to 100 000 p.e.) or 1 mg/l (above 100 000 p.e.), or at least 80 % reduction, as annual means | EU legislation, reuse with attribution; facts only | D-008 |
| SRC-8 | Directive (EU) 2024/3019 concerning urban wastewater treatment (recast), OJ L, 12.12.2024, https://eur-lex.europa.eu/eli/dir/2024/3019/oj, read in the LawPlayer rendering of the EU text and again in the EUR-Lex text (https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=OJ:L_202403019, 2026-12-03, #696) | Annex I Table 2: total P 0.7 mg/l (10 000 to below 150 000 p.e.) or 87.5 % reduction, 0.5 mg/l (150 000 p.e. and above) or 90 %; Article 7(1): 150 000 p.e. and above by 31 December 2039 (30 % by 2033, 70 % by 2036); 7(3): agglomerations of 10 000 p.e. and above discharging to eutrophication-sensitive areas by 31 December 2045 (20, 40, 60 % by 2033, 2036, 2039); Annex I Part C point 4(c): annual means; concentration or reduction applies | EU legislation, reuse with attribution; facts only | D-008 |
| SRC-9 | US EPA (2010) Nutrient Control Design Manual, EPA/600/R-10/100, August 2010, read in the EPA's own copy (https://19january2025snapshot.epa.gov/sites/default/files/2019-08/documents/nutrient_control_design_manual.pdf, the archived epa.gov page; also https://pdhonline.com/courses/c427/600r10100.pdf) | ch. 3, p. 3-3: the dose is counted as mol metal per mol of the influent's soluble P; the stoichiometric 1 mol per mol is commonly observed above about 1.0 mg P/l effluent, higher ratios below; Eq. 3-2 (WEF and ASCE 2009, charges omitted): one ferric chloride, one H2PO4- and two HCO3- give FePO4, three chloride and two CO2; p. 3-4: ferric doses above 1.5 to 2.0 mol Fe per mol initial soluble P remove 80 to 98 % of the soluble P (Smith et al. 2007), below 0.10 mg/l takes about 6 or 7; p. 3-6: Eq. 3-6, Fe(III) + 3 H2O -> Fe(OH)3 + 3 H+ for the iron beyond the phosphate; metal salt added to the secondary stage for 0.5 to 1.0 mg P/l at a dose in the range of 2.0 (WEF and ASCE 2009) | read (2026-12-03, ch. 3 pp. 3-3 to 3-6); US government work, public domain; facts only | D-008, D-012 |

| SRC-10 | Krampe, J. (2013) Energy benchmarking of South Australian WWTPs, Water Sci. Technol. 67(9), 2059-2066, doi:10.2166/wst.2013.090, accepted version in the repository of TU Wien (https://repositum.tuwien.at/bitstream/20.500.12708/117/2/Krampe%20Joerg%20-%202013%20-%20Energy%20benchmarking%20of%20South%20Australian%20WWTPs.pdf) | manuscript p. 4, Table 2 (after Haberkern et al. 2008 for the German environment agency, not read): aeration of activated-sludge plants 10 kWh per p.e. (60 g BOD5/d) and year as the target (best performance, above 5000 p.e.) and 16 as the guide number (average observed performance, above 10 000 p.e.); manuscript p. 5: the numbers hold for at most 250 l per p.e. and day, an influent lift up to 3 m and N/BOD5 below 0.2 | read (2026-12-25); open accepted manuscript, copyright IWA Publishing, facts only | D-016 |
| SRC-11 | Siatou, A., Manali, A., Gikas, P. (2020) Energy Consumption and Internal Distribution in Activated Sludge Wastewater Treatment Plants of Greece, Water 12(4), 1204, doi:10.3390/w12041204 | Table 2 and section 3: 17 whole plants of 290 to 27 350 m3/d with nitrogen removal, 0.128 to 2.280 kWh/m3, mean 0.903; one plant at 0.13, the next lowest at 0.44; aeration 67 % on average | read (2026-12-25); CC BY 4.0, facts only | D-016 (context) |
| SRC-12 | NYSERDA (2008) Statewide Assessment of Energy Use by the Municipal Water and Wastewater Sector, Final Report 08-17 | Table 10 (p. 4-3): activated-sludge plants of 1 to 5 million US gallons per day use 1340 kWh per million gallons on average (0.354 kWh/m3), whole plants | read (2026-12-25); facts only | D-016 (context) |

Not read: the EU BREF for common waste water and waste gas treatment (CWW, 2016); a chemical
site's measured influent. Searched and not found openly: an industrial (chemical-site) defined
influent with COD, N and P; a sourced electricity of sludge thickening and dewatering per kg of
dry solids.

## D-001 Scope: a concept entry of the Atlas utility, product key unchanged (2026-12-03)
Decision: the utility becomes an engineering project at the concept stage (plant.yaml,
flowsheet, balance script, lists) whose Atlas dataset is still
`lca/datasets/wwtp-activated-sludge-per-m3.yaml`, same id and uuid, version 0.2.0, with the
reference flow `product:wastewater`, kg, 1000 kg per dataset (1 m3), as the Tier 1 dataset.
About 90 library plants (105 exchanges in the strict build of main 13392768) link their
wastewater by the registry slug `wastewater` to this dataset (`prefer_atlas`, the shared
entry `wastewater` is `treatment: true`, ADR 0042); none of them names the dataset or key
explicitly, so keeping key, unit and basis keeps every link.

## D-002 Basis: the IWA BSM1 plant and its defined influent (2026-12-03)
Decision: the BSM1 plant (SRC-1) at its constant influent, 18 446 m3/d, COD 381.19 g/m3 (271.82
biodegradable), TKN 54.43 g N/m3, no nitrate, 20 degC, with the total phosphorus of the
same influent in EXPOsan's ASM2d translation, 12.53 g P/m3 (SRC-5).
Why: the task asks for a defined influent with COD, N and P from an open source; BSM1 is the
open benchmark of activated-sludge design and control, gives a complete steady state (Tables 5
to 8) and is what the library's wwtp-mle and wwtp-a2o already run (SRC-2, SRC-5). BSM1 has no
phosphorus (ASM1); the ASM2d branch of the same software adds it for the same influent.
Rejected: the Tier 1's ASSUMED 1 kg COD/m3 (no source); a chemical-site influent (none found
openly); per-kg-COD datasets (one dataset per pollutant load: the build links a consumer's kg
of wastewater, not its COD, and the consumers' datasets do not carry their COD in a form the
build could read).
Assumes: the municipal-strength influent stands for the consumers' wastewater (ASSUMED): a
consumer whose wastewater carries much more COD or nitrogen is under-counted per kg, one whose
water carries almost none (a blowdown) over-counted. The influent is about 2.6 times less
concentrated in COD than the Tier 1's assumption.

## D-003 Model: lumped components and reactions fitted to BSM1's steady state (2026-12-03)
Decision: core has no activated-sludge model (L-2), so the flowsheet carries model substances
(process/materials.yaml): biodegradable, soluble inert and particulate inert organics as CH2O,
biomass (active and decayed) as C5H7NO2, reduced nitrogen as NH3, nitrate as HNO3,
phosphorus as H3PO4. One conversion step R101 (the five tanks with internal recycle) runs six
lumped reactions (process/reactions.yaml): growth, denitrification, N2O, nitrification,
methane and oxidation, and a seventh, the phosphorus precipitation (D-008), since joined by the two alkalinity
reactions ALK (D-012) and ALKN (D-013). scripts/balance.py sets their conversions so that the outlet is BSM1's
steady state: biomass out (X_BH + X_BA + X_P of effluent and underflow) less biomass in;
biodegradable organics out (S_S + X_S); ammonium and organic nitrogen out (S_NH + S_ND + X_ND);
nitrate out (S_NO 10.4); the IPCC N2O and CH4 (D-005); denitrified nitrogen closing the
nitrogen balance; oxidation closing the organics. The gases leave at the surface (X101); the
clarifier S101 splits each component to the waste sludge by BSM1's underflow and discharge
(Table 8): water and solutes by 385/18 446, biomass 0.916, inert particulates 0.916.
Result: oxygen taken 247.9 g/m3 against 251.1 g/m3 transferred in BSM1's own steady state
(SRC-2), -1.3 %; N2 formed 28.2 g N/m3 against 27.5 (the biomass's nitrogen: 12.4 % in
C5H7NO2, 0.08 g N/g COD in ASM1); effluent COD 46.6 g per m3 of influent (BSM1 47.55 g/m3
of effluent x 0.979). Biological heat is not counted (well under 1 K on the water).

## D-004 Aeration air (2026-12-03)
Decision: the air is the oxygen the reactions take over an oxygen transfer efficiency of 0.15
(ASSUMED, a fine-pore diffuser at about 4 m in process water), 7.1 kg of air per m3. The air is
free and leaves as off-gas; its amount changes no burden. The blower power does not come from
the air but from BSM1's aeration convention (D-007).

## D-005 Greenhouse gases: IPCC 2019 defaults; carbon fossil (2026-12-03)
Decision: N2O at the plant 0.016 kg N2O-N per kg influent nitrogen (centralised aerobic plant,
SRC-3): 0.871 g N2O-N, 1.37 g N2O per m3; N2O from the discharged nitrogen 0.005 kg N2O-N/kg N
(SRC-3) on the effluent's ammonium, nitrate and biomass nitrogen: 0.108 g N2O per m3, kept
outside the element balance because IPCC counts that nitrogen as discharged too; CH4 = B0 0.25
kg CH4/kg COD x MCF 0.03 (SRC-4) x (influent COD less the waste sludge's COD, as IPCC's TOW
less S): 1.52 g CH4 per m3. CO2 of the oxidised and denitrified organics: fossil, ASSUMED for
a chemical site's organics (IPCC counts domestic wastewater's CO2 as biogenic; the influent
here is municipal-strength but stands for chemical-site water, D-002).
Rejected: MCF 0 (the EPA's value for aerobic industrial systems, SRC-4): it would leave no
methane although parts of a real basin go anaerobic; 0.03 is the 2019 Refinement's centralised
aerobic value. CH4 from the effluent in the receiving water: counted since 2026-12-25 (D-017).
Note: N2O dominates the dataset's climate change result (1.48 g x 273 = 0.40 kg CO2-eq per m3
with AR6 GWP100, as much as its CO2, 0.40 kg: 0.21 of the organics, 0.19 of the alkalinity, D-012, D-013); the IPCC range of the plant factor is wide.

## D-006 Influent lift and pressures (2026-12-03)
Decision: an influent lift of 5 m at a pump and motor efficiency of 0.6 (ASSUMED; BSM1 has no
influent pumping): 0.0227 kWh/m3. Pressures are nominal (atmospheric basins, 150 kPa(a) at the
diffusers); no pressure enters a balance.

## D-007 Electricity: BSM1's energy conventions (2026-12-03)
Decision: aeration: BSM1's aeration energy per kg of oxygen its own steady state transfers,
3341.4 kWh/d for 4633.6 kg O2/d, 1.386 kg O2/kWh (SRC-1 section 6 with SRC-2), times the
flowsheet's 247.9 g O2/m3: 0.1788 kWh/m3; pumping of the internal recycle, return and waste
sludge: 388.2 kWh/d, 0.0210 kWh/m3; mixing of the anoxic tanks: 240 kWh/d, 0.0130 kWh/m3;
with the lift (D-006) 0.236 kWh/m3 in all (Tier 1: 0.391 at 1 kg COD/m3).
Not counted, and named in the dataset's system_boundary.excluded: sludge thickening and
dewatering, screening and grit removal, primary settling, buildings and odour control. A full
municipal plant typically uses more per m3 than its biological stage; this dataset is the
biological stage and clarifier only.

## D-008 Simultaneous phosphorus precipitation with ferric chloride (2026-12-03)
Decision: ferric chloride (FeCl3) is dosed into the bioreactor R101 (simultaneous
precipitation, stream S10) so that the effluent carries 1 g total P per m3 of effluent, an
ASSUMED design target. The limits it sits between (read at the review, 2026-12-03, and again in
the EUR-Lex text of the recast for #696): Council Directive 91/271/EEC asks a discharge to a
sensitive area for 2 mg P/l from a plant of 10 000 to 100 000 p.e. and 1 mg P/l above 100 000
p.e., or at least 80 % reduction, as annual means (SRC-7, Annex I Table 2); its recast,
Directive (EU) 2024/3019, asks for 0.7 mg P/l from 10 000 to below 150 000 p.e. or 87.5 %
reduction, and 0.5 mg P/l or 90 % from 150 000 p.e., as annual means (Annex I Table 2), of every
plant of 150 000 p.e. and above by 31 December 2039 and of agglomerations of 10 000 p.e. and
above discharging to eutrophication-sensitive areas by 31 December 2045 (Article 7(1), (3); the
concentration or the reduction applies) (SRC-8). BSM1's plant is about 59 500 p.e.: its
influent BOD5, 0.65 (S_S + X_S + (1 - f_P)(X_BH + X_BA)) on the constant influent (SRC-1 p. 20,
Table 5), is 193.5 g/m3, 3570 kg/d at 18 446 m3/d, against 60 g BOD5 per p.e. and day (SRC-7,
Article 2). So 1 g P/m3 is stricter than 91/271/EEC asks of a plant of this size (2 mg/l) and
looser than the recast's concentration (0.7 mg/l); it removes 92.2 % of the influent's
phosphorus (12.53 to 0.98 g P per m3 of influent), more than the recast's 87.5 % reduction for
this size class, which the recast lets apply instead of the concentration. TODO a variant at the
recast's 0.7 mg/l. One lumped reaction PREC, 2 FeCl3 + H3PO4 + 3 H2O -> FePO4 + Fe(OH)3 + 6 HCl,
takes all the iron dosed at 2.0 mol Fe per mol P precipitated; the iron above 1 mol leaves as
the hydroxide. The ratio is the US EPA design manual's (SRC-9, read for #696): metal salt added
to the secondary stage for 0.5 to 1.0 mg P/l takes a dose in the range of 2.0 (p. 3-6), and
ferric doses of 1.5 to 2.0 mol Fe per mol of the influent's soluble P remove 80 to 98 % of it
(p. 3-4); the stoichiometric 1 mol per mol holds only above about 1 mg P/l (p. 3-3). This plant
precipitates 96 % of its soluble P (8.66 of S_PO4 9.01 g P/m3, SRC-5), the top of that range, and
2.0 per mol P precipitated is 1.92 per mol of the soluble P. Before (#689): 1.5, ASSUMED at the low
end, 68.0 g FeCl3 per m3. Phosphorus balance per m3 of influent: 12.53 g P in; 2.89 g
P taken up by the biomass into the waste sludge (ASM2d's default i_P on BSM1's underflow solids,
SRC-5, as before); 8.66 g P precipitated; 0.98 g P (1 g P/m3 of effluent) to surface water as
phosphate. The dose is 90.7 g FeCl3 (without water) per m3; the chemical sludge 42.2 g FePO4 and
29.9 g Fe(OH)3, all to the waste sludge (ASSUMED: the precipitate settles with the floc; the
effluent's suspended solids would carry some, not counted); the acid released, 61.2 g as HCl
(59.5 g of chloride), is neutralised by the influent's bicarbonate except for the phosphate's
own proton (D-012) and leaves dissolved: 58.2 g of chloride with the effluent, counted as
dissolved solids (the flow lci/mappings.yaml uses for salts), and the rest with the sludge's
water. The
ferric chloride links through `link.factor: ferric-chloride` to the background entry of
lci/mappings.yaml (market for iron(III) chloride, without water, in 40% solution state, GLO: the
name of ecoinvent 3.10 and later, which the library's default background 3.11 uses; 3.9 wrote
the product "iron (III) chloride"). Since 2026-12-17 the library makes it: ferric-chloride-1's
40 wt% solution (the grade `ferric-chloride/solution-40`, #1762). This exchange counts FeCl3
without water, so lca/mappings.yaml marks it `atlas: false`: no automatic Atlas link, which would
be kg for kg and 2.5-fold low. The default build keeps the background market; the open build
links ferric-chloride-1 at its FeCl3 content (1/0.4 kg per kg) through the shared entry's open
target (ADR 0043, 0052). The CO2 the iron releases from
the influent's bicarbonate is counted (D-012). Not counted, and stated in the dataset's
`system_boundary.excluded`: the solution's water (0.14 kg/m3), dosing pumps and storage, and the
extra sludge's dewatering (D-009).
Before (2026-12-03, #685): no phosphorus removal, 9.64 g P per m3 of influent (9.8 g P/m3 of
effluent) to water, which dominated the eutrophication of the dataset's consumers.
Rejected: biological phosphorus removal (an A2O layout; the library's processes/wwtp-a2o runs
it in ASM2d), a change of the plant BSM1 defines; an aluminium salt (iron is the more common
precipitant; either is a variant of the same reaction). The nitrogen limits of BSM1 are met
(Table 9: total N about 14 g/m3 against 18).

## D-012 CO2 from the alkalinity the ferric chloride consumes (2026-12-03, #696)
Decision: the CO2 the precipitation releases from the influent's bicarbonate is modelled and
counted, replacing the exclusion of #689 (about 43 g/m3 at 1.5 mol Fe per mol P). The acid of
the ferric chloride takes bicarbonate, and each HCO3- leaves as CO2 with the aeration: 2 mol per
mol FePO4 (SRC-9 Eq. 3-2: Fe(III) + H2PO4- + 2 HCO3- -> FePO4 + 2 CO2) and 3 per mol Fe(OH)3
(SRC-9 Eq. 3-6 with HCO3- + H+ -> CO2 + H2O, the issue's FeCl3 + 3 HCO3- -> Fe(OH)3 + 3 CO2 +
3 Cl-): at 2.0 mol Fe per mol P (D-008), 5 mol per mol P precipitated, 1.40 mol/m3, 61.5 g
CO2 per m3. In the model: the influent carries, of BSM1's alkalinity S_ALK 7.00 mol/m3 (SRC-1
Table 5), only the 1.40 mol/m3 the precipitation consumes, as NaHCO3 (ALK: the cation is
ASSUMED and changes no CO2; a free input, feed:alkalinity), and reaction ALK, NaHCO3 + HCl ->
NaCl + CO2 + H2O, takes all of it (process/reactions.yaml). PREC releases 6 mol HCl per mol P
because the model counts phosphorus as H3PO4; in the water it is H2PO4- (Eq. 3-2), so one of the
six is the phosphate's own proton, which bicarbonate neutralised before the plant, and stays
as HCl (chloride). The CO2 leaves with the off-gas S6 (emission:CO2-alkalinity); the salt with
the effluent, counted by its chloride only (emission:chloride-alkalinity, 35.45/58.44 kg per kg:
the sodium came in with the influent). The element balance (now with Na) closes.
Origin: fossil, ASSUMED. A water's bicarbonate is part carbonate rock (half of its carbon when
CaCO3 dissolves with CO2) and part soil, sewer or urea CO2, which is biogenic; it is counted
fossil, as the dataset's other CO2 (D-005), the higher of the two readings.
Check: BSM1 leaves 4.13 mol/m3 of alkalinity without the precipitation (SRC-1 Table 8); the
precipitation's 1.40 leaves about 2.73 mol/m3 (137 mg/l as CaCO3), still positive; no sourced
minimum for nitrification was read, so whether a real plant would dose alkalinity is not
decided here (TODO with a site's influent alkalinity).
The CO2 nitrification releases from the same bicarbonate, net of what denitrification returns, was
not counted here; it is since 2026-12-25 (D-013).
Rejected: neutralising all six HCl (6 mol CO2 per mol P, counts the phosphate's proton that the
influent's alkalinity had already taken); the issue's 3 mol CO2 per mol Fe for all the iron
(4.5 per mol P at 1.5 mol Fe per mol P; Eq. 3-2 gives 2, not 3, for the iron that takes the
phosphate).

## D-009 Waste sludge: incineration with energy recovery, cut-off (2026-12-03)
Decision: the waste activated sludge (385 m3/d at 6394 g SS/m3, 0.137 kg dry solids and 20.9 kg
of water per m3 of influent) leaves to thickening, dewatering and incineration with energy
recovery outside the boundary, burden-free under the library's cut-off model
(docs/system-model.md section 3), as the Tier 1 dataset. Its constituents are ten free
outputs (biomass, organics, water, ammonium, nitrate, phosphorus, and the chemical sludge's
iron phosphate, iron hydroxide, dissolved chloride and sodium chloride, D-008, D-012) so that the element balance
closes. The route is ASSUMED: landfill or incineration without recovery would carry a burden
(TODO the site's route; an Atlas sludge treatment entry does not exist; waste-incineration-1
is municipal solid waste on a grate). Dewatering's electricity and polymer go with the route.

## D-010 Atlas dataset written from the flowsheet (2026-12-03)
Decision: scripts/write_dataset.py writes the dataset from the flowsheet: every amount a
formula of parameters (the influent's mass fractions, the reactions' conversions, the
clarifier's splits, the power E1 to E3, IPCC's effluent factor, molar masses), so the amounts
equal the flowsheet's per m3 and core's validator re-checks each; the element balance (C, H, N,
O, P, Fe, Cl, Na) closes exactly and is recorded in `generation` (tier 2: flowsheet-derived). The
effluent's constituents are emissions to surface water through their elementary flows (COD
from the organics and the biomass, ammonium, nitrate, phosphate, chloride, water), each counted in the
kg of its model substance with the flow's per-unit factor. `--check` fails when the dataset
and the flowsheet differ; tests/test_utilities.py runs it.

## D-011 Hazards, for the record (2026-12-03)
Hazards for the record (not designed here; general knowledge, ASSUMED, no source read, TODO a
sourced hazard review at the next stage): hydrogen sulfide (toxic) and methane (flammable)
build up wherever wastewater or sludge turns anaerobic, above all in sludge thickening, storage
and dewatering, and in sumps, wet wells and covered channels; wastewater, sludge and the
aeration's aerosols carry pathogens (biological exposure); tanks, wet wells and chambers are
confined spaces whose entry needs gas testing, ventilation and a permit.

## D-013 CO2 from the alkalinity the nitrogen conversion consumes (2026-12-25, #124)
Decision: counted, replacing the exclusion of D-012. BSM1's alkalinity falls from 7.00 mol/m3 in
the influent to 4.13 in the effluent and the underflow (SRC-1 Tables 5 and 8), so 2.87 mol HCO3-
per m3 leave as CO2: 126.3 g/m3. Cross-check from the nitrogen: the ammonium removed (31.56 less
1.73 g N/m3) plus the nitrate formed (10.4), at 1/14 mol per g N each, gives 2.872 mol/m3.
Model: the influent carries this bicarbonate as H2CO3 (component ALKN, 178.0 g/m3, a free input,
feed:alkalinity-nitrogen) and reaction ALKN, H2CO3 -> CO2 + H2O, takes all of it. The other
reactions are unchanged: the model's nitrogen species are neutral (NH3, HNO3), and the proton of
H2CO3 is the one ammonium brings and nitrate leaves. The cation that accompanies the effluent's
nitrate (0.74 mol/m3) is not carried. The element balance closes.
Origin: fossil, ASSUMED, like the ferric chloride's share of the same bicarbonate (D-012) and the
organics (D-005): one pool of bicarbonate cannot be counted for one acid and dropped for another.
It is the higher reading. In municipal sewage the bicarbonate that accompanies ammonium is largely
urea carbon (biogenic), so for a municipal influent this exchange would be about zero in climate
change.
Effect: +0.126 kg CO2-eq per m3; zero if read as biogenic.
Check: with D-012's 1.40 mol/m3, 2.73 of the 7.00 mol/m3 remain, positive.
Rejected: ammonium bicarbonate and sodium nitrate as components (new nitrogen species in every
reaction, the same CO2); keeping the exclusion (it was the largest known omission of the
gate-to-gate climate change result).

## D-014 Provenance of the specified values; calculation maturity balanced (2026-12-25, #124)
Decision: the flows and compositions of the feeds S1, S3 and S10 and the nine conversions of R101
are `given`, core's word for a specified value with its source. It does not mean measured. What
each value rests on, as its `source` says:
- from a publication, through scripts/balance.py: S1 (BSM1 Table 5; phosphorus from EXPOsan);
  GROW, DEN, NIT and OX (fitted to BSM1's published steady state, D-003); NDEN and METH (IPCC
  default factors, D-005);
- design specifications of this study: S3 (the reactions' oxygen over an ASSUMED transfer
  efficiency of 0.15; free, it changes no burden), S10 (the dose for an ASSUMED 1 g P/m3 at the US
  EPA's 2.0 mol Fe per mol P, D-008) and PREC (all the iron reacts, ASSUMED);
- by definition: ALK and ALKN (the influent carries only the bicarbonate that is consumed).
Unchanged as `assumed`: temperatures, pressures, the power E1 to E3 and the splits of X101 and S101.
Result: `cheme maturity` (core 1.17.0) goes from none to **balanced** (checks/maturity.json). It is
capped there: conversions and splits are specified, not predicted, and there is no simulation (L-2).
The energy closure is not evaluated (not required: no stream enthalpies). `maturity: concept` and
`unreviewed` stay: balanced says the balances close on sourced specifications, not that the plant
is right for a given wastewater (D-002).

## D-015 Inputs re-checked against the sources (2026-12-25, #124)
Read again: SRC-1 Table 5 (influent), Table 6 (oxygen, tank 5), Table 8 (discharge, underflow,
flows), Table 9 (limits), section 6 (aeration and pumping formulas), i_XB, i_XP and the oxygen
saturation, and the open-loop energies 3341, 388.2 and 240 kWh/d; SRC-3 and SRC-4 as listed; SRC-9
Eq. 3-6 and its doses (pp. 3-4 and 3-6). Every number used in scripts/balance.py agrees; none was
corrected. Not read again: SRC-5 (software, not rerun), SRC-7, SRC-8.
N2O: the plant factor stays IPCC's 0.016 kg N2O-N/kg N. The EPA's 2024 inventory uses 0.015 (SRC-3),
which would lower the plant's N2O by 6 % (0.023 kg CO2-eq per m3).
Corrected: the dataset's ferric chloride exchange said no library process makes it;
ferric-chloride-1 does since 2026-12-17.

## D-016 Electricity against an independent range (2026-12-25, #124)
Decision: a KPI on the aeration electricity per kg of influent BOD5, the only open range found with
a matching boundary: 10 to 16 kWh per p.e. and year (SRC-10), 0.457 to 0.731 kWh/kg BOD5 at 60 g
BOD5 per p.e. and day. The ends are a target (best performance) and an average, not the spread of
plants: many ordinary plants lie above it.
Result: **outside**. The dataset's 0.1788 kWh/m3 of aeration at 193.5 g BOD5/m3 (D-008) is 0.924
kWh/kg, 20.2 kWh per p.e. and year, 26 % above the upper end. The model is not tuned to fit.
Known differences: BSM1's influent lies outside the range's stated conditions, with N/BOD5 0.28
(below 0.2 asked) and 310 l per p.e. and day (at most 250). The extra nitrogen explains only part:
at N/BOD5 0.2 the plant would treat 15.7 g N/m3 less, about 27 g O2/m3 (4.57 less 2.86 g O2 per g N
nitrified and denitrified), 11 % of the oxygen. The rest is not explained by a source; BSM1's own
aeration convention (1.386 kg O2/kWh, D-007) sets it.
Context, not a KPI, because the boundary is the whole plant (with sludge handling, grit removal,
disinfection): 0.354 kWh/m3 on average for New York plants of this size (SRC-12) and 0.128 to 2.280
in Greece, 16 of 17 plants at 0.44 or more (SRC-11). The dataset's 0.236 kWh/m3 lies below these,
as a biological stage and clarifier alone should; it understates a whole plant.
Searched 2026-12-25: opened and searched for energy figures: US EPA energy conservation report (2010), an
ACEEE paper (2009), SRC-10 to SRC-12. Found but not readable (refused): two Italian studies and an
ENERWATER paper. No open range per m3 for the biological stage alone was found in what was read.

## D-017 CH4 from the effluent in the receiving water (2026-12-25, #124)
Decision: counted, closing the TODO of D-005: IPCC's Tier 1 factor for discharge to aquatic
environments, 0.028 kg CH4/kg COD, as the US EPA quotes and applies it to industrial effluents
(SRC-3, Eq. 7-25; the IPCC table itself not read). Arithmetic: 46.56 g COD in the effluent per m3 of
influent x 0.028 = 1.30 g CH4 per m3, exchange emission:CH4-effluent. It stays outside the element
balance, like the effluent's N2O (D-005): the COD is also counted as discharged. Fossil ASSUMED.
Limit: 29.4 of the 46.6 g is BSM1's soluble inert COD, which hardly degrades; the factor is per total
COD, so this is the upper reading.
Effect: +0.039 kg CO2-eq per m3 (29.8 kg CO2-eq per kg fossil CH4, AR6 GWP100).

## Change of 2026-12-25 per m3 (dataset 0.4.0 to 0.5.0)

| exchange | 0.4.0 | 0.5.0 | why |
|---|---|---|---|
| feed:alkalinity-nitrogen (H2CO3, free) | none | 178.0 g | D-013 |
| feed:water (free) | 999.429 kg | 999.251 kg | the rest of 1000 kg, D-013 |
| emission:H2O | 978.767 kg | 978.643 kg | as above |
| output:sludge-water (free) | 20.8640 kg | 20.8614 kg | as above |
| emission:CO2-nitrogen | none | 126.3 g | D-013 |
| emission:CH4-effluent | none | 1.30 g | D-017 |

No other exchange changed (electricity 0.2356 kWh, ferric chloride 90.7 g). Climate change of the
direct emissions (AR6 GWP100: N2O 273, fossil CH4 29.8): 0.720 to 0.885 kg CO2-eq per m3, +0.165
(+23 %), of which D-013 0.126 and D-017 0.039. The background (electricity, ferric chloride) is
unchanged, so the whole result rises by the same 0.165 kg CO2-eq per m3, 0.000165 per kg of
wastewater for every plant that links the dataset.

## Before and after, per m3 (1000 kg) of wastewater

| exchange | Tier 1 (main) | Tier 2 (this entry) |
|---|---|---|
| electricity | 0.391 kWh | 0.236 kWh |
| ferric chloride (FeCl3 without water) | none | 90.7 g (68.0 at 1.5 mol Fe/mol P, #689) |
| CO2, fossil | 0.713 kg | 0.398 kg (organics 0.210, alkalinity 0.188: 0.062 D-012, 0.126 D-013) |
| N2O | not counted | 1.48 g (plant 1.37, effluent 0.11) |
| CH4 | not counted | 2.82 g (plant 1.52, effluent 1.30, D-017) |
| COD to water | 100 g | 46.6 g |
| nitrogen to water | not counted | 13.7 g N (nitrate 10.2, ammonium and organic 2.5, in biomass 1.0 as COD only) |
| phosphorus to water | not counted | 0.98 g P (as phosphate; 9.64 g P before the precipitation, D-008) |
| chloride to water | none | 58.2 g (as dissolved solids) |
| N2 to air | none | 28.2 g |
| waste sludge (dry) | 0.27 kg | 0.210 kg: 0.137 biological, 0.072 chemical (FePO4, Fe(OH)3), plus 20.9 kg of water |

## Core limits

- **L-1** Core's study LCI (`cheme assess lca`) takes a product of the flowsheet as its
  functional unit. A treatment service's reference flow is a feed (the wastewater taken in),
  so no `lca/lca.yaml` can express "per m3 treated" without a product of exactly the
  influent's mass. Workaround: scripts/write_dataset.py writes the Atlas dataset from the
  flowsheet (D-010); `cheme assess lca --write/--check` do not apply to this folder.
- **L-2** Core has no activated-sludge (ASM) model; its QSDsan integration runs a project's
  own worker (as wwtp-mle). Workaround: lumped reactions with conversions fitted to BSM1's
  steady state (D-003); the internal recycle and the return sludge are inside R101 and S101,
  counted only in the pumping power; no alkalinity, pH, dissolved oxygen or dissolved N2 is
  carried, except the bicarbonate consumed (D-012, D-013), and the sludge's dewatering filtrate is not returned.
- **L-3** One exchange has one formula and one elementary flow: the effluent biomass's
  nitrogen (about 1 g N/m3) is counted as COD, not also as nitrogen to water.
