# Design decisions

L-Lysine feed-grade granulate by fermentation, candidate issue ChemE-as-Code/process-library#1442.
Concept stage: route, design basis, balanced BFD/PFD, unreviewed. Built 2026-12-10 (cheme-as-code
1.14.0), brought to the library conventions and sourced further 2026-12-16 (1.17.0). The numbers live in `process/*.yaml`;
this file keeps the reasons.

## Source register

| id | source | locator | used for |
|---|---|---|---|
| SRC-1 | Ullmann's Encyclopedia of Industrial Chemistry, Amino Acids, 1. Production, DOI 10.1002/14356007.a02_057.pub3 | Sec. 3.2.12, p. 24 | lysine volume (about 2 Mt/a), strain titer 120 g/L, yield 55 %, productivity 4.0 g/(L h) (2011 strain), later strains 200 g/L, above 70 %, up to 5.5 g/(L h); stirred tanks up to several 100 m3; conventional and feed-grade recovery; granulate with lysine sulfate and typically 55 % lysine, above 60 % for some products |
| SRC-3 | Becker, J., Zelder, O., Haefner, S., Schroeder, H., Wittmann, C. (2011) From zero to hero - Design-based systems metabolic engineering of Corynebacterium glutamicum for L-lysine production, Metabolic Engineering 13(2) 159-168, DOI 10.1016/j.ymben.2011.01.003 | ABSTRACT ONLY (the full paper was not read) | titer 120 g/L, yield 0.55 g lysine per g glucose, productivity 4.0 g/(L h) in fed-batch: the original of the strain figures SRC-1 quotes; settles the unit of the 55 % (D-003); a laboratory fed-batch result of an engineered strain, see D-003 |
| SRC-2 | Roels (1983) Energetics and Kinetics in Biotechnology, via the cheme skill tech-bioprocessing | biomass formula | cell mass CH1.8O0.5N0.2 |

## D-001 Route (2026-12-10)
Decision: aerobic fed-batch fermentation of glucose with C. glutamicum, recovery by the
feed-grade route (acidify, evaporate, spray granulate, all broth solids stay in the product).
Why: the article gives titer, yield and productivity for this strain and the granulate
composition, but no stream data for the conventional route (cell separation, ion exchange,
crystallisation as Lys-HCl): that train would be pure invention. The feed-grade route needs
only a water balance and a stated lysine content. Alternatives noted only: conventional Lys-HCl
route; E. coli producers; sucrose or molasses as the sugar.

## D-002 Capacity and boundary
50 kt/a lysine (ASSUMED; the article gives only the world volume of about 2 Mt/a) = 90.9 kt/a
granulate at 55 wt% lysine, 8000 h/a (ASSUMED). Glucose syrup of 60 wt% (ASSUMED) is a boundary
feed; the sugar supply is not modelled. The batch cycle is represented by a continuous year
average. At 4.0 g/(L h) the 6250 kg/h lysine needs about 1560 m3 of working volume, e.g. five
tanks of about 300 m3 plus turnaround (indicative; the article says up to several 100 m3).

## D-003 Fermentation yield and titer
Lysine 0.55 kg per kg glucose, titer 120 g/L (SRC-1, SRC-3), glucose fully used (ASSUMED, no
residual sugar). The article prints the "55 %" without a unit; the original paper (SRC-3,
checked 2026-12-16) states 0.55 g lysine per g glucose, so the reading in g/g is now sourced
rather than assumed. Caution that remains: the article's "more than 70 %" for later strains,
read as g/g, would be 0.86 mol/mol, above the 0.75 mol/mol of the net equation here, so that
figure is probably in another unit (mol/mol or C-mol) and is not used; if the 55 % were mol/mol,
glucose use would rise from 1.82 to 2.24 kg per kg lysine. Broth
density 1050 kg/m3 (ASSUMED) turns 120 g/L into a mass fraction of 0.1143 (spec `titer` fixes
the process water). Ammonia: stoichiometric need plus 1 % excess (ASSUMED, pH control).
Not used: the later strains (200 g/L, above 70 %): a base case with the fully documented
2011 strain is the more defensible; run them as a sensitivity.

**Caveat on the strain figures.** The 120 g/L, 0.55 g/g and 4.0 g/(L h) are a laboratory
fed-batch result for a genetically defined engineered strain (SRC-3, abstract), quoted by the
article as that strain's performance. They are used here as the design basis of a concept-level
plant, not as demonstrated industrial performance: a large industrial fermenter, or a
continuous operation, would not necessarily reach them (scale effects on mixing, oxygen transfer,
strain stability and by-products). Treat the glucose use, the water balance and the fermenter
volume derived from them as optimistic until plant data are available.

## D-004 Cell mass and carbon
Net equations are ours (the article gives none): LYSF with 0.75 mol lysine per mol glucose
(the dossier's carbon-yield estimate), BIOF with half the glucose carbon to cell mass
CH1.8O0.5N0.2 (Roels). The lysine yield of D-003 fixes the extents: 0.9037 of the glucose by
LYSF, 0.0963 by BIOF, so cell mass is 0.039 kg per kg glucose; this is a consequence of the
lysine stoichiometry and the stated yield, not a measured value. Ash, P, K, Mg and by-products
(trehalose, organic acids) are not carried. RQ 1.73, O2 0.95 kmol per kmol glucose.

## D-005 Acidification
Sulfuric acid converts all lysine to the 2:1 sulfate and the 1 % excess ammonia to ammonium
sulfate, plus 0.1 % acid excess, 0.511 mol per mol lysine (ASSUMED). The article names a
feed-grade product that contains lysine sulfate but gives no stoichiometry.

## D-006 Medium salts lump
The article's granulate keeps all broth solids and is typically 55 % lysine. Modelled solids
alone (lysine sulfate, cell mass) would give more than 55 %. A lump AMS (ammonium sulfate
formula, a spectator) is fed in the amount that brings the granulate to 55 wt% lysine (spec
`salts`): about 2.2 t/h, 19.6 wt% of the product. It stands for medium salts, by-products and
other broth solids; it is a fitted filler, not a design of the medium.

## D-007 Evaporation and drying
Evaporator to 50 wt% water, spray dryer to 3 wt% moisture (both ASSUMED; the article gives no
figures). Temperatures 340 K and 360 K are placeholders for the dryer model only. About 35 t/h
of water is evaporated and 10.7 t/h dried off; a multi-effect or recompression evaporator would
be chosen at the next stage.

## D-008 Gas side
Air of dry-air composition, off-gas with 17 mol% O2 (ASSUMED; about 17 % of the oxygen fed is consumed, 83 % leaves in the off-gas),
all N2, O2 and CO2 in the gas, no dissolved CO2 and no water vapour in the off-gas (ASSUMED;
real off-gas is saturated, which adds some tonnes per hour of water and a heat loss). Air
compression and sterile filtration are not modelled.

## D-009 Not modelled
Energy balances and utilities (fermenter cooling about 460 kJ per mol O2, agitation, air
compressor, evaporator and dryer heat), seed train, sterilisation, CIP, wastewater treatment,
LCA. No property package covers the broth: material balances only (placeholder method).

## D-010 Simulator: not simulated in DWSIM (2026-12-16)
Decision: the flowsheet stays on `cheme process propagate` (conversion reactors with stated
yields); no `simulation.yaml`, no DWSIM run. Why: the fermenter is a net stoichiometry on a
stated yield (D-003, D-004), not a reaction DWSIM can predict, and the broth holds cell mass,
salts and a granulating solid that no DWSIM property package describes; lysine, lysine sulfate and
the cell mass lump have no vapour pressure, heat capacity or solubility data in the packages
and no source in hand. The only vapour-liquid duty, the evaporation of water down to 50 wt% water
and the spray dryer, is a water balance already fixed by the 50 wt% and 3 wt% water
targets (D-007); a DWSIM flash of that water would add an electrolyte/boiling-point-rise
question and no information. A simulation would be forced, so it is left out. What would change
this: a measured water activity and heat capacity of the broth and granulate, and a
fermenter heat estimate from the oxygen uptake (`cheme process fermenter`), which belong to the
next stage with the energy balance (D-009).

## ASSUMED values (summary)
Capacity and hours; the 0.55 g/g yield taken from a laboratory result as a plant design basis (D-003); glucose fully used; broth density; syrup 60 wt%;
net equations and the cell mass split; 1 % NH3 excess; 0.1 % acid excess; complete conversion
to the sulfate; medium salts lump (to 55 wt% lysine); 3 wt% moisture; 50 wt% water after the
evaporator; 17 mol% O2 in the off-gas; no CO2 dissolved and no water vapour in the off-gas;
feed temperatures and pressures; dryer temperatures. 17 groups.

## Open items needing sources beyond the article
- The strain's full mass balance and a measured by-product spectrum (the unit of the 55 % is
  settled by SRC-3; the later strains' 70 % unit is not).
- Composition of a real feed-grade granulate (medium solids, moisture, bulk density) from
  producers' product data or patents; evaporator and spray dryer energy and water data.
- Conventional Lys-HCl route (ion exchange, crystallisation, acid and base use): patents of the
  large producers or a second Ullmann article.
- Fermenter design: oxygen transfer, cooling, cycle time, seed train (`cheme process fermenter`).
- Registry: `l-lysine` was added with this entry (PubChem CID 5962) and is the listed main
  product; a lysine sulfate or hydrochloride grade entry does not exist.
- No LCI (`lca.source: none`, deliberately): energy and utilities are not quantified (D-009) and the strain figures are a laboratory result (D-003), so a footprint would look like a result and be none. An LCI needs the evaporator, dryer, aeration and cooling energy, and Atlas links for glucose, ammonia, sulfuric acid and electricity (the registry slugs exist).