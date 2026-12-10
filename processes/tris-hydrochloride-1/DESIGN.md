# Design decisions: tris-hydrochloride-1

Tris hydrochloride (tromethamine hydrochloride) made from purchased tris base and hydrochloric acid, a
batch plant at the concept stage (issue
[#1404](https://github.com/ChemE-as-Code/process-library/issues/1404)). Every value the files carry is
given with its source or marked ASSUMED; the numbers live in the YAML files, this file keeps the
decisions and the reasons. Maturity `concept`, validation `unreviewed`.

Tools: cheme-as-code core 1.14.0 with the merges of 2026-12-10 (core `main` at 2513faf1a55f8f1166d2000b2a69b78de18cab71,
"Merge pull request #467", 2026-12-10), run as `uv run --project core-new cheme ...`.

## Source register

| id | source | what it gives | read |
|---|---|---|---|
| SRC-1 | Issue #1404, the desk-research dossier of 8 Dec 2026 and the brief decisions of 9 Dec (the "Ullmann's review" comment is NOT used, it restates a licensed chapter) | the salt step is "ASSUMED, no primary source"; neutralisation heat -29.8 kJ/mol (NBS SRM 724, Kilday and Prosen, NBS report 10621, quoted, not opened); the salt's solubility in water 561 g/L at 20 C (Merck via PubChem, quoted); the USP-NF proposed monograph's impurity tests (residual TN, nitromethane, methanol, ethanol, polyoxymethylene dimethyl ethers) which point at ethanol in the finishing | 2026-12-10 |
| SRC-2 | Lodeiro, Turner, Achterberg, Gregson, Reid, Clegg (2021), J. Chem. Eng. Data 66:437-455, doi:10.1021/acs.jced.0c00744 (accepted manuscript, NSF PAR 10280688) | solid-liquid equilibria of tris and of tris in aqueous tris hydrochloride, NaCl and tris sulfate solutions, 5 to 45 C; independent tris solubility in water (278.2 K 3.628 to 318.2 K 8.663 mol/kg); the thermodynamic pKa of TrisH+ 8.07 at 25 C (quoted from Bates and Hetzer). It reports no solubility of solid tris hydrochloride | opened 2026-12-10 |
| SRC-3 | thermo 0.6.1 and chemicals 1.5.2 (C. Bell and contributors, MIT), package values (library ADR 0037) | liquid molar volume, heat capacity and latent heat of water and ethanol, each with its method (process/materials.yaml); underlying works not read here | 2026-12-10 |
| SRC-4 | cheme chemistry speciation (core, `acid_base.yml`, Davies, refused above I = 0.5 mol/kg) | end point pH of the 1:1 salt 4.64 at 0.1 mol/kg and 4.43 at 0.3 mol/kg, pK' 8.08; the demand 1 mol of HCl per mol of tris | run 2026-12-10 |
| SRC-5 | Supplier product pages (Sigma-Aldrich tris hydrochloride, found by web search): water solubility 0.667 g/mL, melting point about 150 to 152 C, loss on drying at 110 C of at most 0.2 %, as listed | order of the salt's solubility, the drying limit; no process information | read as search snippets 2026-12-10, facts only |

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
a year); the ethanol recovery still (7 h, ASSUMED) is the bottleneck, the dryer's time (3.5 h) comes from core's
drying-rate model, every other duration is ASSUMED. The recipe closes the flowsheet's annual rate
(`cheme process recipe`: 63.1314 kg/h against 63.1312).

**D-004 Feeds, ratios and the crystallisation.** Set by three design specifications (core ADR 0070): the capacity
(the base feed, with the acid at 1.0003 mol per mol of base, a 0.03 % excess so that the dosing ends on the acid
side of the end point), the water in the crystalliser's feed (1.2 kg per kg of salt, 45 wt%, set by the bottoms
purge: there is no fresh water, the acid's 0.61 kg of water per kg of base leaves with the evaporator's
condensate and the purge), and the ethanol (3.0 kg per kg of water, the make-up being the 3.8 g/kg that the
recovery, the purge and the product's residue take). All ASSUMED: no open source gives the concentration, the
antisolvent ratio or the yield. The yield is imposed at 80 % of the dissolved salt per pass (the 20 % goes back
with the recycled bottoms, so the plant yield on tris is 98 %, the purge and the product's dissolved salt the
loss); the salt's solubility at 20 C in water (561 g/L, 0.667 g/mL on a supplier page) bounds the solution's
concentration (45 wt%), and the ethanol is the same antisolvent that the dossier infers (USP-NF test). The
centrifuge cake holds 0.15 kg of liquor per kg after an ethanol wash; the dryer takes it to 0.3 wt% volatiles
(ethanol 0.22, water 0.08 wt%), at 323 K because the salt is hygroscopic (SRC-5). The model product is 99.7 wt%
salt; the compendial assay (the monograph is proposed, not final) is not modelled.

**D-005 Neutralisation.** A conversion step on the base: the base crystals dissolve and react with the acid to
the dissolved salt, all of the base converting, the acid fed at 1.0003 mol per mol. The heat of reaction is the
heat of solution of solid tris in excess dilute hydrochloric acid, -29.8 kJ/mol (NBS SRM 724, SRC-1), taken for
the dissolution and the neutralisation together (ASSUMED, no concentration correction): 8.8 kW year average
(0.28 GJ a batch). By hand, the adiabatic rise of the charge (201.9 kg/h x about 3.0 kJ/(kg K), 31.7 MJ/h) is
about 50 K, from 298 K to about 348 K, below the boiling point of the solution: no decomposition is possible
(neither tris nor its salt is an energetic compound), so no Stoessel class applies and the screening is not
run by core (no semi-batch); the dosing is on the pH. End point (SRC-4): pH 4.64 at 0.1 mol/kg and 4.43 at 0.3
mol/kg, 1 mol of HCl per mol of base; the speciation is refused above 0.5 mol/kg, so the solution at 3 mol/kg is
not covered (L-3). The solution is carbon-treated and polish-filtered (lca consumables).

**D-006 Evaporator and ethanol recovery.** E-101 is a component separator that evaporates 22 % of the solution's
water under vacuum (ASSUMED; with the recycle this removes the acid's water), the condensate to wastewater.
C-101 is a component separator standing for the recipe's batch still: 99 % of the ethanol and 6 % of the water to
the overhead (a distillate of about 5 wt% water, near the azeotrope at 95.6 wt% ethanol: a dehydration is not
modelled, L-4), the salt non-volatile; the aqueous bottoms (19 wt% salt) go back to the dissolver with a 3.5 %
purge that closes the water balance (D-004). The recycles are converged at S4 and S7 (core ADR 0060).

**D-007 Energy.** LP steam 350 kPa(a), cooling water 298/308 K, brine 263/268 K (ASSUMED). The reactor's, the
crystalliser's duties come from cheme's models; the dryer's from core's dryer formula; the evaporator's and the
column's are hand arithmetic from the stream table (scripts/duties.py: latent heats of water and ethanol from the
thermo package values, an ASSUMED reflux ratio of 1.5, the feed exchanger's heat recovery not credited), given
as ASSUMED. Power ASSUMED per unit. Per kg of salt: 3.37 kWh of LP steam, 3.26 kWh to cooling water, 0.10 kWh to
brine, 0.52 kWh of electricity.

**D-008 PMI.** `cheme assess metrics`: PMI 1.48 kg/kg counting the acid's water (reagents 1.01, water 0.47,
solvents 0.004, with the ethanol 4.5 kg/kg circulating and recovered); the PMI of the chain with tris-1 is in
tris-1's DESIGN.md D-012 and the REPORT of the build.

**D-009 LCI and LCA.** lca/lca.yaml: a cradle-to-gate inventory per kg of dried salt at the plant gate,
unpackaged (functional unit; the brief), with the base linked to tris-1's dataset, the acid to
hydrogen-chloride-1, the ethanol to ethanol-1 (Atlas links, lca/mappings.yaml), the electricity of Germany
(EEA ENER038 generation intensity, CC BY) and the steam as heat from natural gas (UK DESNZ factor, a PROXY for a
German boiler); the GMP finishing area's utilities (scripts/gmp_overhead.py: fans, outdoor air heating,
cooling) a separate, labelled sub-activity included in the base case and removable (sensitivity in results.md);
the carbon, nitrogen and cleaning per batch are consumables, ASSUMED. Co-products: none; the wastewater is a
treatment flow.

Results. The committed lca/results.md: 1.07 kg CO2-eq per kg of salt from the utilities alone (LP steam 0.80, 74 %;
electricity 0.15; the GMP finishing area 0.10, 10 %), the inputs being gaps. The screening chain (`cheme run
scripts/lca_chain.py` after tris-1's, lca/chain-results.md) gives 6.00 kg CO2-eq per kg of tris hydrochloride, cradle-to-gate,
climate change only, partial: the tris base 4.71 (79 %, 6.10 kg CO2-eq per kg of base from tris-1's chain), LP steam 0.80
(13 %), hydrochloric acid 0.21 (3.5 %), electricity 0.15 (2.5 %), the GMP sub-activity 0.10 (1.7 %), brine and cooling water 0.02;
the ethanol and the carbon are gaps. Sensitivity (lca/chain-sensitivity.md): the base's range from tris-1's best and worst cases
-29 % to +68 %; LP steam x 0.5 to x 1.5 -7 % to +7 %; without the GMP area -2 %; a 60 % crystallisation yield +5 %; renewable
power -4 %. The result is the base's: the salt step adds about 1.3 kg CO2-eq per kg (steam, electricity, GMP, acid).

**D-010 Hazards.** Hydrochloric acid 33 wt% is corrosive (glass-lined or rubber-lined vessels, scrubbed vents);
ethanol is flammable (nitrogen-inerted crystalliser, centrifuge and dryer, grounding, Ex-rated area; the vapour
goes to the condenser); the dried salt is hygroscopic (nitrogen at discharge, low-humidity packing). The base is
irritating dust. No energetic compound is present in this folder (the nitro intermediate stays in tris-1).
No HAZOP yet.

## Limits (L-n) and open items

- **L-1** No open source for the salt step: yield, concentration, antisolvent ratio, batch times, drying
  conditions are ASSUMED (D-004). A plant datum or a patent would replace them.
- **L-2** No solubility of the salt versus temperature or in water-ethanol (only one point at 20 C in water,
  quoted): the crystalliser is an imposed yield (core's table crystalliser, ADR 0091, needs such a table). A
  measurement at 278 to 313 K over 0 to 90 wt% ethanol would let core predict the yield.
- **L-3** The pH of the concentrated solution (3 mol/kg) is outside core's speciation (Davies, I at most 0.5
  mol/kg): the end point is the dilute-solution value; Pitzer data (SRC-2) would cover it.
- **L-4** The ethanol-water azeotrope is not modelled (component separator): the distillate's water (5 wt%)
  sets the antisolvent's water, taken into the crystalliser's feed; a membrane or molecular-sieve dehydration is
  not included.
- **L-5** The compendial specification (assay, impurities, endotoxin, residual nickel carried from tris-1, particle
  size) and a milling step are not modelled; packaging excluded.
- **L-6** No pressure, vacuum or vapour-liquid model of the evaporator and the column (recoveries are specified,
  the duties by hand); no equipment list, P&IDs, layout, HAZOP or cost estimate yet.
