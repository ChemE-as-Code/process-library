# Design decisions: tris-1

Tris base (tris(hydroxymethyl)aminomethane, tromethamine, THAM) by the Henry condensation of nitromethane and
paraformaldehyde in methanol and Raney-nickel hydrogenation, a batch plant at the concept stage (issue
[#1404](https://github.com/ChemE-as-Code/process-library/issues/1404)). Every value the files carry is given with its
source or marked ASSUMED; the numbers live in the YAML files, this file keeps the decisions and the reasons.
Maturity `concept`, validation `unreviewed`.

Tools: cheme-as-code core 1.15.0 at commit 62510eceaaff5962f8890e5f7daca8c0dc36a9ed (release 1.15.0, 2026-12-10), run
as `uvx --from git+https://github.com/ChemE-as-Code/core.git@62510eceaaff5962f8890e5f7daca8c0dc36a9ed cheme ...`:
semi-batch reactors with on-demand hydrogen (ADR 0087), the antisolvent table (ADR 0091, used as a cross-check),
reactor-hazard screening (ADR 0058), the recipe with its jacket check (ADR 0073), PMI (ADR 0086), the LCA with carbon
accounting. Every number below was reproduced with this pin (built at 1.14.0, commit 067587fa; the outputs are
identical at 1.15.0). The energetic-group screen (ADR 0088) needs core's
`chemistry` extra (RDKit), which the pinned command does not install: it was not re-run at the pin (D-011). The column
and heat-integration scripts (D-015) need the `props` extra (thermo), as the library's balance-script check installs it:
`uvx --from "cheme-as-code[props] @ git+https://github.com/ChemE-as-Code/core.git@62510eceaaff5962f8890e5f7daca8c0dc36a9ed" cheme run scripts/columns.py`.

## Revision after the independent review (2026-12-10)

The review's findings changed the design; each change is in the decision it belongs to:

- the brief's 95 % solvent recovery is now the base case, with fresh methanol make-up and the losses to air and
  incineration (D-009); the earlier, higher recoveries are an LCA scenario (D-012);
- the reaction water leaves as vapour from a new evaporator E-301 on the C-301 bottoms, the second crop is a real
  crop and the purge is set by the impurities: the yield on nitromethane rose from 78 % to 87 % (D-007);
- the C-301 bottoms leave at their bubble point and are cooled in E-301's concentrate cooler (D-010);
- the reactors reject their heat to a declared chilled-water utility at 283 K, and the dosing is lengthened to 3 h
  (R-101) and 5 h (R-201), which more than halves the peak duties (D-003, D-005, D-006);
- the hydrogenation of the excess formaldehyde (FORMRED) is ASSUMED with no source (D-004);
- the LCA gaps the review listed are filled or estimated, the nitromethane-1 value is chained, and the screening
  files are relabelled (D-012); a GMP finishing sub-activity, purified water and the quality limits are added (D-014).

## Revision: simulated distillation and heat integration (2026-12-10)

The methanol recovery columns C-301 and C-401 are simulated stage by stage on an NRTL vapour-liquid equilibrium
(scripts/columns.py) instead of the hand arithmetic at a reflux ratio of 1.5: the minimum reflux is the tangent pinch
(0.62 and 0.65), the operating reflux 1.25 times it, and the LP steam falls from 9.4 to 7.4 kWh per kg; the old low end
(5.8 kWh/kg at a reflux of 0.5) lay below the minimum reflux and is dropped. A pinch analysis on the stream table gives
a heat-integrated target of 6.2 kWh/kg, which is not the base case. The rate laws carry an ASSUMED uncertainty and
`cheme process reactor-uncertainty` gives the reactors' spread (D-015).

## Source register

| id | source | what it gives | read |
|---|---|---|---|
| SRC-1 | CN113200877A (Shexian Jindong, 2021), Example 1, English machine translation on Google Patents | the route and its loadings: 85 g nitromethane, 149.6 g paraformaldehyde (DP 7 to 8), 153 g methanol, KOH 0.51 g, triethylamine 0.11 g, nitromethane over 1.2 h at 35 +/- 5 C then 5 h, pH 8.5 with oxalic acid; hydrogenation with 750 g methanol and 10.2 g Raney nickel at 30 to 40 C, 1.3 MPa, 2.5 h; decolourising at 50 to 60 C, crude at 0 to 2 C; refining from acetone/methanol/water; 87 to 90 % overall yield on nitromethane across Examples 1 to 6 (Example 1: 90 %, 151.8 g). Its control thresholds were re-read in review as 85 % (the temperature stage) and 80 % (the pH stage); the model does not use them | read 2026-12-09/10 (via the dossier and core's Tier 1b example) |
| SRC-2 | EP 0003460 B1 (Societe Chimique de la Grande Paroisse, 1978; US 4 233 245 A the US member), on Google Patents | Raney nickel 5 wt% of the nitro alcohol, 30 to 60 bar, 40 to 47 C, methanol with dichloromethane (the claims a range; the example about 0.8 %); first crop at 0 C for 2 h 62 %, with the second crop (98 % pure) 77.6 %, above 90 % with a third; that water is harmful in the hydrogenation is stated in the EP text | opened 2026-12-10 |
| SRC-3 | WO2025023573A1 (Hanwha, priority 26 Jul 2023), on Google Patents | formaldehyde 2 to 10 mol per mol of nitromethane (3 to 5 preferred), 37 wt% formalin in the examples; with homogeneous bases (NaOH, trimethylamine, triethylamine) an ice bath keeps the laboratory batch below 60 C; the basic-alumina examples run at 60 C with selectivity above 99.9 %; the peak temperatures of its comparison table were not read, so no peak value is stated here; hydrogenation: Raney-nickel slurry in methanol, the TNM solution fed over 2.5 h, 0.5 h of stirring | opened 2026-12-10, re-read in review |
| SRC-4 | CN100343226C (Jiangyin Nijiaxiang, 2006) and the dossier of issue #1404 | plant example: 110 kg nitromethane, 185 kg paraformaldehyde, 150 kg methanol, KOH 0.3 kg; hydrogenation with 900 kg methanol and 20 kg Ni at 40 to 50 C and 2 to 3 MPa; the methanol distilled from the mother liquor (95 % or stronger) re-used in the reduction (a purity, not a recovery rate; corrected 2026-12-10 against the Chinese original), a methanol consumption of about 1.6 t per t of product | via the dossier; the methanol statement checked on Google Patents |
| SRC-5 | Schindler, Robinson, Bates (1968) J. Res. Natl. Bur. Stand. 72A(2):141-148, doi:10.6028/jres.072A.014, Table 2 (archive.org full text, a US government work) | solubility of tris in water-methanol mixtures at 15, 25 and 35 C and 0 to 100 wt% methanol, mol/kg solvent (pure water 4.593, 5.780, 7.261; pure methanol 0.2186, 0.2918, 0.4266; 90 wt% methanol 0.370 at 15 C). The 35 C value at 70 wt% methanol (2.503) breaks its row's trend and may be an OCR error; it is not used (scripts/solubility_check.py) | opened 2026-12-10 |
| SRC-6 | Lodeiro, Turner, Achterberg, Gregson, Reid, Clegg (2021) J. Chem. Eng. Data 66:437-455, doi:10.1021/acs.jced.0c00744 (accepted manuscript NSF PAR 10280688), Table 1 | independent tris solubility in water 278.2 K 3.628, 283.2 K 4.136, 288.2 K 4.386 to 4.564, 298.15 K 5.62 to 5.83, 308.15 K 6.85 to 7.26 mol/kg, up to 318.2 K; agrees with SRC-5 | opened 2026-12-10 |
| SRC-7 | Liu, Takemura, Yabe (1996) J. Chem. Eng. Data 41(5), "Solubility of hydrogen in liquid methanol and methyl formate at 20 C to 140 C" (OSTI 378030, abstract) | Henry constant of hydrogen in methanol about 620 MPa at 20 C, decreasing as the temperature rises | abstract read 2026-12-10 |
| SRC-8 | NIST Chemistry WebBook, tris (C77861) and tris(hydroxymethyl)nitromethane (C126114), through the dossier of #1404 | formation enthalpies (TNM(s) -729.4 kJ/mol, Currie et al. 1952; tris(s) -717.8, Laynez et al. 1970); tris solid Cp 167 to 171 J/(mol K); TNM solid transition about 354 K and a decomposition noted at 457 K (Murrill and Breed 1970, a DSC note, not an onset or kinetics) | via the dossier |
| SRC-9 | The dossier of issue #1404 (8 Dec 2026) and the brief decisions of 9 Dec 2026 (an issue comment that restates a licensed handbook chapter is not used) | capacities, producers, hazards of nitromethane and formaldehyde from CAMEO Chemicals, ICSC and DOT ERG as cited in the dossier, the USP-NF impurity profile, the downstream use, the brief's 95 % solvent recovery | 2026-12-10 |
| SRC-10 | thermo 0.6.1 and chemicals 1.5.2 (C. Bell and contributors, MIT), package values (library ADR 0037) | liquid molar volume, heat capacity, latent heat and boiling point of water, methanol and nitromethane; tris's molar volume and serinol's volume and heat capacity are package estimates (ASSUMED here); the underlying works were not read | 2026-12-10 |
| SRC-11 | ICH Q3D(R2) guideline for elemental impurities (ICH, 2022) | nickel is a class 2A element with permitted daily exposures of 200 ug/day oral, 20 ug/day parenteral and 6 ug/day by inhalation (Table A.2.1, rounded from the nickel monograph's 220, 22 and 6.0) | read 2026-12-10 (the Step 4 guideline, 2022) |
| SRC-12 | UN Statistics Division, correspondence HS 2022 to CPC Ver. 2.1 (as listed on worldoftaxonomy.com) | HS 2922.19 (amino-alcohols, their ethers and esters, and salts) maps to CPC 34150 | read 2026-12-10 |

US 3 338 970 and US 3 527 808 (by-products, evaporative finishing) are cited only as the dossier restates them; they
were not read.

Searched without success (2026-12-10): kinetics of the Henry step or of the TNM hydrogenation over Raney nickel (none
published); DSC, ARC or kinetic data for the thermal decomposition of TNM, so no TD24; the heat of the Henry
condensation by calorimetry; a measured kLa for a slurry hydrogenator of this duty; solubility of tris below 15 C in
water-methanol (only pure water, SRC-6); the content and level of impurities in crude tris beyond the patents' names;
the fate of the excess formaldehyde in the hydrogenation.

## Decisions

**D-001 Route (two folders).** The brief decided on 9 Dec 2026 (issue #1404): `tris-1` is the base and
`tris-hydrochloride-1` the salt, each its own folder and dedicated train (library ADR 0035); the nitromethane is a
purchased input (D-012). The route is the one all patents use: Henry condensation of nitromethane with three
formaldehyde units in methanol over a base to TNM, then hydrogenation over Raney nickel in methanol (SRC-1 to SRC-4).
Rejected: the electrolytic reduction (historical only, dossier); the basic-alumina condensation in aqueous formalin
(SRC-3: it avoids the ice bath of the homogeneous bases but runs in aqueous formalin, and water harms the Raney-nickel
step, SRC-2, so it would add a water-removal step before the hydrogenation; worth a variant once its yield is
reported); Pd/C (reductive dehydroxylation, US 9 212 126 B2, dossier); the continuous fixed-bed hydrogenation
(CN115872875A, dossier: out of scope for a batch train); the CSC/ANGUS aqueous evaporative finishing with butanol
(US 3 338 970, dossier, not read). **Open:** the Chinese producers' variant (the base by another nitromethane supply,
e.g. the chloroacetate route to nitromethane, and their own work-up) is not modelled; its footprint is open.

**D-002 Capacity, hours, site, boundary.** 2000 t/a of dried tris base, 7920 h/a, US Gulf Coast base case, the brief's
grade (multi-compendial biopharma, with a residual-nickel limit); ASSUMED. Dedicated train (ADR 0035): changeovers
between products, idle time of a multipurpose train and shared tank farms, solvent recovery serving other products
are outside the boundary; the burden per kg is a lower bound for a multipurpose plant. The boundary is
cradle-to-gate, the product at the plant gate to packing; packaging excluded.

**D-003 Batch recipe.** process/recipe.yaml: nine unit procedures, one batch of 2399 kg every 9.5 h, 834 batches a
year. The condensation (charge 1 h, dosing 3 h, post-reaction 5 h, transfer 0.5 h) and the refining (dissolve 2.5 h,
methanol dosing 2 h, cooling 2 h, centrifuging 3 h) are both 9.5 h; `cheme process recipe` names the condensation
(CONDENSE) the bottleneck, the refining (REFINE) being equally long; the methanol recovery stills 7 h
each (ASSUMED), the hydrogenation 8 h (dosing 5 h from the semi-batch model), the drying 4.9 h from core's drying rate.
The recipe closes the flowsheet's annual rate (252.526 kg/h). Vessels (sized by the recipe): R-101 8 m3 (5.6 m3 of
batch), R-201 40 m3 (21.5 m3), D-401 6.3 m3. The vessels' own jackets cannot remove the dosing's heat, so R-101 and
R-201 carry an external pump-around exchanger (70 m2, U 1000 W/(m2 K), chilled water at 283 K, ASSUMED). With the
dosing lengthened after review (3 h and 5 h instead of 1.2 h and 2.5 h) the peak duties are 587 kW and 756 kW against
the 1750 kW the exchanger removes: a margin of 3.0 and 2.3. `cheme process recipe` gives the shortest dosing the
exchanger allows, 0.94 h and 2.16 h. The chilled water is a declared utility of the flowsheet (product CHW, 283/288 K),
so the recipe's coolant and the flowsheet's routing agree (review finding 4). A plate exchanger on a Raney-nickel and
hydrogen slurry is questionable (fouling, erosion, hydrogen in the loop): internal coils or a loop reactor with an
external exchanger on the liquid are the usual choices; open for basic engineering.

**D-004 Feeds, ratios and design specifications.** Set by specifications (core ADR 0070): the capacity (the
nitromethane feed, 145.64 kg/h, with the formalin at 3.262 kg per kg of nitromethane, i.e. 3.30 mol of formaldehyde per
mol after the evaporator's 0.5 % loss, and the hydrogen following at 0.10973 kg per kg, what the batch draws), the methanol of the Henry
charge (1.0 kg per kg of formaldehyde, SRC-1: 153 g on 149.6 g) and of the hydrogenation diluent (3.5 kg per kg of TNM,
SRC-1: 750 g on 210 g; the spec varies the fresh methanol make-up S50), the nickel charge (4.9 wt% of TNM, SRC-1), the
water of the refining dissolver (1.3 kg per kg of tris) and the antisolvent (1.5 kg of methanol per kg of the
dissolver's water). Formaldehyde enters as 50 wt% formalin (formaldehyde-1) and is concentrated on site to 95 wt%
paraformaldehyde by a vacuum evaporator (E-101: 94.7 % of the water and 0.5 % of the formaldehyde to the condensate,
ASSUMED): the patents charge paraformaldehyde and the hydrogenation tolerates no water (SRC-2), and the concentration
closes the LCI chain on a library entry.

*The excess formaldehyde (FORMRED) is ASSUMED, with no source* (review finding 3). The 0.3 mol of formaldehyde per mol
of nitromethane that the Henry step does not take is modelled as hydrogenated to methanol over the nickel (0.761 kmol/h,
22.9 kg/h of formaldehyde to 24.4 kg/h of methanol, 0.097 kg per kg of tris; `cheme process reactors`, R-201). None of the four patents read states this
fate, and the earlier attribution to EP 0003460 and US 3 651 144 was wrong; the compendial tests for formals
suggest that part of it survives as hemiformals and formals. What depends on it: the methanol balance (the make-up
would be 0.097 kg/kg higher without it), the hydrogen (6 g/kg) and the carbon that leaves with the effluents. The
alternative fate (no FORMRED: the formaldehyde survives to the purges and effluent) is a sensitivity of the LCA (D-012,
+2 %); a third, the reductive methylation of tris by the free formaldehyde, would lower the yield and is bounded by the
yield sensitivity. Nitromethane is taken as pure (impurities such as nitroethane, which give the amino diols the
patents report, are not modelled).

**D-005 Henry condensation (R-101), kinetics.** Semi-batch (core ADR 0050): the nitromethane dosed over 3 h into the
paraformaldehyde and methanol, base (KOH and triethylamine, a consumable) already in it, at 308 K, then 5 h of
post-reaction; never the nitromethane premixed with the base (D-011). SRC-1 doses over 1.2 h; the dosing was
lengthened after review so that the peak duty and the accumulation fall (D-003, D-011). No open kinetics exist:
NITROALDOL is an ASSUMED second-order law (first in nitromethane and in formaldehyde, k 3.0e-4 m3/(kmol s) at 308 K,
Ea 50 kJ/mol), calibrated so that 99.9 % of the nitromethane converts within the patent's time; DHN (nitromethane with
two formaldehyde units, the under-hydroxymethylated nitro diol that hydrogenation turns into serinol) has the same law
at 3.1 % of the rate (3 % of the converted nitromethane, ASSUMED; no open level read). Heat of reaction: -290.5 kJ/mol
TNM, NIST formation enthalpies with gaseous formaldehyde and solid TNM (SRC-8, the dossier's value): the upper bound;
from paraformaldehyde and in solution it is smaller (not quantified: the depolymerisation and solvation enthalpies
were not sourced), so the screening and the duties are conservative. The dosed reactant accumulates to 9.2 % at the end
of the dosing (16 % at 1.2 h). Rejected: a batch with all nitromethane charged (SRC-3: the homogeneous bases need an
ice bath to stay below 60 C in a laboratory flask).

**D-006 Hydrogenation (R-201), on-demand hydrogen and the kLa check.** Semi-batch with the Raney-nickel slurry in
methanol charged and the condensate dosed over 5 h (SRC-1 and SRC-3 dose over 2.5 h; lengthened after review), 0.5 h of
post-reaction, 308 K, hydrogen fed on demand at 1.4 MPa(a) (core ADR 0087): the liquid takes up the lesser of the
kinetic demand and kLa (c* - c_L), with c* from Henry's law. Henry's constant of hydrogen in methanol: 620 MPa at 293 K
(SRC-7), 560 MPa at 323 K ASSUMED (the source gives the sign of the temperature dependence, not its size); water's
constant, which core's example uses, would be wrong by a factor of about 90. kLa 0.05 1/s ASSUMED: no measured value;
scripts/kla_check.py varies it (pin 067587f, 5 h dosing):

| kLa (1/s) | share of the batch limited by the transfer | largest accumulation of the dosed reactant | MTSR (K) |
|---|---|---|---|
| 0.05 (base) | 0 | 0.10 | 316 |
| 0.02 | 0 | 0.12 | 317 |
| 0.01 | 0 | 0.15 | 320 |
| 0.006 | 0.88 | 0.25 | 328 |
| 0.004 | 0.98 | 0.50 | 350 |
| 0.003 | 0.99 | 0.68 | 389 |
| 0.002 | 0.99 | 0.82 | 449 |

Down to about 0.01 1/s the kinetics, not the gas transfer, limit the uptake; below about 0.005 1/s the nitro compound
accumulates and the cooling-failure temperature exceeds the solvent's boiling point (337.6 K). The hydrogen per batch is
75.3 kmol (151.8 kg) with a peak draw of 30.5 kg/h at 3.9 h of the batch (`cheme process recipe`); the vessel's kLa at
that draw must be measured and the dosing interlocked on the hydrogen uptake. Reactions (all ASSUMED second-order, one
activation energy 40 kJ/mol): HYD (TNM to tris, k 0.05 m3/(kmol s) at 308 K, -557 kJ/mol, SRC-8), HYD_DHN (nitro diol
to serinol), FORMRED (excess formaldehyde to methanol, k 0.01; ASSUMED with no source, D-004) and MTRIS (reductive
N-methylation, k 2e-7: 0.42 % of the tris made becomes N-methyl tris, 0.03 wt% in the product; US 3 338 970 and
US 3 527 808 name N-methyl tris as a by-product, via the dossier). The catalyst: 4.9 wt% of the TNM (SRC-1), 17.3 kg/h of
nickel in the charge; it is filtered under nitrogen on F-201 (all of it to the wet cake, 0.3 kg of liquor per kg of
nickel) and re-used about 50 times in the vessel (2 % lost per batch, ASSUMED): the flowsheet shows one charge fed and
discharged (the cake S16 to regeneration and metal recovery), because core 1.14.0 does not converge a catalyst recycle
through a filter (L-7); the net use enters the LCA as a consumable.

**D-007 Crude crystallisation, the evaporator E-301 and the second crop.** The filtrate (tris 15 wt% in methanol with
6 wt% water, serinol 0.3 wt%) is cooled to 273 K (SRC-1, SRC-2): CR-301 is an imposed yield, 80 % of the dissolved tris
(ASSUMED: SRC-2 reports 62 % for the first crop from methanol with dichloromethane, SRC-5's solubility of tris in 90 wt%
methanol, 0.37 mol/kg at 288 K, would leave about 8 to 15 %; the water of the liquor raises the solubility). The
centrifuge cake carries 0.25 kg of liquor per kg. The mother liquors go to C-301 (98.5 % of the methanol and 5 % of the
water to the overhead, the non-volatile tris and amino diols below).

*As first built,* the C-301 bottoms were already saturated at 283 K, CR-302 crystallised about 3 % of a 2546 kg/h
aqueous loop holding 798 kg/h of tris, and the reaction water left only with the purge: the 78 % yield and the 16 % of
the tris incinerated followed from the ASSUMED water split (review finding 6). *Now* the bottoms (at their bubble point,
about 370 K) pass an evaporator E-301 that takes 30 % of their water, with the methanol, formaldehyde and nitromethane
left in them, off as vapour to the condenser and wastewater (ASSUMED; the evaporative concentration that US 3 338 970
describes, via the dossier), and cools the concentrate to 308 K on cooling water (0.77 kg of tris per kg of water,
below the 0.88 kg/kg solubility at 308 K, SRC-5). CR-302 cools it to 283 K and crystallises on the solubility of tris
in water (SRC-5, SRC-6: 4.14 mol/kg at 283.2 K, 0.50 kg/kg), spectators with a zero salting-out coefficient (a lower
bound): 33 kg/h of crystals, 35 % of the tris that enters. Its liquor goes back to C-301 except a 30 % purge to
incineration (ASSUMED): with the water leaving as vapour, the purge is set by the impurities, which hold at about
10 wt% of the loop's liquor (serinol 8.8, N-methyl tris 1.6 wt%; the first build held about 4.6 wt%; US 3 527 808
controls such a ratio). The loop is now 140 kg/h. The purge (0.24 kg per kg of product, 40 wt% organics) carries 6.4 %
of the tris made to incineration, the refining purge 3.2 % to wastewater; the yield on nitromethane is 87 %
(CN113200877A: 87 to 90 %; SRC-2: 77.6 % with two crops; CN100343226C: about 62 %). Both evaporation share and purge
are ASSUMED; a lower purge would raise the yield and the impurities of the second crop (the cake liquor carries them
into the refining). The vapour route was adopted because it converges, closes the water balance through the evaporator
rather than the purge, and gives the patents' yield; it rests on the zero salting-out coefficients and on the
impurities' solubility, neither of which is sourced.

**D-008 Refining crystallisation by drowning-out (CR-401).** The crude crops (81 wt% tris with their cake liquor) are dissolved in purified
water at 308 K (R-401: 1.3 kg of water per kg of tris, 0.74 of the 35 C solubility 0.88 kg/kg, SRC-5) and methanol
(1.5 kg per kg of water, the recovered methanol of C-401) is added at 288 K. The table crystalliser of core (ADR 0091)
predicts the crystals from SRC-5, but it takes no dissolved component but the antisolvent and any trace of serinol,
N-methyl tris or formaldehyde is refused; CR-401 is therefore an imposed yield, and scripts/solubility_check.py runs
core's table reader on the converged feed (water, tris and methanol only) and prints the crystals the table predicts
at 288 K against the imposed 45 % (the table value is the pure-system one; the impurities' effect on the solubility is
not counted). On the converged feed (549 kg/h tris, 739 kg/h water, 1128 kg/h methanol, solute-free methanol fraction
0.60) the table gives 0.174 kg tris per kg of solvent and 224 kg/h of crystals, a yield of 0.41; the imposed 0.45 is
ASSUMED above it (the script is a declared check script, library ADR 0069, so library CI runs it when this entry
changes). A drowning-out from a tris solution is inherently a low-yield-per-pass step (the solvent grows as the
antisolvent is added): the mother liquor goes to C-401 (99.5 % of the methanol to the overhead, recycled as the
antisolvent, the rest to the hydrogenator's diluent), the aqueous bottoms (tris 28 wt%) back to the dissolver with a
3 % purge. Rejected: recrystallisation from water by cooling from 80 C (CN100343226C: no solubility of tris in water
above 45 C was read; SRC-6 reaches 318 K, so a cooling crystallisation from water between 318 and 283 K is feasible and
would avoid most of the methanol distillation: the main option to cut the steam, D-010); the acetone/methanol/water
mixture of CN113200877A (acetone adds a third solvent and a recovery; no solubility). The centrifuge washes the cake with
methanol; the dryer (core's dryer model, 323 K, 0.2 wt% volatiles) takes the methanol and water off; the product is
99.6 wt% tris (0.18 wt% serinol, 0.12 wt% methanol, 0.08 wt% water, 0.03 wt% N-methyl tris); tris's II-I transition at
407 K and fusion at 445 K are far above.

**D-009 Methanol recovery, losses and make-up.** C-301 and C-401 are component separators standing for the recipe's
batch stills (98.5 % and 99.5 % of the methanol to the overhead, ASSUMED). *The brief governs the recovery:* 95 % of
the recovered methanol returns to use and 5 % is lost (ASSUMED, the brief, SRC-9), half to air (vents, tank breathing,
the centrifuges' and the dryer's off-gas: MLAIR) and half to incineration (still residues, off-spec cuts: MLINC); the
splitters L301 and L401 carry the losses. The losses (0.51 kg per kg of product) exceed the methanol the excess
formaldehyde makes (0.097 kg/kg, D-004), so fresh methanol (methanol-1) is bought: S50, 128.2 kg/h, 0.51 kg/kg, set by
the diluent specification; there is no methanol by-product. SRC-4 reports a methanol consumption of about 1.6 t per t,
the same order. *Scenario:* the recoveries of the first build (98.5 % and 99.5 % with no further loss) need no make-up
and leave the plant about methanol-neutral (the earlier 0.089 kg/kg surplus came with the earlier, larger aqueous loop);
they are a scenario of the LCA (D-012). The recycles are converged at S25, S30, S43 and S45 (core ADR 0060, four tears).
The mother-liquor purges (S31 to incineration, S46 to wastewater) close the impurity balances; the evaporators'
condensates (E-101, E-301) carry 1.6 kg/h of formaldehyde and 21.5 kg/h of methanol to wastewater treatment.

**D-010 Energy.** LP steam 350 kPa(a), cooling water 298/308 K, chilled water 283/288 K (an electric chiller of COP 4.5,
ASSUMED, the middle of 4 to 5), brine 263/268 K (ASSUMED). The reactors', the crystallisers' and the dissolver's duties
come from cheme's models (R-101 190 kW and R-201 397 kW year averages to chilled water, the stream table's Q3 and Q4); the dryer's from core's dryer
formula; the columns' from the NRTL stage-to-stage simulation of scripts/columns.py (D-015); the evaporators' are hand
arithmetic from the stream table (scripts/duties.py, latent heats from the package values), given as ASSUMED. The C-301
bottoms leave at their bubble point (366.8 K, scripts/columns.py) and are cooled in E-301's concentrate cooler (11 kW on
cooling water; review finding 7). C-401's bottoms preheat its feed in the feed/bottoms exchanger the stream table
already held (S44 at 374.2 K to S45 at 330 K, 39 kW credited, D-015). Per kg of tris: LP steam 7.38 kWh (E-101 0.62,
C-301 3.51, C-401 2.94, E-301 0.16, dryer and dissolver 0.15), 7.0 kWh to cooling water, 2.3 kWh to chilled water (0.52
kWh of chiller electricity), 0.40 kWh to brine, 0.88 kWh of electricity (ASSUMED agitators, impeller, pumps and vacuum
pumps). *The steam is a range* (review finding 8, narrowed by the simulation, D-015): 7.0 kWh/kg with both columns at
1.05 times their minimum reflux (about 20 stages each), 7.9 kWh/kg at 1.5 times (which also covers the 4 to 5 % by which
DWSIM's rigorous column puts the reboilers above the script); the first build's 9.4 (a reflux of 1.5 with no heat
recovery) and its low end of 5.8 (a reflux of 0.5, below the minimum of 0.62 and 0.65, which no column reaches) are
replaced. The methanol circulated, 10.2 kg per kg of product through the two columns, sets the load. Lower: the
heat-integrated target of 6.2 kWh/kg (D-015), a cooling crystallisation of the refining from water (D-008), MVR on
E-101 and C-301, or a double-effect pair of columns. The dossier's order of magnitude of 10 to 15 MJ/kg (2.8 to 4.2
kWh/kg) is below even the heat-integrated target, because of the methanol circulated.

**D-011 Hazards.** `cheme process reactor-hazards` (conservative heat basis, D-005): R-101 dT_ad 524 K (the
condensation), the largest accumulation 0.092 at the end of the 3 h dosing, MTSR 357 K against an MTT of 337.6 K
(methanol's boiling point). The MTSR exceeds the MTT for any heat of reaction above about 176 kJ/mol at this
accumulation (it did so above about 106 kJ/mol at the first build's 0.163). No TD24 is sourced, so the criticality
class cannot be assigned; with MTSR above MTT it is at least Stoessel class 3. R-201: dT_ad 270 K (HYD), accumulation
0.10, MTSR 316 K, below the MTT; with the hydrogen supply left open, a cooling failure lets the accumulated reactants
react with the gas they need (conservative note of the tool); R-201 fails the same way below a kLa of about 0.005 1/s
(D-006). The energetic-group screen was not re-run at the pin (D-011 header note); the first build's run of it flagged
the C-nitro group of TNM, nitromethane and the nitro diol, which this decision takes as given.

*Hazard statement.* A cooling failure during the Henry dosing takes the reaction mass past the boiling point of
methanol; with the nitro compounds present, the decomposition is not characterised. Measures before basic
engineering: evaporative cooling or reflux sized for the boil-up of the MTSR case; a relief system sized by the DIERS
method for the two-phase vent; dosing interlocked on temperature, agitation, cooling-water flow and (R-201) the hydrogen
uptake; the dosing kept at 3 h or longer; DSC and ARC of the reaction mass and of crude TNM, and reaction calorimetry of
both steps, to give TD24 and the class; the kLa of R-201 measured.

Further design consequences, from the dossier's sources (CAMEO Chemicals, ICSC for nitromethane: sensitised by amines
and strong bases, burning under confinement may detonate): the nitromethane is dosed into the formaldehyde and base,
never premixed; its inventory is minimised and its storage relief-protected; dry nitronate salts must not form; do not
heat the concentrated crude TNM (L-4: the concentration steps work on the hydrogenated, not the nitro, liquor); the
Raney nickel is pyrophoric and is handled wet under nitrogen; hydrogen at 1.4 MPa needs gas detection, a relief to the
thermal oxidiser and an uptake interlock; formaldehyde (a carcinogen category 1B in the EU, as the dossier states) and
methanol need scrubbing of the vents; the formaldehyde-containing wastewater and the nitrogen-padded centrifuges need
vent treatment. No HAZOP yet.

**D-012 LCI and LCA.** lca/lca.yaml: a cradle-to-gate carbon footprint per kg of dried tris at the plant gate,
unpackaged (the brief), in the form of the TfS PCF Guideline v3 (cradle-to-gate, allocation stated, fossil and
biogenic reported apart, data quality stated). It is a *screening value, not a supplier PCF*: no plant data, concept
design, proxies for several geographies.

- *Scope and allocation.* One product; at the brief's recovery there is no methanol by-product (D-009). In the
  higher-recovery scenario the plant is about methanol-neutral; where a design exports methanol, the rule is economic
  allocation (library ADR 0007, TfS), with an ASSUMED price ratio of methanol to tris of 1 to 20 (about 0.4 USD/kg
  against about 8 USD/kg, no open price source read), which would give the methanol about 0.4 % of the burdens.
- *AR version.* The plant's direct emissions are characterised with IPCC AR6 GWP100 (core's ipcc2021-gwp100); the
  background factors (DESNZ 2026, eGRID2023) are AR5-based and are not re-characterised. The difference for these
  factors is small (CH4 28 to 29.8, N2O 265 to 273 between AR5 and AR6): well under 1 % of the result, ASSUMED from
  their composition; core flags the method mix.
- *Fossil and biogenic.* `carbon_accounting:` is declared (-1/+1): every carbon input (natural gas, methanol,
  nitromethane) is fossil; the product holds 0.396 kg of fossil carbon per kg; biogenic lines are 0.
- *Purchased inputs.* The formalin to formaldehyde-1, the hydrogen to hydrogen-1, the methanol make-up to methanol-1, the
  nitromethane to nitromethane-1 (lca/mappings.yaml; nitromethane-1 is on main since #1558); in this study they are
  declared missing (core links a dataset only inside the folder) and the screening chain links them. Electricity: US
  Gulf Coast (eGRID2023 SRMV, at generation, public domain). Steam as heat from natural gas, and the water, wastewater
  and transport factors: UK DESNZ 2026 standing in for the US (PROXY). Purified water: mains water plus 2.5 kWh/m3 of
  purification (ESTIMATE). Chilled water and brine: chillers of COP 4.5 and 3 (ESTIMATE).
- *Gaps filled or estimated after review* (finding 11): the incineration of the purge and of the methanol losses as a
  direct fossil CO2 emission (emission_estimates: 0.59 and 1.35 kg CO2 per kg of waste, complete combustion, together
  0.48 kg per kg of tris); the effluent's organic carbon as fossil CO2 at the treatment (0.14 kg per kg of effluent,
  0.18 per kg of tris, factor wastewater-organic-kg); inbound transport, 500 km by road (ASSUMED) for every purchased
  material except the pipeline hydrogen (0.19 kg per kg of tris); the methanol make-up (methanol-1); the syngas of
  methanol-1, which the first chain counted as methane upstream only, by an estimate with the reformer's CO2
  (syngas-smr-kg, 0.46 kg CO2-eq per kg of syngas: the same as the earlier 0.47 within the estimate's accuracy, so the
  formalin was not materially understated). Still gaps (never 0): KOH, triethylamine, activated carbon,
  Raney nickel and the spent-catalyst treatment, the incinerator's own inputs (support fuel, power); the methanol lost
  to air is an NMVOC outside the IPCC list (its carbon would add about 0.34 kg CO2 per kg of tris if counted as
  oxidised in the air, not done). The oxalic acid is no longer a gap: since #1618 the Atlas LCI links it to
  oxalic-acid-1's dihydrate at its oxalic acid content (lca/mappings.yaml, ADR 0043).
- *The nitromethane basis.* The committed study leaves the nitromethane missing; the screening chain's base case still
  uses a Tier 0 stoichiometric placeholder (2.09 kg CO2-eq per kg). Nitromethane-1's reported 3.21 kg CO2-eq per kg (mass allocation)
  is *foreground only* (its nitric acid 1.56 kg, propane 0.79 kg and steam 2.46 kWh per kg are gaps there), so a tris
  value built on it is a lower bound. Chained with this chain's factors: 3.207 + 1.5605 x 0.759 (nitric-acid-1, 60 wt%)
  + 0.7934 x 0.466 (propane as natural gas upstream) + 2.4646 x 0.236 (steam) + 0.023 (water, cooling water,
  wastewater) = 5.37 kg CO2-eq per kg of nitromethane.
- *Results* (after D-015, the columns simulated). The committed lca/results.md (core's output) is partial: 3.16 kg
  CO2-eq per kg from what this study characterises (steam 1.74, the incineration CO2 0.48, electricity 0.30, transport
  0.19, effluent 0.18, chilled water 0.17, the rest 0.10). The screening chain (`cheme run scripts/lca_chain.py`,
  lca/screening/, not a library output) gives 6.54 kg CO2-eq per kg with the placeholder: steam 1.74 (26.7 %),
  nitromethane placeholder 1.20 (18.4 %), formalin 1.06 (16.2 %), hydrogen 0.68 (10.5 %), incineration CO2 0.48 (7.4 %),
  methanol make-up 0.43 (6.5 %), electricity 0.30 (4.5 %), transport 0.19, effluent 0.18, chilled water 0.17, brine,
  cooling water and the GMP area 0.10. With nitromethane-1 foreground only it is 7.18 (a lower bound); with
  nitromethane-1 chained, **8.43 kg CO2-eq per kg**, the best screening estimate (nitromethane 37 %, steam 21 %, formalin
  13 %, hydrogen 8 %). The first build's columns at a reflux of 1.5 gave 7.01, 7.65 and 8.90.
- *Sensitivity* (scripts/lca_sensitivity.py, lca/screening/chain-sensitivity.md, ASSUMED ranges, on the 6.54 base):
  steam heat-integrated (the pinch target, D-015) -4 %; the columns at 1.05 x Rmin -2 %, at 1.5 x Rmin +2 %; solvent
  recovery as first built -12 %; FORMRED not running +2 %; yield 78 % +5 %, 90 % -1 %; green hydrogen -9 %; renewable
  power -9 %; transport doubled +3 %; nitromethane-1 energy allocation 7.15, N-mole shares 9.39, N2O x 3 10.83, N2O abated
  by 90 % 7.34; best case 6.17, worst case 11.94.
- *Geography proxies.* UK DESNZ factors for steam, water, wastewater and road transport at a US site; eGRID at generation
  (no T&D losses, no upstream) for the electricity; core flags the geography and the method mix, and the result is
  screening.
- *Data quality.* Core's TfS rating of the committed dataset (climate change, 28 exchanges): DQR 1.77 (TeR 3.00, GeR
  1.00, TiR 1.31); PEF-style DQR 2.26 (precision 3.72, completeness 4.00); primary data share 0 %; the weakest is the
  technological representativeness (a concept design). The rating scores the foreground's exchanges against the
  declared site and year; it does not see that the background factors are UK proxies, which the PROXY status records.
- *Classification.* ISIC Rev. 4 2011 (basic chemicals; the base is an intermediate, corrected from 2100), CPC Ver. 2.1
  34150 (SRC-12).

**D-013 PMI.** `cheme assess metrics --component TRIS_S`: PMI 3.27 kg per kg of tris crystals counting water: reagents
1.69 (nitromethane 0.59, formaldehyde 0.96, hydrogen 0.065, nickel 0.07), solvents 0.52 (the methanol make-up), water
1.03 (the formalin's water and the purified water), consumables 0.03 (KOH, triethylamine, oxalic acid, carbon, the
nickel's net use); complete E-factor 2.27, simple E-factor 0.72; of the solvent leaving the plant, 0.26 kg/kg is
incinerated, 0.26 emitted and 0.10 to wastewater. Atom economy of the two main reactions 100 % (NITROALDOL) and 77 %
(HYD). The GMP area's kWh are not counted (not a mass).

**D-014 Grade, GMP finishing and the impurities not modelled.** The brief's grade is multi-compendial for biopharma.
*GMP sub-activity:* the refining crystallisation, centrifuge, drying and packing run in a classified area (grade D, ISO
8 at rest); its air handling is a labelled sub-activity of the LCA (consumables gmp-hvac-*, scripts/gmp_overhead.py:
0.065 kWh of electricity and 0.012 kWh of heat per kg, a US Gulf Coast climate, ASSUMED), removable (-0.4 %). *Purified
water* feeds the refining dissolver (factor purified-water-kg). *Residual nickel* is not demonstrated: amino alcohols
chelate Ni2+ and Al3+, so the metal can follow the product through the crystallisations. The basis is ICH Q3D(R2)
(SRC-11): nickel is class 2A with a permitted daily exposure of 200 ug/day oral and 20 ug/day parenteral (Table A.2.1), which for a
buffer at gram doses means a specification in the low ppm. Candidate removal steps, none modelled: the catalyst
filtration with a fine polish filter (0.2 um), the activated carbon of the decolourising, a chelating ion-exchange
resin (iminodiacetate type) on the refining solution, and the rejection in the two crystallisations, to be confirmed by
ICP-MS of the product. Aluminium from the Raney alloy has no ICH Q3D PDE but is a compendial concern for parenteral
use. *Oxalate* (from the pH adjustment with oxalic acid) and *endotoxin* (bioburden of the aqueous refining) are not
modelled: the compendial grades limit both, and the refining from purified water under GMP is the control. The
compendial assay is not modelled beyond the 99.6 wt% of the model product.

**D-015 The columns simulated, heat integration and the reactors' spread (2026-12-10).** The review left the energy as
the weakest part: C-301 and C-401 were hand arithmetic at an ASSUMED reflux ratio of 1.5, and LP steam (9.4 kWh/kg, a
quarter to a third of the footprint) was given as a range of 5.8 to 9.4.

*What core 1.14.0 offers, and what was tried.* `cheme process simulate` (DWSIM 9.0.5) has a Fenske-Underwood-Gilliland
shortcut column and a rigorous column with an NRTL package (core benchmarks it on ethanol-water bubble points only);
`cheme process stills` has batch columns (`still: column:`, a batch shortcut on Raoult's law or UNIFAC); `cheme process
phase` runs NRTL, Wilson or UNIFAC flashes on thermo with ChemSep's parameters (the `props` extra; methanol-water NRTL is
reported as sourced); `cheme process pinch` gives pinch targets from a recorded simulation run, on core's problem table
function. Tried on a scratch copy:

- DWSIM refuses the flowsheet as built: the columns' pump power is a second incoming energy stream
  (`cheme.process-sim-unmapped`), the crystal fines in the column feeds are a solid (`cheme.process-sim-solid`), and
  TNM, the nitro diol, tris, serinol and N-methyl tris are not in DWSIM's database;
- with those set aside (power moved, fines retained, the five solutes mapped to heavy amines and polyols as
  surrogates), the shortcut converges but puts the minimum reflux at 0.29 (C-301) and 0.26 (C-401): Underwood's
  equation at the feed's relative volatility, about half of what the methanol-water equilibrium curve allows, because
  the pinch is a tangent pinch near the top;
- the rigorous column does not converge once any non-volatile solute is in the feed (each surrogate tried alone,
  several specifications and stage counts); on methanol and water alone it converges. *What is missing in core:* a
  choice of DWSIM's column solving method or initial estimates in process/simulation.yaml, a way to declare a
  non-volatile solute, and the solutes themselves in the simulator's database;
- the batch column was not used: the flowsheet is a year-average continuous representation with four recycle tears
  through the columns, and the batch shortcut takes one relative volatility for the whole column, a bound that is not
  conservative for methanol-water (process-design skill).

*The model used: scripts/columns.py*, a balance script (ADR 0027 contract, checked by scripts/check_balance_scripts.py):
modified Raoult's law with an NRTL liquid on ChemSep's parameters as core's phase route builds it (thermo 0.6.1) and an
ideal-gas vapour at 101.325 kPa(a); an energy-balanced stage-to-stage calculation from the total condenser down (no
constant molar overflow), the optimal feed stage, the solutes as inert diluents in the bottoms' bubble point and as
sensible heat in the balance; the minimum reflux as the least reflux at which 400 stages reach the bottoms; the
columns' product compositions are the flowsheet's recoveries (D-009), unchanged.

| column | Rmin | R (1.25 x Rmin) | theoretical stages (feed stage) | reboiler kW | condenser kW | bottoms | first build (R 1.5) |
|---|---|---|---|---|---|---|---|
| C-301 | 0.618 | 0.773 | 14 (9) | 887 (3.51 kWh/kg) | 841 | 366.8 K | 1145 kW, 4.53 kWh/kg |
| C-401 | 0.648 | 0.810 | 13 (8) | 742 (2.94 kWh/kg) | 710 | 374.2 K | 983 kW, 3.89 kWh/kg |

The condenser includes the distillate's subcooling to 313 K (22 and 19 kW); C-401's reboiler is net of its feed/bottoms
exchanger (39 kW), which the stream table already held (S45 at 330 K) but the first build did not credit.

*Why 1.25 x Rmin* (ASSUMED): the stages fall steeply up to about 1.2 x Rmin and slowly after (C-301: 24 stages at 1.05,
19 at 1.1, 15 at 1.2, 14 at 1.25, 12 at 1.5; C-401: 19, 16, 13, 13, 11), while the reboiler rises by about 1.6 % per 0.05;
1.25 is the knee, the middle of the usual 1.2 to 1.3.

*Cross-check with DWSIM's rigorous column on the solute-free feeds* (a scratch copy, the script's stages, feed stage
and reflux, the bottoms flow as the second specification): the distillates come out at 0.98825 and 0.9576 mole fraction
methanol against the 0.98814 and 0.9552 required, so the stage counts hold with a margin; the condensers agree within
0.5 %, the reboilers are 4 to 5 % higher in DWSIM (927 against 883 kW and 810 against about 777 kW without the solutes
and the exchanger), a difference in the sensible and mixing terms of the two property implementations, taken as the
uncertainty of the reboiler duties.

*Steam* (D-010): 7.38 kWh per kg of tris (was 9.36), the range 6.96 (both columns at 1.05 x Rmin) to 7.91 (1.5 x Rmin,
which covers DWSIM's +5 %). The first build's low end of 5.8 assumed a reflux of 0.5, below the minimum: it is dropped.
Cooling water 7.0 kWh/kg (was 8.8). E-301 stays hand arithmetic (0.16 kWh/kg), now fed at the computed bubble point.

*Heat integration* (scripts/heat_integration.py, core's problem table `pinch_analysis`; `cheme process pinch` needs a
recorded simulation run, which this plant has not): stream data from the stream table (the condensers at 338 K with
their subcooling, E-101's condenser at 318 K, E-301's vapour and concentrate, the dryer's condenser; the column feeds to
their bubble points, the reboilers at the bottoms' temperature, E-101, E-301, the dissolver, the dryer; the reactors'
chilled-water duties and the crystallisers' brine left out), dTmin 10 K (ASSUMED, the steam approach of D-010). Minimum
hot utility 1565 kW, **6.20 kWh/kg** against 7.38 (-1.19 kWh/kg, -16 %), minimum cold utility 1474 kW; the pinch at
376.8/366.8 K, the C-301 reboiler. 6.20 at dTmin 5 K, 6.37 at 20 K. The saving is the column condensers (338 K) heating
E-101's evaporation (318 K), the column feeds up to about 328 K, the dryer and the dissolver. It is a target, not a
network, and not the base case: those matches cross blocks and batch steps whose timing has to be aligned (buffer
tanks or a tempered-water loop); only the feed/bottoms exchanger of C-401, already in the stream table, is in the base.
Beyond the target: a double-effect pair of columns (C-301 under pressure reboiling C-401) or MVR, and the cooling
crystallisation of D-008, which would remove most of the methanol circulated (10.2 kg per kg of product); not quantified.

*Reactor uncertainty.* The rate laws are calibrated to the patents' times, not measured (D-005, D-006); each now carries
an ASSUMED lognormal uncertainty of its pre-exponential factor, k within a factor of 3 either way at 95 % (Ea not
sampled: the reactors run isothermal). `cheme process reactor-uncertainty` (200 draws, seed 1):

| reactor | quantity | as declared | 5 % | median | 95 % |
|---|---|---|---|---|---|
| R-101 | nitromethane conversion | 1.000 | 0.998 | 1.000 | 1.000 |
| R-101 | TNM out, kmol/h | 2.314 | 2.158 | 2.313 | 2.369 |
| R-101 | nitro diol out, kmol/h | 0.072 | 0.017 | 0.072 | 0.227 |
| R-201 | TNM conversion | 0.9999 | 0.9931 | 0.9999 | 1.000 |
| R-201 | tris out, kmol/h | 2.305 | 2.283 | 2.301 | 2.309 |
| R-201 | N-methyl tris out, kmol/h | 0.0087 | 0.0037 | 0.0099 | 0.0262 |
| R-201 | formaldehyde left, kmol/h | 0.029 | 0.012 | 0.043 | 0.132 |

The spread that matters is the condensation's selectivity: at the 5th percentile 6.7 % less TNM (more nitro diol, which
becomes serinol), which takes the yield from 87 % to about 81 %, inside the LCA's 78 % sensitivity (D-012). The
hydrogenation is robust (tris within -1 to +0.2 %), but 53 of its 200 draws do not solve: with a faster excess
formaldehyde or methylation the batch draws up to 0.3 % more hydrogen than the fixed feed S14 supplies, so the R-201
spread is of the 147 draws that solve, and the hydrogen feed would follow the draw (the CAP specification does so for the
declared rates). The kLa and the heat bounds stay as in D-006 and D-011.

*Footprint* (D-012): steam now gives 1.74 kg CO2-eq per kg (was 2.21). The committed partial result 3.16 (was
3.64); the screening chain 6.54 with the nitromethane placeholder (was 7.01), 7.18 with nitromethane-1 foreground only
(a lower bound, was 7.65), **8.43 with nitromethane-1 chained** (was 8.90). Steam is 27 % of the placeholder chain and
21 % of the chained value (was 31.5 % and 25 %); the heat-integrated target would take the chain to 6.26 (-4 %).


## Core features used and limits

Core 1.14.0 at 067587f: semi-batch with dosing and thermal screening; hydrogen on demand with a kLa-limited uptake;
filters (solid_separation); imposed-yield and solubility-based crystallisers; the dryer; component separators; four
tears and five design specifications solved together; the batch recipe with vessel sizing and the jacket check; the LCA
with emission estimates, transport and carbon accounting.

- **L-1** No open kinetics for either step: the rate laws (D-005, D-006) are ASSUMED and calibrated to the patents'
  times; calorimetry with the hydrogen uptake would replace them.
- **L-2** No property package covers these liquors (methanol, water, tris, formaldehyde with its hemiformals and
  polyoxymethylene species): the formaldehyde is the monomer unit. The columns' duties come from an NRTL stage-to-stage
  simulation of the methanol-water part with the solutes as inert diluents (D-015); the columns' splits stay specified
  recoveries, and the evaporators' duties lumped heat capacities and latent heats. DWSIM's rigorous column, as core
  1.14.0 sets it up, does not converge with the non-volatile solutes in the feed (D-015).
- **L-3** The pump-around exchangers (70 m2) are represented through the recipe's `jacket.area` (core has no external
  exchanger on a batch vessel); the margin is 2.3 to 3 at the declared dosing (D-003).
- **L-4** No TD24 and no thermal data of TNM in solution: no Stoessel class; the energetic-group screen (not re-run at
  the pin) warns for every reactor that holds a nitro compound.
- **L-5** The crystallisers: the crude crop (80 %) and the refining (45 % per pass) are imposed yields (the refining's
  table check in scripts/solubility_check.py); the second crop rests on zero salting-out coefficients; no data for the
  solubility of tris in methanol below 15 C or in the liquor with the impurities; no particle size.
- **L-6** The residual nickel and aluminium, oxalate, endotoxin and the compendial assay are not modelled (D-014); the
  carbon and polish filtration are consumables.
- **L-7** The catalyst re-use is outside the flowsheet (a tear through a filter does not converge in core 1.14.0).
- **L-8** The nitromethane is not hydrogenated in the model (it is a non-reacting spectator in R-201); in practice the
  unconverted traces would be reduced to methylamine over the nickel.
- **L-9** No equipment list, P&IDs, layout, HAZOP or cost estimate yet; the vent and off-gas treatment is not modelled.
- **L-10** scripts/make_flowsheet.py is the scaffold of the first build; the review's changes (E-301, the loss splitters,
  the make-up, the chilled water) were made in process/flowsheet.yaml, which is the source.
