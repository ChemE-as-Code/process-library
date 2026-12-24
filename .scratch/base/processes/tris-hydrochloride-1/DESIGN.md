# Design decisions: tris-hydrochloride-1

Tris hydrochloride (tromethamine hydrochloride) made from purchased tris base and hydrochloric acid, a
batch plant at the concept stage (issue
[#1404](https://github.com/ChemE-as-Code/process-library/issues/1404)). Every value the files carry is
given with its source or marked ASSUMED; the numbers live in the YAML files, this file keeps the
decisions and the reasons. Maturity `concept`, validation `unreviewed`.

Tools: cheme-as-code core 1.15.0 at commit 62510eceaaff5962f8890e5f7daca8c0dc36a9ed (release 1.15.0, 2026-12-10), run
as `uvx --from git+https://github.com/ChemE-as-Code/core.git@62510eceaaff5962f8890e5f7daca8c0dc36a9ed cheme ...`; every
number below was reproduced with this pin (built at 1.14.0, commit 067587fa; the outputs are identical at 1.15.0). The column and heat-integration scripts (D-011) need the `props` extra
(thermo), as the library's balance-script check installs it: `uvx --from "cheme-as-code[props] @
git+https://github.com/ChemE-as-Code/core.git@62510eceaaff5962f8890e5f7daca8c0dc36a9ed" cheme run scripts/columns.py`.

Revised after the independent review of 2026-12-10: the brief's 95 % ethanol recovery with make-up and losses (D-006),
the neutralisation heat and the salt's solubility corrected (D-004, D-005), the yield 99.2 % (D-004; 99.4 % after the column's revision, D-011), and the LCA's gaps
filled or estimated with tris-1's own factors kept in the chain (D-009).

Revised again on 2026-12-10 (simulated distillation): the column C-101 is simulated stage by stage on an NRTL
vapour-liquid equilibrium (scripts/columns.py). The first build's distillate (0.949 mole fraction ethanol) lay beyond
the ethanol-water azeotrope, which no simple column reaches; it is now 0.84 (about 93 wt%), at 1.25 times the minimum
reflux, and the LP steam rises from 3.37 to 4.75 kWh per kg; a pinch analysis gives a heat-integrated target of 4.23
kWh/kg (D-011).

## Source register

| id | source | what it gives | read |
|---|---|---|---|
| SRC-1 | Issue #1404, the desk-research dossier of 8 Dec 2026 and the brief decisions of 9 Dec (an issue comment that restates a licensed handbook chapter is not used) | the salt step is "ASSUMED, no primary source"; neutralisation heat -29.8 kJ/mol (NBS SRM 724, Kilday and Prosen, NBS report 10621, quoted, not opened); the salt's solubility in water 561 g/L at 20 C (Merck via PubChem, quoted; per litre of water 0.56 kg/kg, per litre of solution about 0.88 kg/kg); the brief's 95 % solvent recovery; the USP-NF proposed monograph's impurity tests (residual TN, nitromethane, methanol, ethanol, polyoxymethylene dimethyl ethers) which point at ethanol in the finishing | 2026-12-10 |
| SRC-2 | Lodeiro, Turner, Achterberg, Gregson, Reid, Clegg (2021), J. Chem. Eng. Data 66:437-455, doi:10.1021/acs.jced.0c00744 (accepted manuscript, NSF PAR 10280688) | solid-liquid equilibria of tris and of tris in aqueous tris hydrochloride, NaCl and tris sulfate solutions, 5 to 45 C; independent tris solubility in water (278.2 K 3.628 to 318.2 K 8.663 mol/kg); the thermodynamic pKa of TrisH+ 8.07 at 25 C (quoted from Bates and Hetzer). It reports no solubility of solid tris hydrochloride | opened 2026-12-10 |
| SRC-3 | thermo 0.6.1 and chemicals 1.5.2 (C. Bell and contributors, MIT), package values (library ADR 0037) | liquid molar volume, heat capacity and latent heat of water and ethanol, each with its method (process/materials.yaml); underlying works not read here | 2026-12-10 |
| SRC-4 | cheme chemistry speciation (core, `acid_base.yml`, Davies, refused above I = 0.5 mol/kg) | end point pH of the 1:1 salt 4.64 at 0.1 mol/kg and 4.43 at 0.3 mol/kg, pK' 8.08; the demand 1 mol of HCl per mol of tris | run 2026-12-10 |
| SRC-5 | Supplier product pages (a supplier's tris hydrochloride page, found by web search): water solubility 0.667 g/mL (0.67 to 0.9 kg/kg by the same two readings), melting point about 150 to 152 C, loss on drying at 110 C of at most 0.2 %, as listed | order of the salt's solubility, the drying limit; no process information | read as search snippets 2026-12-10, facts only |
| SRC-6 | UN Statistics Division, correspondence HS 2022 to CPC Ver. 2.1 (as listed on worldoftaxonomy.com) | HS 2922.19 (amino-alcohols and their salts) maps to CPC 34150 | read 2026-12-10 |

Searched without success (2026-12-10): a patent, paper or handbook describing the preparation and
crystallisation of tris hydrochloride (Google Patents and web searches in English and Chinese return the
base's processes, tromethamine as a counter-ion of other drugs and supplier pages); the solubility of the
salt versus temperature or in ethanol or water-ethanol mixtures; the heat of crystallisation; the batch
times. All are ASSUMED below and listed in L-1 and L-2.

## Decisions

**D-001 Boundary and route (two folders).** The brief decided on 9 Dec 2026 (issue #1404): `tris-1` makes the
base, this folder the salt, each on its own dedicated train (library ADR 0035); the base enters as a purchased
input (`feed:TRISF`, mapped to `tris-1` in `lca/lca.yaml`). The route is the neutralisation of the base in water,
concentration, drowning-out with ethanol, centrifuging, vacuum drying: the one the dossier infers from the
USP-NF monograph (ethanol residual test) and the salt's properties. Rejected: crystallising from the aqueous
solution by evaporation and cooling alone (no solubility versus temperature found to design it, and a
hygroscopic salt of 56 wt% solubility at 20 C would leave a mother liquor too rich to recover without a large
evaporation); stoichiometric acid and base as gases (not a pharmaceutical practice).

**D-002 Capacity and hours.** 500 t/a of dried salt, 7920 h/a, ASSUMED (the issue's brief). Dedicated train: the
equipment makes only this product, campaigns and changeovers with other products, idle time of a multipurpose
train and shared tank farms are out of scope (ADR 0035); the burden per kg is a lower bound for a multipurpose
plant.

**D-003 Batch recipe.** process/recipe.yaml: five unit procedures, one batch of 441.9 kg every 7.0 h (1131 batches
a year); the ethanol recovery still (7 h, ASSUMED) is the bottleneck, the dryer's time (3.2 h) comes from core's
drying-rate model, every other duration is ASSUMED. The recipe closes the flowsheet's annual rate
(`cheme process recipe`: 63.1314 kg/h against 63.1313).

**D-004 Feeds, ratios and the crystallisation.** Set by three design specifications (core ADR 0070): the capacity
(the base feed, with the acid at 1.0003 mol per mol of base, a 0.03 % excess so that the dosing ends on the acid
side of the end point), the water in the crystalliser's feed (1.2 kg per kg of salt, 45 wt%, set by the bottoms
purge, 2.3 % (3.2 % before the column's revision, D-011): there is no fresh water, the acid's 0.61 kg of water per kg of base leaves with the evaporator's
condensate and the purge), and the ethanol (3.0 kg per kg of water; the make-up, 0.226 kg per kg of salt, replaces
the 5 % recovery loss of D-006, the purge's and the product's ethanol). All ASSUMED: no open source gives the
concentration, the antisolvent ratio or the yield. The yield is imposed at 80 % of the dissolved salt per pass (the
20 % goes back with the recycled bottoms, so the plant yield on tris is 99.4 % (99.2 % before D-011), the purge and the product's dissolved
salt the loss; corrected after review from 98 %). *Solubility (corrected after review):* the one point found, 561 g/L
at 20 C (SRC-1) and 0.667 g/mL (SRC-5), is 0.56 to 0.9 kg of salt per kg of water depending on whether the litre is of
water or of solution, not 1.5 kg/kg as first stated; the crystalliser's feed of 0.83 kg per kg (45 wt%, at 313 K) is
therefore near saturation, and above it on the lower reading at 20 C. A measured solubility would set the evaporator's
end point; until then the feed is kept warm (313 K) to the crystalliser. The ethanol is the antisolvent that the
dossier infers (USP-NF test). The centrifuge cake holds 0.15 kg of liquor per kg after an ethanol wash; the dryer
takes it to 0.3 wt% volatiles (ethanol 0.22, water 0.08 wt%), at 323 K because the salt is hygroscopic (SRC-5). The
model product is 99.7 wt% salt; the compendial assay (the monograph is proposed, not final) is not modelled.

**D-005 Neutralisation.** A conversion step on the base: the base crystals dissolve and react with the acid to
the dissolved salt, all of the base converting, the acid fed at 1.0003 mol per mol. The heat of reaction is the
heat of solution of solid tris in excess dilute hydrochloric acid, -29.8 kJ/mol (NBS SRM 724, SRC-1), taken for
the dissolution and the neutralisation together (ASSUMED, no concentration correction): 0.402 kmol/h x 29.8 MJ/kmol
= 12.0 MJ/h, 3.32 kW as a year average, about 0.084 GJ a batch released over the hour of dosing (about 23 kW).
*Corrected after review:* the first build stated 8.8 kW; that is the cooling duty Q1 of the conversion step, which
also carries the agitator's ASSUMED 8 kW, less the 2.5 kW that warm the charge to 313 K; the recipe repeated it and is
corrected. The adiabatic rise of the charge (201.9 kg/h x about 3.1 kJ/(kg K), 12.0 MJ/h) is 19.1 K, from 298 K to
about 317 K (not about 50 K as first stated), well below the boiling point of the solution: no decomposition is
possible (neither tris nor its salt is an energetic compound), so no Stoessel class applies and the screening is not
run by core (no semi-batch); the dosing is on the pH. End point (SRC-4): pH 4.64 at 0.1 mol/kg and 4.43 at 0.3
mol/kg, 1 mol of HCl per mol of base; the speciation is refused above 0.5 mol/kg, so the solution at 3 mol/kg is
not covered (L-3). The solution is carbon-treated and polish-filtered (lca consumables).

**D-006 Evaporator and ethanol recovery.** E-101 is a component separator that evaporates 22 % of the solution's
water under vacuum (ASSUMED; with the recycle this removes the acid's water), the condensate to wastewater.
C-101 is a component separator standing for the recipe's batch still: 99 % of the ethanol and 18.6 % of the water to
the overhead (a distillate of 0.84 mole fraction ethanol, about 93 wt%, below the azeotrope; the first build's 6 % gave
0.949, beyond it, D-011; a dehydration is not modelled, L-4), the salt non-volatile; its duties come from the NRTL
stage-to-stage simulation of scripts/columns.py (D-011); the aqueous bottoms (19 wt% salt) go back to the dissolver with a 2.3 %
purge that closes the water balance (D-004). *The brief governs the recovery* (review finding 2): 95 % of the
distillate returns to use and 5 % is lost (ASSUMED, the brief), half to air (vents, breathing, the centrifuge's and
the dryer's off-gas: EAIR) and half to incineration (EINC), through the splitter L101; the make-up (ethanol-1) is
0.226 kg per kg of salt. The first build's recovery (99 % with no further loss, 3.8 g/kg of make-up) is a scenario of
the LCA (D-009). The recycles are converged at S7 and S4 (core ADR 0060).

**D-007 Energy.** LP steam 350 kPa(a), cooling water 298/308 K, brine 263/268 K (ASSUMED). The reactor's, the
crystalliser's duties come from cheme's models; the dryer's from core's dryer formula; the column's from the NRTL
stage-to-stage simulation of scripts/columns.py (D-011), with the feed/bottoms exchanger the stream table holds (S16 to
S4 at 305 K) credited; the evaporator's is hand arithmetic from the stream table (scripts/duties.py, latent heats of
water from the thermo package values), given as ASSUMED. Power ASSUMED per unit. Per kg of salt: 4.75 kWh of LP steam
(C-101 4.33, E-101 0.32, the dryer 0.10), 4.78 kWh to cooling water, 0.10 kWh to brine, 0.52 kWh of electricity. The
range: 4.30 kWh/kg with C-101 at 1.05 times its minimum reflux (about 65 stages), 5.33 at 1.5 times; the
heat-integrated target 4.23 (D-011). The first build's 3.37 rested on a distillate beyond the azeotrope (D-011).

**D-008 PMI.** `cheme assess metrics`: PMI 1.72 kg/kg counting the acid's water (reagents 1.01, water 0.48,
solvents 0.23: the ethanol make-up at the 95 % recovery, with 4.8 kg/kg of distillate circulating and recovered); of the
ethanol leaving, 0.12 kg/kg is incinerated and 0.12 emitted (the distillate's water counted, D-011). With tris-1's PMI (3.19 kg per kg of base, D-013 there) in place of
the base's own mass, the chain's PMI is about 3.4 kg per kg of salt.

**D-009 LCI and LCA.** lca/lca.yaml: a cradle-to-gate inventory per kg of dried salt at the plant gate,
unpackaged (functional unit; the brief), in the form of the TfS PCF Guideline v3; a *screening value, not a supplier
PCF*. The base is linked to tris-1's dataset, the acid to hydrogen-chloride-1, the ethanol to ethanol-1 (Atlas links,
lca/mappings.yaml; declared missing in this study, linked in the screening chain except the ethanol), the electricity
of Germany (EEA ENER038 generation intensity, CC BY) and the steam as heat from natural gas (UK DESNZ factor, a PROXY for
a German boiler); the GMP finishing area's utilities (scripts/gmp_overhead.py: fans, outdoor air heating, cooling) a
separate, labelled sub-activity included in the base case and removable; the carbon, nitrogen and cleaning per batch
are consumables, ASSUMED. Co-products: none; the wastewater is a treatment flow.

- *Added after review* (finding 11): the incineration of the ethanol losses as a direct fossil CO2 emission (1.78 kg
  per kg of waste at the 93 wt% distillate of D-011, complete combustion, 0.21 kg per kg of salt); the effluent's organic carbon as fossil CO2
  (wastewater-organic-kg); inbound road transport, 500 km (ASSUMED) for the base, the acid, the ethanol and the carbon;
  `carbon_accounting:` (-1/+1, AR6 for the direct emissions; every carbon input fossil, including the synthetic
  ethanol); ISIC 2100, CPC 34150 (SRC-6). The sea leg of the base from the US Gulf Coast (about 9000 km) is not counted:
  no open sea-freight factor is packaged; at an ASSUMED 0.015 kg CO2-eq per t km it would add 0.10 kg per kg of salt.
  The ethanol stays a gap (ethanol-1's ethylene has no open factor); at an ASSUMED 1 to 2 kg CO2-eq per kg it would add
  0.23 to 0.45 kg per kg of salt. The ethanol lost to air is an NMVOC outside the IPCC list.
- *The chain keeps tris-1's factors* (finding 14): the salt's chain copies tris-1's chain datasets into their own
  folder and gives them tris-1's own factors (US grid, its estimates) under a prefix, so that the base is valued at
  tris-1's chain value (6.54 kg CO2-eq per kg after tris-1's D-015; 7.01 before) and not re-valued with German factors.
- *Results* (after D-011 here and D-015 in tris-1). The committed lca/results.md is partial: 1.73 kg CO2-eq per kg of
  salt from what this study characterises (LP steam 1.12, the incineration CO2 0.21, electricity 0.15, transport 0.11,
  the GMP area 0.10). The screening chain (`cheme run scripts/lca_chain.py` after tris-1's, lca/screening/, not a
  library output) gives 6.98 kg CO2-eq per kg of tris hydrochloride with tris-1's nitromethane placeholder: the base 5.04
  (72 %), LP steam 1.12 (16 %), the incineration CO2 0.21 (3 %), hydrochloric acid 0.21 (3 %), electricity 0.15,
  transport 0.11, the GMP area 0.10, effluent, brine and cooling water 0.04. With nitromethane-1 chained in tris-1,
  **8.44 kg CO2-eq per kg** (8.67 to 8.89 with the ethanol at an ASSUMED 1 to 2 kg/kg); with nitromethane-1 foreground
  only 7.48 (a lower bound; scripts/lca_sensitivity.py scales tris-1's unrounded values, lca/screening/chain-sensitivity.csv
  of tris-1). The first build gave 7.03, 7.53 and 8.49: a lower base (tris-1's steam) and a higher salt step (C-101's
  steam, D-011) nearly cancel.
- *Sensitivity* (lca/screening/chain-sensitivity.md, ASSUMED ranges, on the 6.98 base): the base at tris-1's best and worst
  cases -4 % and +60 %; tris-1's steam heat-integrated -3 %; the ethanol recovery as first built -3 %; the sea leg +1 %;
  this plant's steam heat-integrated -2 %, C-101 at 1.05 x Rmin -2 %, at 1.5 x Rmin +2 %; without the GMP area -1 %; GMP
  area x 3 +3 %; acid x 2 +3 %; renewable power -4 %; a 60 % crystallisation yield +6 %. The result is the base's: the
  salt step adds about 1.9 kg CO2-eq per kg (1.6 before D-011).
- *Data quality.* Core's TfS rating of the committed dataset (climate change, 16 exchanges): DQR 1.75 (TeR 3.00, GeR
  1.00, TiR 1.25); PEF-style 2.28; primary data share 0 %; the weakest is the technological representativeness.
  Geography proxies: UK DESNZ factors for steam, wastewater and road transport at a German site; the base made in the
  US. Background factors AR5-based, direct emissions AR6 (core flags the method mix).

**D-010 Hazards.** Hydrochloric acid 33 wt% is corrosive (glass-lined or rubber-lined vessels, scrubbed vents);
ethanol is flammable (nitrogen-inerted crystalliser, centrifuge and dryer, grounding, Ex-rated area; the vapour
goes to the condenser); the dried salt is hygroscopic (nitrogen at discharge, low-humidity packing). The base is
irritating dust. No energetic compound is present in this folder (the nitro intermediate stays in tris-1).
No HAZOP yet.

**D-011 The column simulated and heat integration (2026-12-10).** C-101 was a component separator with its duties by
hand at an ASSUMED reflux ratio of 1.5. *What core offers* is as in tris-1's D-015; here `cheme process simulate`
refuses the column outright: its feed holds the free hydrochloric acid with water (`cheme.process-sim-electrolyte`: the
DWSIM route has no electrolyte package), the salt's crystal fines (`cheme.process-sim-solid`) and the pump power as a
second energy stream into the column. *Model used:* scripts/columns.py, tris-1's NRTL stage-to-stage script on
ethanol-water (ChemSep NRTL parameters through core's phase route, ideal-gas vapour, 101.325 kPa(a); energy-balanced,
optimal feed stage; the salt and the acid as inert diluents in the bottoms' bubble point, their salting-out not
counted), a balance script checked by scripts/check_balance_scripts.py.

*Finding:* the first build's split (99 % of the ethanol and 6 % of the water overhead) gave a distillate of 0.949
mole fraction ethanol (98 wt%), beyond the ethanol-water azeotrope (0.876 in this NRTL model, 94.7 wt%; 0.894 measured
at 1 atm), which no simple column reaches: its minimum reflux is infinite (the "about 5 wt% water" of D-006 confused
mole and mass fractions). The split is now 99 % of the ethanol and 18.6 % of the water, a distillate of 0.84 mole
fraction (93 wt%, ASSUMED: 3.6 mol% below the model's azeotrope, where the minimum reflux is 1.76; at 0.82 it would be
1.3, at 0.86 2.7, at 0.87 3.8). More water returns with the antisolvent; the loop re-converged: the purge fell from 3.2
to 2.3 %, the yield on tris rose from 99.2 to 99.4 %, the acid 0.703 and the base 0.771 kg per kg of salt.

| | Rmin | R (1.25 x Rmin) | theoretical stages (feed stage) | reboiler | condenser | bottoms |
|---|---|---|---|---|---|---|
| C-101 | 1.763 | 2.204 | 29 (26) | 273.6 kW, 4.33 kWh/kg | 271.6 kW | 370.7 K |

The reboiler is net of the feed/bottoms exchanger the stream table held (S16 to S4 at 305 K, 7.1 kW). Why 1.25 x Rmin:
65 stages at 1.05, 45 at 1.1, 32 at 1.2, 29 at 1.25, 26 at 1.3, 21 at 1.5, the reboiler 245, 252, 266, 274, 281 and 310
kW: 1.25 is past the knee. *Steam:* 4.75 kWh per kg of salt (was 3.37, which rested on the infeasible distillate), the
range 4.30 (1.05 x Rmin) to 5.33 (1.5 x Rmin); cooling water 4.78 kWh/kg (was 3.26).

*Heat integration* (scripts/heat_integration.py, core's problem table `pinch_analysis`, dTmin 10 K ASSUMED): C-101's
condenser (351 K), E-101's condenser (328 K) and the dryer's condenser against the column feed, the reboiler (371 K),
E-101's evaporation (328 K) and the dryer: minimum hot utility 267 kW, **4.23 kWh/kg** (-0.52 kWh/kg, -11 %), the pinch at
351.4/341.4 K, the condenser; 4.21 at 5 K, 4.29 at 20 K. The saving is the condenser heating E-101 and the dryer; a
target, not the base case (it crosses batch steps). Not quantified beyond it: a dehydrated ethanol (a membrane or sieve)
would cut the reflux, a lower distillate purity (0.80) the reboiler by about a fifth, at the cost of more water in the
crystalliser.

*Footprint* (D-009): the partial result 1.73 (was 1.40); the chain 6.98 with tris-1's placeholder (was 7.03), 7.48 as a
lower bound (was 7.53), **8.44 with nitromethane-1 chained** (was 8.49).

## Limits (L-n) and open items

- **L-1** No open source for the salt step: yield, concentration, antisolvent ratio, batch times, drying
  conditions are ASSUMED (D-004). A plant datum or a patent would replace them.
- **L-2** No solubility of the salt versus temperature or in water-ethanol (only one point at 20 C in water,
  quoted): the crystalliser is an imposed yield (core's table crystalliser, ADR 0091, needs such a table). A
  measurement at 278 to 313 K over 0 to 90 wt% ethanol would let core predict the yield.
- **L-3** The pH of the concentrated solution (3 mol/kg) is outside core's speciation (Davies, I at most 0.5
  mol/kg): the end point is the dilute-solution value; Pitzer data (SRC-2) would cover it.
- **L-4** The column's split is a specified recovery; its distillate (0.84 mole fraction ethanol, 7 wt% water) is
  set below the ethanol-water azeotrope and checked by the NRTL simulation (D-011); the antisolvent's water is taken
  into the crystalliser's feed, and its effect on the salt's solubility is not modelled (L-2); a membrane or
  molecular-sieve dehydration is not included.
- **L-5** The compendial specification (assay, impurities, endotoxin, residual nickel carried from tris-1, particle
  size) and a milling step are not modelled; packaging excluded.
- **L-6** No pressure, vacuum or vapour-liquid model of the evaporator (recovery specified, duty by hand); the
  column's VLE is the salt-free ethanol-water NRTL of scripts/columns.py (the salt an inert diluent, its salting-out
  not counted; DWSIM refuses the acid with water, D-011); no equipment list, P&IDs, layout, HAZOP or cost estimate yet.
