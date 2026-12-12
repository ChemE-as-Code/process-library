# Design decisions

DL-methionine by the hydantoin route, public candidate issue ChemE-as-Code/process-library#1441.
Concept stage: route and boundary, design basis, balanced BFD/PFD, thermal screen, preliminary
gate-to-gate LCI. One entry per decision: what was decided, why, what was rejected, what it
assumes. The numbers live in the YAML files (`process/*.yaml`, `lca/lca.yaml`) and
`scripts/balance.py`; this file keeps the reasons. Run of 2026-12-10 (cheme-as-code 1.14.0 at
core commit 067587f, the version the library's CI pins); revised the same day after an independent
review (R-101 loop, potassium level, heats, hazards, LCA).

**Clean-room build.** Everything here comes from open sources: patents read on Google Patents,
PubChem, producer press releases and the open `chemicals`/`thermo` packages. The encyclopedia
chapter the issue points to (Ullmann's, licensed) was not read and nothing in this folder is
taken from it. Facts are restated in our own words; no table, figure or text is copied.

## Source register

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | Degussa AG, US 5,770,769 A (1998) "Process for the preparation of D,L-methionine or the salt thereof", https://patents.google.com/patent/US5770769A/en | description; Examples 1-7 | full text to the examples (Google Patents) | hydantoin step: 80-130 C, up to 20 bar, HCN/MMP 1.005-1.05, NH3/MMP 1.2-6 (preferably 2-4), NH3/CO2 1.6-1.8 preferred, yields 99.7-99.9 % (Ex. 1-4: 90 C/14 bar and 115 C/16 bar; Ex. 1 liquor 9.6 wt% NH3, 15.2 wt% CO2); saponification 160-180 C, 7-9 bar, K+ 100-200 g/l, K+/(hydantoin + methionine) 1.5-2, 10-20 min, yield 99-100 % (Ex. 6, zirconium internals; Ex. 5 without: 94.5 %); NH3, CO2 and water stripped and returned to the hydantoin step; liberation with CO2 at 2-3 bar and 25 C, quantitative (Ex. 7: 66.5 kg/h crystallised from 83.6 kg/h methioninate with 39.77 kg/h methionine recycled); defoamer 3000-5000 ppm |
| SRC-2 | Deutsche Gold- und Silber-Scheideanstalt, US 4,069,251 A (1978) "Continuous process for the manufacture of methionine", https://patents.google.com/patent/US4069251A/en | description; Examples 1-5 | full text (Google Patents) | hydrolysis with a recycled potassium carbonate/bicarbonate liquor at 120-220 C; CO2 precipitation to pH 7.2-7.5; 1-2 % of the mother liquor purged per run; Ex. 1: 100 g wash water on 73 g methionine, 0.5 % KHCO3 in the product, filtrate concentrated by evaporating 130 g water per 73 g methionine; Ex. 5 (continuous): 41 kg/h hydantoin, 155-180 C, 70-100 kg/h stripping steam, 34.8 kg/h methionine (yield 99.1 %) |
| SRC-3 | Novus International, US 5,352,837 A (1994) "Process for the preparation of 3-(methylthio)propanal", https://patents.google.com/patent/US5352837A/en | description; Example 1 | first 100 000 characters (Google Patents) | 30-70 C (preferably 40-45 C), 1-2 atm; MeSH/acrolein 0.95-1.2 (preferably 1.00-1.02); pyridinium acetate 0.2-1.0 wt%; Ex. 1 MMP yield 94.35 mol% on acrolein; vent to an incinerator; heat removed by cooling water |
| SRC-4 | Degussa GmbH, US 7,119,233 B2 (2006) "Method for preparing 3-(methylthio)propanal", https://patents.google.com/patent/US7119233B2/en | description; examples | full text (Google Patents) | 30-50 C preferred; MeSH excess 0.05-0.2 %; batch acrolein conversion 98 to >99 %, MMP yield 95 to >96 %, distillation residue 0.15-0.19 %; continuous loop reactor |
| SRC-5 | Evonik, US 10,800,736 B2 (2020) "Process for preparing methionine", https://patents.google.com/patent/US10800736B2/en | description, Example 1 | description and examples (Google Patents) | formate forms from HCN residues and inactivates the potassium; process solution of the hydrolysis circuit 10-16 wt% alkali metal in the form of its salts, 0.7-1.1 wt% formate; a typical purge 2-6 wt% methionine, 4-8 wt% methionylmethionine, 6-14 wt% alkali metal in the form of its salts, 1-1.7 wt% formate; the purge is exchanged with fresh KOH |
| SRC-6 | Evonik, EP 3 339 289 A1 (2018, withdrawn) "Process for the preparation of methionine", https://patents.google.com/patent/EP3339289A1/en | description | partly read | background only (HCN with NH3 to MMP cyanohydrin; KOH saponification at 180 C in a lab example); no number used |
| SRC-7 | Novus International, US 6,458,997 B2 (2002) "Continuous hydrolysis process for the preparation of 2-hydroxy-4-methylthiobutanoic acid", https://patents.google.com/patent/US6458997B2/en | claims | claims as summarised by a search result, full text not read | MHA variant only (D-015): sulfuric acid 0.6-1.5 (preferably 0.9-1.2) mol per mol nitrile |
| SRC-8 | Evonik press releases on the Singapore methionine complexes (2014, 2019), e.g. https://corporate.evonik.com/en/investor-relations/evonik-commissions-second-complex-for-metamino-production-in-singapore-113902.html | text | as reported by search results | capacity basis: 150 000 t/a per complex (D-002); world-scale plants in Antwerp, Wesseling, Mobile and Singapore |
| SRC-9 | PubChem (NCBI), PUG REST | CIDs 7847, 878, 18635, 567982, 876, 516893, 2735122, 11430 | queried 2026-12-10 | formulas, InChIKeys, ChEBI ids; the hydantoin's CAS is 13253-44-6 (PubChem CID 567982) |
| SRC-10 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Bell et al.), through `cheme chemistry thermo` and their Python API | ideal-gas formation enthalpies (API TDB, CRC, ATcT), normal boiling points, liquid heat capacities, heats of vaporisation | used | materials.yaml data; heats of reaction of MMPF and ADIM; script latent heats |
| SRC-12 | PubChem compound records (GHS classification as aggregated from ECHA C&L notifications; Reactivity Profile; Solubility) | CIDs 7847 (acrolein), 878 (methanethiol), 768 (HCN), 18635 (MMP), 876 (DL-methionine), 516893 (KHCO3) | queried 2026-12-10 | D-016 hazards; methionine solubility 32.7 mg/mL at 25 C and 4.8 g/100 mL at 20 C (D-007) |
| SRC-13 | Wikipedia, "Potassium bicarbonate" | infobox | read 2026-12-10 | solubility of KHCO3 in water 22.4 g/100 mL at 20 C (D-007) |
| SRC-14 | Wagman, D. D. et al. (1982) The NBS tables of chemical thermodynamic properties, J. Phys. Chem. Ref. Data 11, Suppl. 2 (US government work) | aqueous ions and molecules at 298.15 K | values as reproduced from the tables, not re-read in the original in this run (I-03): K+ -252.38, OH- -229.99, HCO3- -691.99, HCOO- -425.55, CO2(ao) -413.80, NH3(ao) -80.29, HCN(ao) +107.1, H2O(l) -285.83 kJ/mol | heats of KOHC and FORM, part of CRYS (D-012) |
| SRC-11 | Ullmann's Encyclopedia, "Amino Acids, 1. Production", doi:10.1002/14356007.a02_057.pub3 | - | **not read** (licensed; clean-room build) | the issue's pointer only |

Not used: the review by Willke (2014, Appl. Microbiol. Biotechnol. 98, 9893-9914), whose open
author version could not be fetched (a bot check); US 3,923,826 A, seen only as a search
summary.

## D-001 Route and boundary (2026-12-10)
Decision: the hydantoin route as the issue names it, the one route that avoids a stoichiometric
salt co-product: acrolein + methyl mercaptan to MMP; MMP + HCN + NH3 + CO2 to the hydantoin;
saponification in a recycled potassium carbonate liquor with NH3 and CO2 stripped back to the
hydantoin step; CO2 liberation and crystallisation of the methionine, centrifuges, drying; the
mother liquor concentrated and recycled with a purge (SRC-1, SRC-2). Boundary: acrolein, methyl
mercaptan, HCN, ammonia, KOH lye, CO2 and wash water in; methionine, off-gas, residue, purge,
condensate, CO2 vent and dryer exhaust out. Acrolein, mercaptan and HCN production are outside
(D-003).
Rejected: the Strecker route with sodium salts (a stoichiometric sodium sulfate co-product); the
MHA route as the main case (a variant, D-015); fermentative and chemo-enzymatic L-methionine
(another product, no open plant data read).

## D-002 Capacity and product (2026-12-10)
Decision: 150 kt/a of dried methionine at 8000 h/a (18 750 kg/h), the size Evonik gives for each
of its Singapore complexes (SRC-8, as reported by search results; the release itself not read);
ASSUMED as a basis, not a client figure. Product 99.53 wt% methionine with 0.47 wt% potassium
salts (KHCO3 and formate) in the model; feed-grade DL-methionine is sold at 99 % or more (SRC-2
Ex. 2 gives 99.4 %, Ex. 1 0.5 % KHCO3).

## D-003 Boundary feeds (2026-12-10)
Decision: acrolein, methyl mercaptan and HCN enter as pure liquids. ASSUMED purities; commercial
acrolein carries water, acetaldehyde and an inhibitor; SRC-3 also describes taking crude
acrolein gas straight from the propylene oxidation, which an integrated site would do. The
library now makes acrolein (acrolein-1, commercial grade, linked at its acrolein content) and
methyl mercaptan (methanethiol-1), linked in the Atlas build (D-014). Since 2026-12-12 HCN has a
library producer too, hydrogen-cyanide-1 (Andrussow, 99.5 wt% liquid HCN, sized for this
plant's 3.45 t/h), linked at its HCN content (D-014). The KOH make-up is counted as KOH (S30) with the water of its 50 wt% lye as a
second feed (S30W), so that the LCI links it per kg of KOH.

## D-004 MMP synthesis (2026-12-10)
Decision: R-101 is a loop reactor: the fresh acrolein and mercaptan are dosed separately into a
circulating MMP stream, 10 kg circulated per kg drawn (X101; ASSUMED inside the reaction-medium
to feed ratio of 1-20 of SRC-4; its continuous example runs at 1:5), at 40 C and 200 kPa(a).
M101 is a modelling mixer for the two feed points, not a premix vessel: acrolein and mercaptan
are never mixed without the MMP medium (D-013). R-101 is a conversion step: acrolein conversion
0.995 per pass and 0.98 mol MMP per mol converted (99.9 % overall with the circulation), the 2 %
loss lumped as acrolein dimer (heavy ends). ASSUMED between SRC-4 (>99 % conversion, >96 % yield)
and SRC-3 (94.35 mol%). The mercaptan feed is set so that 0.2 % of it above the MMP formed leaves
with the off-gas (design specification mesh-ratio; SRC-4 wants a 0.05-0.2 % excess), about 0.981
mol per mol of acrolein fed, because the acrolein that dimerises takes no mercaptan. V-101 strips
the unreacted acrolein and the mercaptan excess to thermal oxidation (SRC-3 vents to an
incinerator); C-101 (vacuum, reflux 0.5, ASSUMED) takes 99.5 % of the MMP overhead. The residue
(1.1 % of the product mass) is larger than SRC-4's 0.15-0.19 %: our heavy-ends lump also holds
the losses SRC-3 sees as lower yield. The catalyst make-up is a cutoff. The pressure is absolute:
SRC-3 states 1-2 atm without saying gauge or absolute.

## D-005 Hydantoin synthesis (2026-12-10)
Decision: R-201 at 115 C and 1.6 MPa(a) (SRC-1 Ex. 3, 4; the patent's bar taken as absolute,
ASSUMED), 99.8 % of the MMP to the hydantoin (SRC-1 Ex. 1, 4), HCN/MMP 1.005 and NH3/MMP 3.0
(design specifications; SRC-1 ranges). The NH3/CO2 liquor arrives with 12.4 wt% NH3 and 17.8 wt%
CO2 at NH3/CO2 1.79 mol/mol (SRC-1 Ex. 1: 9.6 and 15.2 wt%; preferred 1.6-1.8). The unconverted
MMP is stripped with the NH3 and returns. The excess HCN goes on to the saponification (D-006).

## D-006 Saponification, stripping and the potassium loop (2026-12-10)
Decision: R-301 at 165 C and 0.8 MPa(a) (SRC-1 Ex. 6, read as absolute) converts 99.5 % of the
hydantoin per pass (ASSUMED in SRC-1's 99.0-100 %); the rest returns with the liquor. The
potassium carbonate and bicarbonate of the hot liquor are lumped as KHCO3 (one component per
potassium): SAP is hydantoin + KHCO3 + H2O -> potassium methioninate + NH3 + 2 CO2 and CRYS
returns the KHCO3, so the pair gives the net hydantoin + 2 H2O -> methionine + NH3 + CO2. This
keeps the element and potassium balances exact but overstates the salt mass of the liquor against
a carbonate-rich real one. The HCN excess hydrolyses to potassium formate (SRC-5), which only the
purge removes; the KOH make-up replaces what the purge and the product carry out.
Potassium level (review 2026-12-10): the design specification holds 2.8 mol potassium carrier
per mol hydantoin, so K+/(hydantoin + methionine) is 2.0 at the inlet (SRC-1: up to 10,
preferably 1.3-5, particularly 1.5-2), and EV-401 evaporates 21 % of the liquor's water. The
saponification liquor then holds 8.05 wt% potassium (about 93 g/l at an ASSUMED 1.15 kg/l; SRC-1
Ex. 6's outlet 96.5 g/l), the recycled liquor S51 12.2 wt% (about 153 g/l at 1.25 kg/l; SRC-1 Ex.
6's mother liquor 140 g/l, SRC-1's preferred 140-160 g/l, SRC-5's process solution 10-16 wt%).
The first version ran at 7.1 wt% (about 80 g/l), which inflated the stripper's water.
T-301 strips 99 % of the NH3, all free CO2 and MMP and 32 % of the water (ASSUMED); V-302
condenses and absorbs them at 102 C and 450 kPa(a), leaving 36 % of the CO2 as gas (ASSUMED):
about one CO2 per methionine, the gas R-401 needs. E-301 preheats the feed against the stripper
bottoms (15 K approach, ASSUMED).
Check: the stripper's MP steam, 27.7 MW or about 2.72 kg per kg methionine at 1.95 MJ/kg,
lies inside SRC-2 Ex. 5's 70-100 kg/h live steam for 34.8 kg/h methionine (2.0-2.9 kg/kg).

## D-007 Crystallisation, centrifuges, purge and evaporation (2026-12-10)
Decision: R-401 liberates all the methioninate with CO2 at 35 C and 300 kPa(a) (SRC-1 Ex. 7 at
25 C and 2-3 bar, gauge or absolute not stated; 35 C taken so that cooling water serves, inside
SRC-1's 20-35 C); a CO2 make-up holds 5 % CO2 above the methioninate, vented (ASSUMED; in
practice recompressed). F-401 sends 62.5 % of the methionine to the cake, SRC-1 Ex. 7's share
(the rest returns dissolved, as there), with about 8 wt% moisture after a wash of 1.37 kg per kg
(SRC-2 Ex. 1); 0.22 % of the dissolved salts stay in the cake (ASSUMED) for 0.47 wt% salts in
the product (SRC-2 Ex. 1: 0.5 % KHCO3). X401 purges 2 % of the filtrate (SRC-2: 1-2 %); EV-401
(two effects, ASSUMED) evaporates 21 % of the remaining water (1.09 kg per kg product; SRC-2 Ex.
1 evaporates 1.78 kg/kg in a batch run).
Check against SRC-5: the purge carries 10.5 wt% potassium (6-14 wt% alkali metal in the form of
its salts), 1.20 wt% formate (1-1.7) and 7.5 wt% methionine (2-6, above: the model has no
methionylmethionine, which SRC-5 puts at 4-8 wt% and which would hold part of it). The recycled
liquor S51 holds 1.39 wt% formate, above SRC-5's 0.7-1.1 wt% for the circuit (the saponification
feed S31 holds 0.90 wt%, inside): the 2 % purge at an HCN excess of 0.5 % lets the formate rise
higher than SRC-5's plant, an open point (I-02). Neither the dipeptide nor its hydrolysis in the
loop is modelled. The purge's methionine (1.2 % of the product) and potassium are not recovered;
SRC-2 and SRC-5 describe recoveries (I-04).
Solubility check (review 2026-12-10): the slurry S43 holds about 49 g KHCO3 and the filtrate S47
11.3 g dissolved methionine per 100 g water. Pure-water solubilities are lower: KHCO3 22.4 g per
100 mL at 20 C (SRC-13), methionine 3.3 g per 100 mL at 25 C and 4.8 g at 20 C (SRC-12). The
patent liquors are as rich: SRC-1 Ex. 6's mother liquor holds 140 g potassium and 120 g
methionine per litre (about 360 g/l as KHCO3), and Ex. 7 leaves about 6.6 g methionine per 100 g
water after crystallisation at 25 C. So the real liquor keeps much of its potassium as carbonate
and salts the methionine in; our KHCO3 lump cannot show this. Whether KHCO3 co-crystallises at
35 C, and the methionine left in the liquor, need solubility data of the mixed liquor (I-10); the
cake share stays at SRC-1 Ex. 7's.

## D-008 Drying (2026-12-10)
Decision: a steam-heated fluid-bed dryer evaporates the cake's water (and its trace of NH3) at a
dryer efficiency of 0.65 (ASSUMED); product cooled to 40 C. Dust in the exhaust is not
estimated.

## D-009 Tears and design specifications (2026-12-10)
Decision: three tears, S3R (MMP circulation), S24 (NH3/CO2 liquor) and S51 (potassium liquor),
and eight design specifications (product rate, mercaptan excess, HCN, NH3, KOH, lye water, CO2
excess, wash) solved together by `cheme process propagate --fill` (Broyden, 3 iterations,
residual about 1e-9 kg/h). Every flow and composition but the given feed compositions is
calculated by core.

## D-010 Overall balance (2026-12-10)
Result: 44 236 kg/h in and out (difference 0.2 kg/h); C, H, N, O, S and K close to 1e-4 relative
(`cheme assess lca --balance`). Per kg product: acrolein 0.388 kg (stoichiometric 0.376; molar yield on acrolein 96.3 %), methyl mercaptan 0.327 (98.1 %), HCN 0.184 (98.1 %), NH3 2.7 g, KOH 0.027 kg (as KOH, with
as much lye water), CO2 0.034 kg, wash water 1.37 kg; purge 0.160 kg, condensate 1.089 kg, off-gas
0.8 g (80 mol% methyl mercaptan), residue 0.011 kg, CO2 vent 0.015 kg, dryer water 0.083 kg.

## D-011 Utilities (2026-12-10)
Decision: cooling water 25/35 C, LP steam 450 kPa(a), MP steam 1500 kPa(a), electric drives;
ASSUMED levels. Per kg product: LP steam 0.925 kWh, MP steam 1.853 kWh (together 10.0 GJ/t),
cooling water 2.83 kWh removed, power 0.036 kWh. The steam figure is not validated: no
independent open plant figure for the steam per tonne of methionine was found; the only open
check is the stripper's (D-006: 2.72 kg/kg against SRC-2 Ex. 5's 2.0-2.9 kg/kg of live steam).

## D-012 Energy model (2026-12-10)
Decision: no property package of core covers the potassium liquors, MMP or the hydantoin
(`cheme process energy`: not evaluable), so: (a) the four reactors' duties are core's conversion
duties from the reactions' heats and constant liquid heat capacities (thermo 0.6.1 at 298 K;
hydantoin and methioninate ASSUMED equal to methionine); (b) the mixer temperatures, the
interchanger and the duties of C-101, T-301, V-302, EV-401, DR-501 and the drives come from
`scripts/balance.py` on the same heat capacities (ADR 0027 contract; the library's
`check_balance_scripts.py` passes).
Heats of reaction (review 2026-12-10, replacing the first version's zeros):
- MMPF -65.7 and ADIM -110.65 MJ/kmol from gas-phase formation enthalpies (SRC-10);
- HYDF -60 MJ/kmol ASSUMED (the cyanohydrin formation, -57.0 MJ/kmol from SRC-10's gas-phase
  values, rounded; the ring closure counted as thermoneutral);
- KOHC -48.2 MJ/kmol and FORM -48.9 MJ/kmol calculated from NBS aqueous formation enthalpies
  (SRC-14) with the CO2 dissolved, the basis of the liquor (from CO2 gas: -68.5 and -28.6);
- CRYS -70 MJ/kmol ASSUMED in a -60 to -80 bound: CO2(g) + H2O -> H+ + HCO3- -12.6 MJ/kmol
  (SRC-14), amino-group protonation about -45 MJ/kmol and crystallisation about -15 to -20 MJ/kmol
  (both ASSUMED typical values); each 10 MJ/kmol moves R-401's cooling by 0.35 MW;
- SAP +35 MJ/kmol ASSUMED in a +30 to +40 bound with the NH3 and CO2 dissolved (no open formation
  enthalpy of the hydantoin or the methioninate); each 5 MJ/kmol moves R-301's MP steam by 0.18 MW.
The NH3 and CO2 desorption and absorption heats in T-301 and V-302 are ASSUMED round figures (30
and 65 MJ/kmol, I-03). Evaporator steam economy 1.6 (two effects at 0.8 per effect, as
propylene-glycol-1 D-005 after the EU FDM BREF). Drives: pumps from V dP at efficiency 0.65 times
1.25, solids handling 30 kWh/t (ASSUMED). Heat integration beyond E-301 (e.g. the V-302 heat at
102 C, vapour recompression on the evaporator) is not studied. Accuracy not stated; the steam is
not validated (D-011).

Duty table (design case, kW; the flowsheet's energy streams):

| stream | equipment | duty | from |
|---|---|---|---|
| Q1 | R-101 cooling (cooling water) | 2217.1 | core, conversion duty |
| Q2 | C-101 reboiler (LP steam) | 2717.9 | scripts/balance.py |
| Q3 | C-101 condenser (cooling water) | 2711.3 | scripts/balance.py |
| Q4 | R-201 cooling (cooling water) | 1260.7 | core, conversion duty |
| QX | E-301 interchanger | 7976.8 | scripts/balance.py |
| Q5 | R-301 heating (MP steam) | 7093.3 | core, conversion duty |
| Q6 | T-301 reboiler (MP steam) | 27654.8 | scripts/balance.py |
| Q7 | V-302 condenser-absorber (cooling water) | 30798.9 | scripts/balance.py |
| Q8 | R-401 cooling (cooling water) | 7255.5 | core, conversion duty |
| Q9 | EV-401 steam (LP steam) | 12907.9 | scripts/balance.py |
| Q10 | EV-401 condenser (cooling water) | 8720.4 | scripts/balance.py |
| Q11 | DR-501 dryer (LP steam) | 1723.0 | scripts/balance.py |
| P1 | pumps (power) | 109.2 | scripts/balance.py |
| P2 | centrifuges, agitators, dryer fans (power) | 562.5 | scripts/balance.py |

## D-013 Thermal screen (2026-12-10, revised after review)
`cheme process reactor-hazards` and a hand screen on the same heat capacities (screening values
only, no calorimetry):
- R-101 (MMP): screened at the loop feed point, 310.9 K, the circulating MMP with the fresh
  acrolein and mercaptan (D-004). All of the mercaptan-limited MMP formation at once raises the
  content 37.3 K (all the acrolein to dimer instead: 31.5 K): MTSR 348.1 K against an MTT of
  391.2 K, the bubble point of the loop content at 250 kPa(a) (core, `mtt_from: bubble-point`).
  Core does not give dT_ad itself (no ideal-gas data for MMP), so the rise is the hand value
  (heat of MMPF times the mercaptan in the feed point over the content's heat capacity flow,
  229 MJ/(K h)). The margin rests on the circulation: undiluted, the same feed would rise 552 K
  (the first version's case, M101 as a premix). So loss of circulation or of cooling must stop
  both feeds, and the acrolein must never meet base or amine without the MMP medium (D-016).
  No TD24, so no criticality class (I-05).
- R-201 (hydantoin): core cannot screen it (no ideal-gas data for MMP). By hand: 7.6 GJ/h of
  ASSUMED reaction heat over 239 MJ/(K h) gives 31.9 K, MTSR 399.8 K from 368.0 K; the MTT
  under 1.6 MPa(a) (the NH3/CO2 liquor's bubble point) is not known. A placeholder (I-03, I-05).
- R-301 and R-401: not screened (endothermic saponification, mild CO2 uptake at 35 C).
safety/README.md carries the same R-101 entry.

## D-014 Preliminary LCI (2026-12-10)
Decision: `lca/lca.yaml` with functional unit 1 kg methionine (product METP), design case,
`boundary: gate-to-gate`: every foreground exchange from the flowsheet, every background
`missing:` in this study. `lca/mappings.yaml` links, in the Atlas build, the ammonia to
ammonia-1, the KOH to the shared potassium-hydroxide entry (counted as 100 % KOH, D-003), the CO2
to the shared carbon-dioxide-liquid entry (atlas: false: merchant liquid CO2, not the library's
dense captured CO2), the wash and lye water to deionised water and both steams as heat from
steam; power, cooling water and the condensate link through their registry slugs. Since
2026-12-12 the acrolein links to acrolein-1's product at its acrolein content (`content:
{component: ACR, fraction: 0.971145}`, ADR 0043: this feed counts pure acrolein, so the build
takes 1.0297 kg of commercial acrolein per kg) and the methyl mercaptan to methanethiol-1's
product (taken as pure); dataset version 0.2.0 for these two links. Since 2026-12-12 too the
HCN links to hydrogen-cyanide-1's product at its HCN content (`content: {component: HCN,
fraction: 0.995}`, ADR 0043: this feed counts pure HCN, so the build takes 1.005 kg of 99.5 wt%
liquid HCN per kg); dataset version 0.3.0 for this link. hydrogen-cyanide-1 is the Andrussow
section of sodium-cyanide-1 as a plant of its own; acrylonitrile-1's HCN co-product is not
linked, because its allocation leaves the HCN burden-free. Gaps: the treatments of the off-gas,
residue and purge. The vent CO2 is fossil (merchant CO2 make-up,
ASSUMED). The eleven components of the vent and exhaust template that are 0 kg there stay elementary
(0 kg gaps; methioninate, which has no CAS, `missing`): marking them `free` makes the library's
LCI build fail until the shared lci/mappings.yaml curates a pass_through decision for them (a
separate, shared change, I-09).
process.yaml keeps `lca.source: none`: the generated total holds only the vent CO2 and is not a
footprint. Cut off: MMP catalyst, defoamer (0.4 % of the product), CO2 compression. Excluded
emissions: fugitive leaks, storage, dryer dust. No construction inventory.

## D-015 MHA variant (2026-12-10, not modelled)
The methionine hydroxy analogue route shares the MMP step: MMP + HCN -> 2-hydroxy-4-(methylthio)
butanenitrile (-57.0 MJ/kmol, gas-phase values of SRC-10), hydrolysed with sulfuric acid (SRC-7:
0.6-1.5 mol per mol nitrile) to 2-hydroxy-4-(methylthio)butanoic acid; with ammonia
neutralisation the net is nitrile + 2 H2O + 0.5 H2SO4 -> MHA + 0.5 (NH4)2SO4, about 0.44 kg
ammonium sulfate per kg MHA, the stoichiometric salt co-product the hydantoin route avoids. It
needs its own flowsheet (acid hydrolysis, extraction or salt separation, the sulfate's fate) and
would be a separate process folder or a second case; not built here (I-07).

## D-016 Hazardous substances (2026-12-10)
GHS classes as PubChem aggregates them from ECHA C&L notifications (SRC-12), the main ones:
- Acrolein (S1, R-101): highly flammable liquid (H225), fatal if swallowed or inhaled (H300,
  H330). It polymerises exothermically with traces of acids, bases, amines and pyridines (PubChem
  reactivity profile), so the amine catalyst of R-101 is used as its salt with an organic acid
  (SRC-3: pyridinium acetate; acids inhibit the polymerisation) and the acrolein is dosed only
  into the circulating MMP (D-004, D-013); inhibited storage outside the boundary.
- Methyl mercaptan (S2, R-101): extremely flammable gas (H220), toxic if inhaled (H331); boils at
  6 C (279.15 K), so it is handled as a liquid under pressure.
- Hydrogen cyanide (S10, R-201): extremely flammable liquid (H224), fatal if swallowed, in contact
  with skin or inhaled (H300, H310, H330); it may polymerise explosively with traces of alkali
  or at 50-60 C (PubChem reactivity profile). It is dosed straight into the ammoniacal hydantoin
  liquor at M201, where it reacts with the MMP; the liquid HCN line and its storage must stay
  stabilised and apart from ammonia.
- The MMP off-gas S5 (0.8 g/kg, about 80 mol% methyl mercaptan with acrolein) is a toxic,
  flammable feed to the thermal oxidiser, which needs SO2 scrubbing.
- MMP itself is flammable (H226) and harmful (SRC-12); NH3 and CO2 at 1.6 MPa(a) in R-201 and
  T-301/V-302 add toxic and pressure hazards.
Containment, gas detection and the HAZOP are basic-engineering work (I-05).

## ASSUMED values (summary)
1. Capacity 150 kt/a, 8000 h/a (D-002). 2. Feed purities (D-003). 3. MMP conversion 0.995,
selectivity 0.98, dimer lump (D-004). 4. Mercaptan excess 0.2 % on the MMP formed (at the top
of the source range). 5. Loop circulation 10 kg/kg. 6. V-101 split. 7. C-101 split and reflux
0.5. 8. NH3/MMP 3.0. 9. Saponification conversion 0.995. 10. KHCO3 lumping. 11. Formate fate.
12. K ratio 2.8. 13. T-301 splits. 14. V-302 CO2 split and 102 C. 15. E-301 approach 15 K.
16. Crystallisation at 35 C. 17. CO2 excess 5 %. 18. Cake water and salt shares. 19. Purge 2 %
(top of the source range). 20. Evaporator share 21 % and two effects. 21. Dryer split and
efficiency 0.65. 22. Liquid heat capacities of the hydantoin and the methioninate. 23. HYDF heat
-60 MJ/kmol. 24. SAP +35 and CRYS -70 MJ/kmol. 25. NH3/CO2 desorption heats. 26. Evaporator
economy 1.6. 27. Pump and solids power. 28. Utility levels. 29. Temperatures and pressures not
named from SRC-1 or SRC-3, and the patents' pressures read as absolute. 30. Vent CO2 origin
fossil. 31. Cutoff amounts (catalyst, defoamer, compression). 32. Service life 25 a. 33.
Liquor densities 1.15 and 1.25 kg/l for the g/l comparisons.

## Open items
- I-01 Product specification and capacity: owner input (D-002).
- I-02 Methionylmethionine and the other by-products of the loop (SRC-5: 4-8 wt% in the purge)
  and their hydrolysis; the purge share then follows from a by-product balance, not the 2 %
  taken; the recycled formate (1.39 wt%) above SRC-5's 0.7-1.1 wt%.
- I-03 Heats of the hydantoin formation, the saponification and the CO2 liberation, and the
  NH3/CO2 desorption heats: calorimetric or open thermochemical data (D-012); the NBS values used
  (SRC-14) to be checked against the tables' text.
- I-04 Purge recovery (methionine and potassium, SRC-2, SRC-5) and its treatment route.
- I-05 Reaction-hazard study of R-101 (MMP) and R-201 (HCN, pressure): calorimetry, TD24, the
  MTT of R-201, feed trips on loss of circulation or cooling; HCN and mercaptan containment and
  detection (HAZOP at basic engineering, D-016).
- I-06 Fugitive emissions need P&ID component counts.
- I-07 MHA variant as its own process or case (D-015).
- I-08 Heat integration: the V-302 heat (31 MW at 102 C) and the evaporator (vapour
  recompression) are candidates; the steam figure (10.0 GJ/t) is without them and not validated.
- I-09 Library: a treatment entry for a sulfur-bearing vent and for a salt-rich organic liquor.
  (The acrolein, methyl mercaptan and HCN producers exist since 2026-12-12: acrolein-1,
  methanethiol-1 and hydrogen-cyanide-1, linked, D-014.)
- I-10 Solubility of KHCO3/K2CO3 and of methionine in the mixed liquor at 35 C: whether KHCO3
  co-crystallises and how much methionine stays dissolved (D-007).
