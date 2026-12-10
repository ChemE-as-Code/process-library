# Design decisions: tris-1

Tris base (tris(hydroxymethyl)aminomethane, tromethamine, THAM) by the Henry condensation of nitromethane and
paraformaldehyde in methanol and Raney-nickel hydrogenation, a batch plant at the concept stage (issue
[#1404](https://github.com/ChemE-as-Code/process-library/issues/1404)). Every value the files carry is given with its
source or marked ASSUMED; the numbers live in the YAML files, this file keeps the decisions and the reasons.
Maturity `concept`, validation `unreviewed`.

Tools: cheme-as-code core 1.14.0 with the merges of 2026-12-10 (core `main` at
2513faf1a55f8f1166d2000b2a69b78de18cab71, "Merge pull request #467", 2026-12-10), run as
`uv run --project core-new cheme ...`: semi-batch reactors with on-demand hydrogen (ADR 0087), the antisolvent table
(ADR 0091, used as a cross-check), reactor-hazard screening with the energetic-group screen (ADR 0088), the recipe
with its jacket check (ADR 0073), PMI (ADR 0086).

## Source register

| id | source | what it gives | read |
|---|---|---|---|
| SRC-1 | CN113200877A (Shexian Jindong, 2021), Example 1, English machine translation on Google Patents | the route and its loadings: 85 g nitromethane, 149.6 g paraformaldehyde (DP 7 to 8), 153 g methanol, KOH 0.51 g, triethylamine 0.11 g, nitromethane over 1.2 h at 35 +/- 5 C then 5 h, pH 8.5 with oxalic acid; hydrogenation with 750 g methanol and 10.2 g Raney nickel at 30 to 40 C, 1.3 MPa, 2.5 h; decolourising at 50 to 60 C, crude at 0 to 2 C; refining from acetone/methanol/water; 87 to 90 % overall yield on nitromethane, 151.8 g | read 2026-12-09/10 (via the dossier and core's Tier 1b example) |
| SRC-2 | EP 0003460 B1 / US 4 233 245 A (Societe Chimique de la Grande Paroisse, 1978), on Google Patents | Raney nickel 5 wt% of the nitro alcohol, 30 to 60 bar, 40 to 47 C, methanol with 2 to 5 % dichloromethane; first crop at 0 C for 2 h 62 %, with the second crop 77.6 %, above 90 % with a third; water harmful in the hydrogenation | opened 2026-12-10 |
| SRC-3 | WO2025023573A1 (Hanwha, priority 26 Jul 2023), on Google Patents | formaldehyde 2 to 10 mol per mol of nitromethane (3 to 5 preferred); homogeneous bases (NaOH, trimethylamine, triethylamine) heat a 1 mol laboratory batch from 25 C to 75, 70 and 70 C with 2 h of nitromethane dosing and cooling; basic alumina keeps it at 25 to 28 C with selectivity above 99.9 %; hydrogenation: Raney-nickel slurry in methanol, the TNM solution fed over 2.5 h, 0.5 h of stirring | opened 2026-12-10 |
| SRC-4 | CN100343226C (Jiangyin Nijiaxiang, 2006) and the dossier of issue #1404 | plant example: 110 kg nitromethane, 185 kg paraformaldehyde, 150 kg methanol, KOH 0.3 kg; hydrogenation with 900 kg methanol and 20 kg Ni at 40 to 50 C and 2 to 3 MPa; methanol recovery above 95 % | via the dossier |
| SRC-5 | Schindler, Robinson, Bates (1968) J. Res. Natl. Bur. Stand. 72A(2):141-148, doi:10.6028/jres.072A.014, Table 2 (archive.org full text, a US government work) | solubility of tris in water-methanol mixtures at 15, 25 and 35 C and 0 to 100 wt% methanol, mol/kg solvent (pure water 4.593, 5.780, 7.261; pure methanol 0.2186, 0.2918, 0.4266; 90 wt% methanol 0.370 at 15 C) | opened 2026-12-10 |
| SRC-6 | Lodeiro, Turner, Achterberg, Gregson, Reid, Clegg (2021) J. Chem. Eng. Data 66:437-455, doi:10.1021/acs.jced.0c00744 (accepted manuscript NSF PAR 10280688), Table 1 | independent tris solubility in water 278.2 K 3.628, 283.2 K 4.136, 288.2 K 4.386 to 4.564, 298.15 K 5.62 to 5.83, 308.15 K 6.85 to 7.26 mol/kg; agrees with SRC-5 | opened 2026-12-10 |
| SRC-7 | Liu, Takemura, Yabe (1996) J. Chem. Eng. Data 41(5), "Solubility of hydrogen in liquid methanol and methyl formate at 20 C to 140 C" (OSTI 378030, abstract) | Henry constant of hydrogen in methanol about 620 MPa at 20 C, decreasing as the temperature rises | abstract read 2026-12-10 |
| SRC-8 | NIST Chemistry WebBook, tris (C77861) and tris(hydroxymethyl)nitromethane (C126114), through the dossier of #1404 | formation enthalpies (TNM(s) -729.4 kJ/mol, Currie et al. 1952; tris(s) -717.8, Laynez et al. 1970); tris solid Cp 167 to 171 J/(mol K); TNM solid transition about 354 K and a decomposition noted at 457 K (Murrill and Breed 1970, a DSC note, not an onset or kinetics) | via the dossier |
| SRC-9 | The dossier of issue #1404 (8 Dec 2026) and the brief decisions of 9 Dec 2026 (the "Ullmann's review" comment is NOT used: it restates a licensed chapter; wiley-gaps lists what it would have given) | capacities, producers, hazards of nitromethane and formaldehyde from CAMEO Chemicals, ICSC and DOT ERG as cited in the dossier, the USP-NF impurity profile, the downstream use | 2026-12-10 |
| SRC-10 | thermo 0.6.1 and chemicals 1.5.2 (C. Bell and contributors, MIT), package values (library ADR 0037) | liquid molar volume, heat capacity, latent heat and boiling point of water, methanol and nitromethane; tris's molar volume and serinol's volume and heat capacity are package estimates (ASSUMED here); the underlying works were not read | 2026-12-10 |

Searched without success (2026-12-10): kinetics of the Henry step or of the TNM hydrogenation over Raney nickel (none
published); DSC, ARC or kinetic data for the thermal decomposition of TNM, so no TD24; the heat of the Henry
condensation by calorimetry; a measured kLa for a slurry hydrogenator of this duty; solubility of tris below 15 C in
water-methanol (only pure water, SRC-6); the content and level of impurities in crude tris beyond the patents' names.

## Decisions

**D-001 Route (two folders).** The brief decided on 9 Dec 2026 (issue #1404): `tris-1` is the base and
`tris-hydrochloride-1` the salt, each its own folder and dedicated train (library ADR 0035); the nitromethane is a
purchased input (D-012). The route is the one all patents use: Henry condensation of nitromethane with three
formaldehyde units in methanol over a base to TNM, then hydrogenation over Raney nickel in methanol (SRC-1 to SRC-4).
Rejected: the electrolytic reduction (historical only, dossier); the basic-alumina condensation in aqueous formalin
(SRC-3: it keeps the temperature rise to 3 K but needs aqueous formalin, and the water harms the Raney-nickel step,
SRC-2, so it would add a water-removal step before the hydrogenation; worth a variant once its yield is reported);
Pd/C (reductive dehydroxylation, US 9 212 126 B2, dossier); the continuous fixed-bed hydrogenation (CN115872875A,
dossier: out of scope for a batch train); the CSC/ANGUS aqueous evaporative finishing with butanol (US 3 338 970,
dossier: the plant here uses the methanol and water route of the patents above).

**D-002 Capacity, hours, site, boundary.** 2000 t/a of dried tris base, 7920 h/a, US Gulf Coast base case, the brief's
grade (multi-compendial biopharma, with a residual-nickel limit); ASSUMED. Dedicated train (ADR 0035): changeovers
between products, idle time of a multipurpose train and shared tank farms, solvent recovery serving other products
are outside the boundary; the burden per kg is a lower bound for a multipurpose plant. The boundary is
cradle-to-gate, the product at the plant gate to packing; packaging excluded.

**D-003 Batch recipe.** process/recipe.yaml: nine unit procedures, one batch of 2399 kg every 9.5 h, 834 batches a
year; the refining (dissolve 2.5 h, methanol dosing 2 h, cooling 2 h, centrifuging 3 h) is the bottleneck, the
methanol recovery stills 7 h each (ASSUMED), the condensation and the hydrogenation take their times from the semi-batch
models (6.2 h and 3 h of dosing and post-reaction, with the charge and the transfer), the drying 4.8 h from core's drying
rate. The recipe closes the flowsheet's annual rate (252.526 against 252.525 kg/h). Vessels (sized by the recipe):
R-101 10 m3 (6.3 m3 of batch), R-201 50 m3 (24.8 m3), D-401 6.3 m3. Because the vessels' own jackets remove only 100 to
220 kW against peak duties of 1.57 and 1.69 MW at the declared dosing times, R-101 and R-201 carry an external
pump-around plate heat exchanger (70 m2, U 1000 W/(m2 K), chilled water 283 K, ASSUMED, sized from the peak duty);
`cheme process recipe` then reports the shortest dosing the exchanger allows, 1.07 h and 2.42 h, against the declared
1.2 h and 2.5 h: the dosing is just coolable, with no margin, which is a finding (L-3).

**D-004 Feeds, ratios and design specifications.** Set by specifications (core ADR 0070): the capacity (the
nitromethane feed, 163.07 kg/h, with the formalin at 3.262 kg per kg of nitromethane, i.e. 3.30 mol of formaldehyde per
mol after the evaporator's 0.5 % loss, and the hydrogen following at 0.10985 kg per kg), the methanol of the Henry
charge (1.0 kg per kg of formaldehyde, SRC-1: 153 g on 149.6 g) and of the hydrogenation diluent (3.5 kg per kg of TNM,
SRC-1: 750 g on 210 g), the nickel charge (4.9 wt% of TNM, SRC-1), the water of the refining dissolver (1.3 kg per kg of
tris) and the antisolvent (1.5 kg of methanol per kg of the dissolver's water). Formaldehyde enters as 50 wt% formalin
(formaldehyde-1) and is concentrated on site to 95 wt% paraformaldehyde by a vacuum evaporator (E-101: 94.7 % of the
water and 0.5 % of the formaldehyde to the condensate, ASSUMED): the patents charge paraformaldehyde and the
hydrogenation tolerates no water (SRC-2), and the concentration closes the LCI chain on a library entry. There is no
fresh methanol: the excess formaldehyde (0.3 mol per mol of nitromethane) is hydrogenated to methanol over the nickel
(0.71 kmol/h), which more than covers the losses; the surplus leaves at 22.5 kg/h as a by-product (0.089 kg/kg),
and the first charge of methanol is a start-up item. Nitromethane is taken as pure (impurities such as nitroethane,
which give the amino diols the patents report, are not modelled).

**D-005 Henry condensation (R-101), kinetics.** Semi-batch (core ADR 0050): the nitromethane dosed over 1.2 h into
the paraformaldehyde and methanol, base (KOH and triethylamine, a consumable) already in it, at 308 K, then 5 h of
post-reaction (SRC-1); never the nitromethane premixed with the base (D-011). No open kinetics exist: NITROALDOL is an
ASSUMED second-order law (first in nitromethane and in formaldehyde, k 3.0e-4 m3/(kmol s) at 308 K, Ea 50 kJ/mol),
calibrated so that 99.9 % of the nitromethane converts within the patent's time; DHN (nitromethane with two
formaldehyde units, the under-hydroxymethylated nitro diol that hydrogenation turns into serinol) has the same law at
3.1 % of the rate (3 % of the converted nitromethane, ASSUMED; no open level read). Heat of reaction: -290.5 kJ/mol TNM,
NIST formation enthalpies with gaseous formaldehyde and solid TNM (SRC-8, the dossier's value): the upper bound; from
paraformaldehyde and in solution it is smaller (not quantified: the depolymerisation and solvation enthalpies were not
sourced), so the screening and the duties are conservative. R-101's year-average duty is 213 kW, its peak 1.57 MW at
the end of dosing (the dosed reactant accumulates to 16 %). Rejected: a batch with all nitromethane charged (SRC-3: the
homogeneous bases heat to 70 to 75 C in a laboratory flask even with 2 h of dosing).

**D-006 Hydrogenation (R-201), on-demand hydrogen and the kLa check.** Semi-batch with the Raney-nickel slurry in
methanol charged and the condensate dosed over 2.5 h (SRC-1, SRC-3), 0.5 h of post-reaction, 308 K, hydrogen fed on
demand at 1.4 MPa(a) (core ADR 0087): the liquid takes up the lesser of the kinetic demand and kLa (c* - c_L), with c*
from Henry's law. Henry's constant of hydrogen in methanol: 620 MPa at 293 K (SRC-7), 560 MPa at 323 K ASSUMED (the
source gives the sign of the temperature dependence, not its size); water's constant, which core's example uses, would
be wrong by a factor of about 90. kLa 0.05 1/s ASSUMED: no measured value; scripts/kla_check.py varies it:

| kLa (1/s) | share of the batch limited by the transfer | largest accumulation of the dosed reactant | MTSR (K) |
|---|---|---|---|
| 0.05 (base) | 0 | 0.20 | 323 |
| 0.02 | 0 | 0.26 | 327 |
| 0.01 | 0.82 | 0.44 | 342 |
| 0.006 | 0.97 | 0.69 | 386 |
| 0.004 | 0.98 | 0.82 | 438 |
| 0.002 | 0.99 | 0.92 | 502 |

So down to about 0.02 1/s the kinetics, not the gas transfer, limit the uptake; below about 0.01 1/s the reaction
becomes transfer-limited, the nitro compound accumulates and the cooling-failure temperature exceeds the solvent's
boiling point (337.6 K): the vessel's kLa at the dosing's peak draw (61 kg/h of hydrogen per batch peak, 0.0084 kmol/s
at 2.5 h, 75.5 kmol or 152 kg per batch) must be measured and the dosing interlocked on the hydrogen uptake. Reactions
(all ASSUMED second-order, one activation energy 40 kJ/mol): HYD (TNM to tris, k 0.05 m3/(kmol s) at 308 K, -557 kJ/mol,
SRC-8), HYD_DHN (nitro diol to serinol), FORMRED (excess formaldehyde to methanol, k 0.01) and MTRIS (reductive
N-methylation, k 2e-7, about 1 % of the tris; US 3 338 970 and US 3 527 808 name N-methyl tris as a by-product).
The catalyst: 4.9 wt% of the TNM (SRC-1), 19.3 kg/h of nickel in the charge; it is filtered under nitrogen on F-201
(all of it to the wet cake, 0.3 kg of liquor per kg of nickel) and re-used about 50 times in the vessel (2 % lost per
batch, ASSUMED): the flowsheet shows one charge fed and discharged (the cake S16 to regeneration and metal recovery),
because core 1.14.0 does not converge a catalyst recycle through a filter (L-7); the net use enters the LCA as a
consumable. The residual-nickel limit of the grade is met by the carbon treatment and a polish filter, not modelled
(L-6).

**D-007 Crude crystallisation and the second crop.** The filtrate (tris 14 wt% in methanol with 9 wt% water, serinol
0.3 wt%) is cooled to 273 K (SRC-1, SRC-2): CR-301 is an imposed yield, 80 % of the dissolved tris (ASSUMED: SRC-2 reports
62 % for the first crop from methanol with dichloromethane, SRC-5's solubility of tris in 90 wt% methanol, 0.37 mol/kg
at 288 K, would leave about 8 to 15 %; the water of the liquor raises the solubility). The centrifuge cake carries 0.25 kg
of liquor per kg. The mother liquors go to C-301 (98.5 % of the methanol and 5 % of the water to the overhead, the
non-volatile tris and amino diols below): the aqueous concentrate (tris 32 wt% in water with the serinol) is cooled to
283 K for a second crop, CR-302, on the solubility of tris in water (SRC-5, SRC-6: 4.14 mol/kg at 283.2 K, 0.50 kg/kg),
spectators with a zero salting-out coefficient (the methanol would lower the solubility: a lower bound). Its liquor goes
back to C-301 except a 6 % purge to incineration: the purge sets the impurity level (serinol and N-methyl tris
accumulate to 4 % of the loop's liquor; US 3 527 808 controls such a ratio) and carries 16 % of the tris made, so the
yield on nitromethane is 78 % (CN113200877A: 87 to 90 %; CN100343226C: about 62 %). The purge fraction is the lever:
0.02 would raise the yield to about 90 % and the impurities in the loop to 13 % (not modelled in the solubility).

**D-008 Refining crystallisation by drowning-out (CR-401).** The crude crops (98 wt% tris) are dissolved in water at 308 K
(R-401: 1.3 kg of water per kg of tris, 0.74 of the 35 C solubility 0.88 kg/kg, SRC-5) and methanol (1.5 kg per kg of
water, the recovered methanol of C-401) is added at 288 K. The table crystalliser of core (ADR 0091) predicts the crystals
from SRC-5, but it takes no dissolved component but the antisolvent and any trace of serinol, N-methyl tris or
formaldehyde is refused; CR-401 is therefore an imposed yield, and scripts/solubility_check.py runs core's table reader
on the converged feed (water, tris and methanol only) and prints the crystals the table predicts at 288 K against the
imposed 45 % (the table value is the pure-system one; the impurities' effect on the solubility is not counted). A
drowning-out from a tris solution is inherently a low-yield-per-pass step (the solvent grows as the antisolvent is
added): the mother liquor goes to C-401 (99.5 % of the methanol to the overhead, recycled as the antisolvent, the rest
to the hydrogenator's diluent), the aqueous bottoms (tris 29 wt%) back to the dissolver with a 3 % purge. Rejected:
recrystallisation from water by cooling from 80 C (CN100343226C: no solubility of tris in water above 45 C was read, and
the table of SRC-5 ends at 35 C); the acetone/methanol/water mixture of CN113200877A (acetone adds a third solvent
and a recovery; no solubility). The centrifuge washes the cake with methanol; the dryer (core's dryer model, 323 K,
0.2 wt% volatiles) takes the methanol and water off; the product is 99.7 wt% tris (0.12 wt% methanol, 0.08 wt% water,
0.06 wt% serinol, 0.01 wt% N-methyl tris); tris's II-I transition at 407 K and fusion at 445 K are far above.

**D-009 Methanol recovery, recycle and purge.** C-301 and C-401 are component separators standing for the recipe's batch
stills; the flowsheet's methanol recovery is 98.5 % and 99.5 % (ASSUMED); the recycles are converged at S25, S30,
S43 and S45 (core ADR 0060, four tears). The recovered methanol is split to the Henry charge, the hydrogenator's diluent
and the surplus (a splitter solved by two specifications). The mother-liquor purges (S31 to incineration, S46 to
wastewater) close the water and the impurity balances; the evaporator's condensate carries 1.3 kg/h of formaldehyde
(0.5 % of it) to wastewater treatment.

**D-010 Energy.** LP steam 350 kPa(a), cooling water 298/308 K, brine 263/268 K (ASSUMED). The reactors', the
crystallisers' and the dissolver's duties come from cheme's models (R-101 213 kW, R-201 445 kW, CR-301 69 kW, CR-401 34 kW);
the dryer's from core's dryer formula; the evaporator's and the columns' are hand arithmetic from the stream table
(scripts/duties.py, latent heats from the package values, an ASSUMED reflux ratio of 1.5, the feed exchangers' heat
recovery not credited), given as ASSUMED. Per kg of tris: 10.3 kWh of LP steam (37 MJ/kg; the dossier's order of
magnitude of 10 to 15 MJ/kg is exceeded because the methanol, 4.4 kg per kg product in the refining alone, is recycled
through two columns at a reflux of 1.5 and the formalin's water is evaporated), 12.3 kWh to cooling water, 0.41 kWh to
brine, 0.86 kWh of electricity (ASSUMED agitators, impeller, pumps and vacuum pumps). The steam use is a sensitivity of the LCA
(reflux ratio, heat recovery, MVR on E-101).

**D-011 Hazards.** `cheme process reactor-hazards` (conservative heat basis, D-005): R-101 dT_ad 505 K (the condensation),
the largest accumulation 0.16 at the end of the dosing, MTSR 391 K against an MTT of 337.6 K (methanol's boiling point):
a cooling failure takes the mass past the solvent's boiling point and, with the nitro compounds (TNM, nitromethane, the
nitro diol; the core screen flags the C-nitro group), possibly toward their decomposition (the NIST note, 457 K, is no
onset): no TD24 and no Stoessel class are sourced, so no class is assigned (the warning stands); calorimetry of the
reaction mass (DSC, ARC, reaction calorimetry) is the first open item. R-201: dT_ad 255 K (HYD), accumulation 0.20, MTSR
323 K, below the MTT; with the hydrogen supply left open, a cooling failure lets the accumulated reactants react with
the gas they need (conservative note of the tool). Design consequences, from the dossier's sources (CAMEO Chemicals, ICSC
for nitromethane: sensitised by amines and strong bases, burning under confinement may detonate): the nitromethane is
dosed into the formaldehyde and base, never premixed; its inventory is minimised and its storage relief-protected;
dry nitronate salts must not form; the Henry step's dosing is interlocked on temperature, agitation and cooling, with a
quench or dump and relief (the jacket check shows no margin, D-003, L-3); do not heat the concentrated crude TNM
(L-4: the concentration steps work on the hydrogenated, not the nitro, liquor); the Raney nickel is pyrophoric and is
handled wet under nitrogen; hydrogen at 1.4 MPa needs gas detection, a relief to the thermal oxidiser and an uptake
interlock (the kLa table, D-006); formaldehyde (a carcinogen category 1B in the EU, as the dossier states) and methanol
need scrubbing of the vents; the formaldehyde-containing wastewater and the nitrogen-padded centrifuges need vent
treatment. No HAZOP yet.

**D-012 LCI and LCA.** lca/lca.yaml: a cradle-to-gate carbon footprint per kg of dried tris at the plant gate,
unpackaged (the brief), formatted so that it can be compared with supplier product carbon footprints (TfS PCF Guideline
v3: cradle-to-gate, allocation stated, climate change, data quality). Purchased inputs: the formalin to formaldehyde-1,
the hydrogen to hydrogen-1 (Atlas links through `dataset:`); the electricity of the US Gulf Coast (eGRID2023 SRMV, public
domain); steam as heat from natural gas, cooling water and brine as electricity (project factors, ESTIMATE/PROXY with
their basis, the UK DESNZ factors for gas and water treatment standing in for the US); KOH, triethylamine, oxalic acid,
carbon, Raney nickel and the incineration and metal recovery are gaps (never 0), with the consumables per batch (the
catalyst's net use 2 % a batch, ASSUMED). Nitromethane: the library entry nitromethane-1 (issue #1407, reviewed on its own branch, not yet on main) is linked in
lca/mappings.yaml (`dataset: processes/nitromethane-1/lca/dataset.yaml`, product NM, mass allocation) and resolves when it
merges; until then the screening chain uses `scripts/nitromethane-proxy/`, a Tier 0 stoichiometric PLACEHOLDER (core
`cheme assess lci-estimate`: methane and nitric acid to nitromethane at an ASSUMED 50 % efficiency; nitric acid linked
to nitric-acid-1), and lca/chain-sensitivity.md replaces its line by nitromethane-1's reported foreground screening
(per kg of nitromethane, 3.21 kg CO2-eq mass-allocated: N2O 2.09, CO2 0.90, electricity 0.22; 1.88 energy-allocated; 4.22
N-mole-allocated; N2O at 0.15 % of the nitric acid 1.4, at 3 % 7.3). Allocation: one product; the surplus methanol
(0.089 kg/kg) is a by-product left burden-free under cut-off (an ordinary by-product would share the burdens; by mass 8.2 %,
a sensitivity). Results. The committed lca/results.md is the library's partial result: 2.81 kg CO2-eq per kg of tris from the
utilities alone (LP steam 2.43, 87 %; electricity 0.29; brine and cooling water 0.09), the purchased inputs being gaps.
The screening chain (`cheme run scripts/lca_chain.py`, lca/chain-results.md: the library datasets of hydrogen-1,
formaldehyde-1 (with methanol-1), nitric-acid-1 (with ammonia-1) linked to open factors, the nitromethane placeholder)
gives 6.11 kg CO2-eq per kg of tris base, cradle-to-gate, climate change only, partial: LP steam 2.43 (40 %), nitromethane
(placeholder) 1.35 (22 %), formalin 1.19 (19 %), hydrogen 0.77 (13 %), electricity 0.29 (5 %), cooling water and brine 0.09
(1.5 %); the gaps (KOH, triethylamine, oxalic acid, carbon, Raney nickel, the spent catalyst and the incineration of the
purge, the syngas of methanol-1 counted as upstream only) are listed with their quantities. Sensitivity
(lca/chain-sensitivity.md, ASSUMED ranges): LP steam x 0.5 to x 1.5 moves it -20 % to +20 %; the nitromethane placeholder x 0.5
to x 4 -11 % to +66 %; a 90 % yield instead of 78 % -7 %; green hydrogen -11 %; renewable power -6 %; the combined best and
worst cases 3.87 and 11.4. With nitromethane-1 (mass allocation) in place of the placeholder the chain is 6.84 kg CO2-eq per kg (energy
allocation 5.98, N-mole 7.49, N2O 0.15 % to 3 %: 5.67 to 9.48). The three drivers are the heat of the two columns (reflux ratio, heat recovery), the nitromethane
(its N2O) and the yield on it; the formalin's methanol chain is incomplete. Data quality: the
foreground is ASSUMED where the sources are silent (DQR of the library's pedigree, Tier 2 concept); the factors are PROXY or ESTIMATE
(UK factors for a US site, a method mix of AR4/AR5 and AR6), which the tool flags.

**D-013 PMI.** `cheme assess metrics --component TRIS_S`: PMI 3.03 kg per kg of tris counting water, 1.89 of reagents
(nitromethane 0.65, formaldehyde 1.07, hydrogen 0.07, nickel 0.08, with the formalin's water 1.08 in the water class),
no net solvent (the methanol is recovered and the excess formaldehyde makes it; the consumables KOH, triethylamine, oxalic
acid and carbon are not counted, not being flowsheet streams); complete E-factor 2.03, simple E-factor 0.89; atom economy
of the two main reactions 100 % (NITROALDOL) and 77 % (HYD).

## Core features used and limits

Core 1.14.0 and main of 2026-12-10: semi-batch with dosing, thermal screening and the energetic-group screen; hydrogen on
demand with a kLa-limited uptake; filters (solid_separation); imposed-yield and solubility-based crystallisers; the dryer;
component separators; four tears and five design specifications solved together; the batch recipe with vessel sizing and
the jacket check.

- **L-1** No open kinetics for either step: the rate laws (D-005, D-006) are ASSUMED and calibrated to the patents'
  times; calorimetry with the hydrogen uptake would replace them.
- **L-2** No property package covers these liquors (methanol, water, tris, formaldehyde with its hemiformals and
  polyoxymethylene species): the formaldehyde is the monomer unit, the VLE of the columns is specified recoveries, the
  duties lumped heat capacities and latent heats. No activity or electrolyte model.
- **L-3** The jacket removes 100 to 220 kW of the 1.6 to 1.7 MW peak: an external exchanger is assumed and sized with no
  margin on the dosing times (1.07 h and 2.42 h shortest, against 1.2 and 2.5 h); a slower dosing or the alumina
  variant would relax it.
- **L-4** No TD24 and no thermal data of TNM in solution: no Stoessel class; the energetic-group screen warns for
  every reactor that holds a nitro compound (R-401 as well, with traces).
- **L-5** The crystallisers: the crude crop (80 %) and the refining (45 % per pass) are imposed yields (the refining's
  table check in scripts/solubility_check.py); no data for the solubility of tris in methanol below 15 C or in the
  liquor with the impurities; no particle size.
- **L-6** The residual nickel (and aluminium) of the grade, the endotoxin and the compendial assay are not modelled; the
  carbon and polish filtration are consumables.
- **L-7** The catalyst re-use is outside the flowsheet (a tear through a filter does not converge in core 1.14.0).
- **L-8** The nitromethane is not hydrogenated in the model (it is a non-reacting spectator in R-201); in practice the
  unconverted 0.4 kg/h would be reduced to methylamine over the nickel.
- **L-9** No equipment list, P&IDs, layout, HAZOP or cost estimate yet; the vent and off-gas treatment is not modelled.
