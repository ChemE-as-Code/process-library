# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Fuel ethanol from corn by the dry-grind process, issue ChemE-as-Code/process-library#468, the
library's entry for the coverage item `bioethanol` (rank 32, variant `corn-dry-mill`). Concept
stage: design basis, balanced BFD/PFD with converged recycles, equipment list and a preliminary
gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-11-19): library `main` with the core pin 0e85885 (cheme-as-code 1.12.0).
Neighbours: `ethanol-1` makes synthetic ethanol by ethylene hydration (its README says
fermentation is not designed there); `bio-ethylene-1` dehydrates bio-ethanol to ethylene (since
2026-12-03 a Tier 2 entry that links this entry's anhydrous ethanol, process-library#635). This entry makes the fermentation ethanol under the same registry slug
`ethanol`, so a consumer of bio-ethanol can link to it later (D-003). Templates:
`kraft-pulp-1` (lumped biomass components, biogenic and fossil CO2 apart),
`oxalyl-chloride-1` (structure and depth). Requires cheme-as-code 1.12 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | McAloon, A.; Taylor, F.; Yee, W. (USDA-ARS ERRC); Ibsen, K.; Wooley, R. (NREL) (2000) Determining the Cost of Producing Ethanol from Corn Starch and Lignocellulosic Feedstocks. NREL/TP-580-28893, October 2000, https://docs.nlr.gov/docs/fy01osti/28893.pdf (the NREL document server, now under the NLR host) | p. 2: simplified corn of 70 % starch, 18 % suspended and 12 % dissolved non-fermentables (dry basis), 15 % moisture; yield used 114 gal pure ethanol per dry short ton (2.71 gal/bu), the maximum then 2.74 gal/bu; Table 1: corn composition; pp. 6-7: the dry-mill process (Delta-T's flowsheet): grain cleaning (0.3 % trash), hammer mills, continuous liquefaction at 88 C with alpha-amylase, pH 6 with lime and used caustic, urea for the yeast, backset 15 vol% of the final mash added after liquefaction, cooking at 110 C for 20 min, cooling to 60 C, continuous saccharification with glucoamylase and sulfuric acid at pH 4.4 for 6 h, cooling to 32 C (steam and cooling water for the mash, beer and stillage conserved by heat-recovery exchangers), four continuous cascade fermentors (46 h, below 34 C by external coolers, pH above 3.5, mixed by recirculated off-gas), beer of 9 wt% (12 vol%) ethanol, beer heated and degassed, off-gas water-scrubbed and vented, whole stillage below 0.1 wt% ethanol, rectifier from 45 to 91 wt%, stripper bottoms below 0.1 wt% back to liquefaction, vapour-phase molecular sieves (two beds) to more than 99 wt%, denatured with 5 vol% gasoline, 12 days' storage, whole stillage partly evaporated in three of six effects before the decanter, wet cake 35 wt% solids, thin stillage partly backset, the rest evaporated to a 55 wt% syrup, the rectifier's overhead condensed in the evaporator, gas-fired rotary dryer to 9 wt% moisture, zero liquid discharge, make-up water only for the cooling tower and the CO2 scrubber; p. 10: the enzymes convert essentially all the starch; Table 2: DDG composition, 243.6 short tons a day at 9 % moisture, 6.4 lb per gal of fuel ethanol; p. 12 (section IV.2.1 and Table 3): 633 dry short tons of corn a day, 25 MMgal/a of fuel ethanol (95 vol% ethanol, 5 vol% gasoline, stated in IV.2.1 above the table), 330 days; p. 19: DDG at $0.045/lb, about 20 % of the sales income; CO2 vented, not sold; fermentors cooled with well water; Table 8: steam bought at $4.50 per 1000 lb, $0.085 per gal fuel ethanol; natural gas for the DDG dryers at $2.95 per 1000 ft3, $0.038 per gal; p. 24: 2090 kW of power, 53 % solids separation, drying and evaporation, 7 % fermentation, 8 % grain handling; distillation the main steam user, distillation and syrup concentration the main cooling-water users; appendix input sheet and operating-cost sheet 'Shelled Corn to Ethanol Process Analysis' (PDF pp. 40-41, no printed page numbers): fuel ethanol at 68 F, ethanol 0.7894 kg/L, 8959 kg/h of pure ethanol (23 746 631 gal/a), 7920 h/a; per hour corn 28 157 kg, caustic (CIP) 147, alpha-amylase 20, gluco-amylase 29, sulfuric acid 58, lime 35, urea 58, yeast 6, make-up water 8910 and gasoline denaturant 411 kg; steam '150 PSI' 27 681 kg/h ($0.087/gal), cooling-tower water at 85 F 1 040 224 kg/h, cool water at 60 F 270 390 kg/h, electricity 2042 kW, natural gas 2 459 386 cal/s (35.1341 million Btu/h at $2.95 per million Btu, $0.033/gal); DDGS 9205 and CO2 8621 kg/h | read (PDF text, appendix included); US government report, facts only | D-001 to D-012 |
| SRC-2 | Humbird, D.; Davis, R.; Tao, L. et al. (2011) Process Design and Economics for Biochemical Conversion of Lignocellulosic Biomass to Ethanol. NREL/TP-5100-47764, https://docs.nlr.gov/docs/fy11osti/47764.pdf | section 3.5.2, pp. 45-46: beer column with solids-tolerant trays at 2 atm overhead, rectifier to 92.5 wt% at a molar reflux ratio of 3.5, vent scrubber recovering 99 % of the vented ethanol, vapour-phase molecular sieve removing 95 % of the water to 99.5 wt% ethanol, regenerate (about 72 wt%) back to the rectifier | read (PDF text); US government report, facts only | D-006, D-007 |
| SRC-3 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment) | formation enthalpies at 298.15 K, each by the package's default method: ethanol (l) -277.03, acetic acid (l) -483.58 and water (l) -285.825 kJ/mol by `ATCT_L`, and water (g) -241.822, CO2 (g) -393.474 and CH4 (g) -74.534 kJ/mol by `ATCT_G` (the Active Thermochemical Tables of Ruscic et al., as packaged; not read here); glycerol (l) -669.6 kJ/mol by `CRC` (the CRC Handbook of Chemistry and Physics table as packaged in `chemicals`; the printed handbook not read here); normal boiling points by `HEOS` (the CoolProp reference equations of state as packaged: water 373.124, ethanol 351.57, methane 111.667, oxygen 90.188, nitrogen 77.355 K) and acetic acid by `CRC_ORG` (391.05 K, the CRC Handbook's organic table, not read here); water by IAPWS-95 (thermo's `FlashPureVLS` with `IAPWS95`): saturation at 1135.5 kPa(a) 458.63 K with latent heat 1994.5 kJ/kg, vapour pressure 4.76 kPa at 305.15 K, liquid heat capacity 4.180 kJ/(kg K) at 303 K; ethanol by `HEOS_FIT` (thermo's fits to the CoolProp equation of state): latent heat 849.6 kJ/kg at its boiling point 351.57 K, liquid heat capacity integrated from 308.15 K to 351.57 K, 117.9 kJ/kg | open-source packages queried 2026-11-19; single values, facts only, with their source and method; the underlying works not read here; not open data (library ADR 0037) | reactions, materials, D-006, D-009 |
| SRC-4 | Wikipedia, Glucose, https://en.wikipedia.org/wiki/Glucose | infobox: standard enthalpy of formation of the solid -1271 kJ/mol | read; CC BY-SA, a single fact, secondary, so ASSUMED | reactions (FERM, GLYC) |
| SRC-5 | processes/ethanol-1, bio-ethylene-1, kraft-pulp-1, utility-steam-ng-boiler, utility-cooling-tower (this library) | the synthetic-ethanol entry, the bio-ethanol consumer, the lumped-biomass pattern, the steam and cooling-water utilities | library, internal | D-001, D-003, D-012 |

Searched and not read (2026-11-19): Kwiatkowski et al. (2006), Industrial Crops and Products
23:288-296 (the 40 MMgal/a USDA dry-grind model; publisher's paywall); the USDA 2015 energy
balance report and the 2012 corn ethanol survey of Mueller and Kwik (the servers refused the
download). Assumed from general knowledge, no source read in this work: the ethanol-water azeotrope
at 101.325 kPa of about 0.894 mole fraction of ethanol (about 95.6 wt%), used only as the reference in
D-014, D-018 row 4 and I-002. It is ASSUMED, it has no SRC-n, DOI or page, and it fixes no plant
value; I-002 asks for it to be replaced by cited primary VLE data. The amounts of the enzymes, yeast, urea, lime, sulfuric acid and caustic are SRC-1's
appendix operating-cost sheet (PDF p. 41), on the same 8959 kg/h of pure ethanol and 7920 h/a as
this entry (D-012).

## D-001 Route and feedstock (2026-11-19)

Decision: fuel ethanol from **corn by the dry-grind (dry-mill) process** with continuous
fermentation, as SRC-1 describes it: milling, enzymatic liquefaction and saccharification, four
continuous cascade fermentors, beer column, rectifier and stripper, molecular-sieve dehydration,
decanter, evaporator and natural-gas dryer to DDGS.

Reason: the dry mill is the route the coverage item names first (`corn-dry-mill`, market mix)
and SRC-1 is an open report that states the whole flowsheet with its compositions,
temperatures, times, yields and utilities on one basis, from a plant designer's (Delta-T)
flowsheet. That is enough for a balanced Tier 2 flowsheet without inventing the process.
Fermentation is continuous in SRC-1, which suits core's steady-state propagation; no batch
recipe is needed.

Rejected:
- **Sugarcane juice with vinasse** (coverage variant `sugarcane`): the other market route; no
  open source of a whole mill (juice extraction, juice treatment, Melle-Boinot fed-batch
  fermentation with yeast recycle, bagasse CHP, vinasse) on one basis was read in this work. A
  candidate for a second entry.
- **Corn wet milling**: SRC-1 p. 3 gives it about 60 % of the 1999 US ethanol, but it is a
  multi-product refinery (corn oil, gluten feed and meal, starch and syrups) with more capital;
  new plants are dry mills (SRC-1 p. 3).
- **Lignocellulosic ethanol** (variant `lignocellulosic`): SRC-2's design; not at commercial
  scale (SRC-1 p. 4), and pretreatment, enzyme production and a solids boiler would triple the
  flowsheet.
- **Batch fermentation**: common in dry mills, but SRC-1's basis is continuous; a batch recipe
  would add a cycle without changing the year-average balance.
- **Ethylene hydration**: that is `ethanol-1`, fossil.

Assumptions: SRC-1's process of 2000 stands for the route; modern plants extract corn oil from
the syrup and run simultaneous saccharification and fermentation with higher solids, not
represented (open input).

## D-002 Capacity, hours and the corn feed (2026-11-19)

Decision: SRC-1's plant: 633 dry short tons of corn a day (Table 3), 23 927.5 kg/h dry, at 15 wt%
moisture 28 150 kg/h (S1, given; SRC-1's appendix rounds to 28 157 kg/h); 330 days on stream,
7920 h/a. The anhydrous ethanol follows: 8999.2 kg/h at 99.55 wt% (8959 kg/h of ethanol), 71 300 t/a.

Reason: SRC-1's 25 MMgal/a of fuel ethanol (95 vol% ethanol, 5 vol% gasoline) is 23.75 MMgal of
pure ethanol at 68 F (its appendix: 23 746 631 gal/a, 8959 kg/h at 0.7894 kg/L), 113.7 gal per dry
ton of its 633 dry tons a day (p. 2 rounds it to 114); keeping the source's corn rate keeps every
other number of SRC-1 on its basis. A larger plant (modern dry mills are often 100 MMgal/a
and more) scales the flows, not the design.

## D-003 Product, boundary and registry (2026-11-19)

Decision: the product is anhydrous ethanol, at least 99.5 wt% (modelled 99.55 wt%, the rest
water), undenatured, at the plant gate to storage (S22), registry slug `ethanol`. The
denaturing with 5 vol% gasoline at the load-out (SRC-1 p. 7) and the storage are outside the
boundary. The co-product DDGS has the new registry slug `ddgs`, the corn `corn-grain`.

Reason: the denaturant is a blend, not a process step, and a fossil gasoline input in the
dataset would mix the product's carbon; the anhydrous ethanol is what `bio-ethylene-1` (which
links it since process-library#635) and other consumers would link to. ASTM or EN fuel-ethanol
specifications were not read (licensed); 99.5 wt% is SRC-2's product, SRC-1 says more than 99 wt%.

## D-004 Components (2026-11-19)

Decision: corn as SRC-1's three-part composition, lumped (`process/materials.yaml`): STARCH,
NFS (suspended non-fermentables: fibre, protein, oil) and NFD (dissolved non-fermentables), each
with the nominal formula of an anhydrohexose unit C6H10O5, as `kraft-pulp-1` does for wood;
glucose, ethanol, glycerol, acetic acid, biogenic CO2 (CO2B, from the corn) apart from fossil CO2
(the burner's), methane, oxygen and nitrogen. Yeast, enzymes, urea, lime, sulfuric acid and
caustic are not components (L-3); their purchased amounts (SRC-1's appendix) are in the LCI as
consumables (D-012).

Reason: SRC-1's model itself uses the simplified composition (p. 2). The nominal formula keeps
the elements balanced; it misstates the protein's nitrogen and the oil's lower oxygen, which only
matters for the DDGS's elemental composition (L-2).

## D-005 Conversion: hydrolysis and fermentation (2026-11-19)

Decision: conversion reactors (`process/reactions.yaml`):
- R202, starch hydrolysis HYD (STARCH + H2O -> GLC), 0.99 of the starch (ASSUMED: SRC-1 p. 10
  says essentially all of it; 1 % left to the DDGS);
- R301, fermentation FERM (GLC -> 2 ETOH + 2 CO2B) at 0.9416 of the glucose and the by-product
  reaction GLYC (2 GLC + H2O -> 2 GLY + HAC + ETOH + 2 CO2B) at 0.03 (ASSUMED); 2.84 % of the
  glucose is left unfermented to the DDGS.

FERM's conversion is **calibrated** so the ethanol is SRC-1's stated mass rate: 8959 kg/h of
ethanol in S22 (SRC-1 appendix, PDF p. 41: 8959 kg/h of pure ethanol, 23 746 631 gal/a at 68 F
and 0.7894 kg/L) from 23 927.5 kg/h of dry corn, 113.67 gal per dry short ton on the source's
68 F basis (US gal of 3.785 L), against 113.68 in SRC-1's appendix and the rounded 114 of its
p. 2. GLYC is a net bookkeeping reaction that
balances the elements and the yeast's redox (acetate's NADH reoxidised by glycerol formation);
its share is ASSUMED: no open source of the glycerol yield was read; SRC-1 Table 2 counts
glycerol among the DDG's 6 % "other". Heats of reaction from formation enthalpies (SRC-3, the
glucose's from SRC-4, ASSUMED): FERM -70.0 MJ per kmol of glucose, GLYC -58.9 MJ per kmol.

The fermentors' heat, 1903 kW (Q7), is these heats at the extents (96.55 and 1.54 kmol/h), in and
out at 305 K, given by hand: core has no heat capacities of the lumped corn components, so the
conversion step cannot write its duty (L-1). Yeast growth (a few per cent of the sugar) is
lumped into the unfermented glucose (L-3).

Rejected: kinetic fermentation models (Monod, product inhibition): no open parameters for this
plant's yeast were read, and the year-average balance needs only the conversion.

## D-006 Fermentation off-gas, scrubber, beer and water balance (2026-11-19)

Decision:
- V301 (beer well and degasser) takes all the CO2 to the off-gas with the beer's vapours, 2.4 %
  of the ethanol and 0.225 % of the water (ASSUMED: gas saturated at 307 K, about 2.3 and 5.1 kPa
  partial pressure over a 9 wt% beer, with an ethanol activity coefficient of about 4.5,
  ASSUMED). All the CO2 leaving here simplifies SRC-1's degassing of the heated beer.
- A301 (CO2 scrubber) recovers 99 % of the off-gas's ethanol into the scrubber liquor (as SRC-2
  p. 46), which joins the beer to the beer column; the vent leaves saturated with water at
  305.15 K (ASSUMED, the fermentors' 32 C): 4.76 kPa (IAPWS-95, SRC-3), y(H2O) 0.047, which is
  1.85 % of the water entering the scrubber.
- **Design specification `beer`**: the scrubber's make-up water S12 is solved so the degassed
  beer S11 holds 9 wt% ethanol (SRC-1 p. 7): 9270.5 kg/h. SRC-1's plant discharges no liquid and
  takes make-up water only for the cooling tower and the scrubber, so this make-up closes the
  water balance: the water leaves with the dryer's exhaust and the DDGS.
- **Design specification `backset`**: X502's backset share is solved so the backset is 15 % of
  the mash (S25 per S7, mass): 0.2172 of the thin stillage. SRC-1 says 15 % by volume; by mass
  ASSUMED (similar densities).

Check against the source: the make-up the zero-discharge balance needs, 9.27 t/h (1.030 kg per
kg of ethanol), is 4.0 % above SRC-1's own make-up water, 8910 kg/h (appendix operating-cost
sheet, PDF p. 41), on the same corn and ethanol rates. It is more than a CO2 scrubber alone needs;
in a real plant part of the water enters as the jet cooker's live steam and as the
cleaning-in-place water, which this flowsheet does not carry (the cooking steam is an energy
stream, L-4). The water balance itself is the result, not the split of its inputs.

## D-007 Distillation and dehydration (2026-11-19)

Decision: specified component recoveries (no rigorous VLE; L-1):
- C401 beer column: 99.5 % of the ethanol and 12.15 % of the water to the overhead vapour,
  which is then 45.3 wt% ethanol (SRC-1: 45 wt%); the whole stillage holds 0.05 wt% ethanol
  (SRC-1: below 0.1 wt%); everything else to the stillage.
- C402 rectifier and stripper: 99.93 % of the ethanol and 9.6 % of the water to the overhead,
  91.2 wt% ethanol (SRC-1: 91 wt%); the stripper bottoms (0.08 wt% ethanol) go back to the slurry
  tank (SRC-1 p. 7).
- D401 molecular sieves: 96.5 % of the water adsorbed (SRC-2: 95 %) and 24.4 % of the ethanol
  to the regenerate, so the regenerate is 72 wt% ethanol (SRC-2: about 72 wt%) and the product
  99.55 wt%; the regenerate back to C402.

Reason: the shares are chosen so each stream has SRC-1's stated composition; they were set by
hand in two passes from the propagated balance (the values are inputs, not fits by a script).
The product's purity follows from the sieve's water share. The reflux, stages and pressures of
the columns are not designed here (SRC-2 gives 2 atm overhead on its beer column and a molar
reflux of 3.5 on its rectifier, for a more dilute beer).

## D-008 Stillage, evaporator, dryer and DDGS (2026-11-19)

Decision:
- S501 decanters: 95 % of the suspended solids and the residual starch to the wet cake, and
  11.3 % of the liquid (all its solutes alike), so the wet cake is 34.7 wt% solids (SRC-1: 35).
- X502 splits the thin stillage: the backset by the specification (D-006), the rest to E501.
- E501 evaporator: 95.3 % of the water, all the ethanol and half the acetic acid (ASSUMED) to
  the condensate, which goes back to the slurry tank; the syrup is 55.3 wt% solids (SRC-1: 55).
- R601 burner and D601 dryer: the natural gas burnt completely with 10 % excess oxygen
  (ASSUMED); its heat (lower heating value, 9.28 MW, Q9) goes to the dryer, the conversion duty
  cheme calculates from S32, S33 and S34 at 298.15 K; core's dryer model
  takes the water, ethanol and acetic acid off to 9 wt% moisture in the DDGS (SRC-1); the flue gas
  joins the dryer's vapour in the exhaust.
- The grain-cleaning trash (0.3 % of the corn, SRC-1 p. 6) is landfilled.

Deviation from SRC-1: SRC-1 evaporates the whole stillage partly in the first three effects
before the decanter; here the decanter takes the whole stillage and the evaporator only the
thin stillage. The balance of solids and water is the same; the evaporator's arrangement is a
basic-engineering choice.

Checks: the dryer evaporates 10.7 t/h with 9.28 MW, 3.1 MJ per kg of water, plausible for a
direct-fired rotary dryer (latent heat about 2.3 MJ/kg plus the exhaust's losses); the DDGS,
8823 kg/h at 9 wt% moisture (0.980 kg per kg of the 99.55 wt% product), is 4.2 % below SRC-1's
9205 kg/h (appendix operating-cost sheet, PDF p. 41; Table 2's 243.6 short tons a day is the same
9208 kg/h) on the same 8959 kg/h of pure ethanol: yeast cell mass and the enzymes, urea and lime
that go to the DDGS are not in the balance (L-3). Per kg of the product the shortfall against
SRC-1's 1.027 kg per kg of pure ethanol is 4.6 % (benchmarks/bioethanol.yaml), the difference
being the product's 0.45 wt% water. The fermentation CO2, 8633 kg/h, is SRC-1's 8621 kg/h within
0.2 %.

## D-009 Utilities and energy (2026-11-19)

Decision:
- **Steam** (SRC-1's appendix operating-cost sheet, PDF p. 41): 27 681 kg/h of '150 PSI' steam,
  read as 150 psig, 1135.5 kPa(a) (ASSUMED: gauge, the US convention for steam mains), MP steam
  condensing at 458.63 K with 1994.5 kJ/kg (SRC-3): 15 336 kW, 1.704 kWh per kg of ethanol. Split
  ASSUMED: 25 % to cooking (Q1 2013 kW to the liquefaction R201 and Q1B 1821 kW to the jet
  cooker R202, by their temperature rises), 75 % (Q2, 11 502 kW) to the beer column, evaporator
  and sieve superheater (SRC-1 p. 24: distillation is the main steam user). **Open since 2026-12-16:**
  the 75 % share is below what the two columns alone need by an enthalpy balance (D-018 row 1,
  I-001, critical): the beer column alone takes 9 317 to 12 600 kW against Q2's 11 502 kW, and the two
  columns together at least 15 782 kW against the plant's entire 15 336 kW of steam. The shares
  here are not changed; read D-018 before using them. Table 8's $0.085 per
  gallon at $4.50 per 1000 lb would give 27 045 kg/h, 2.3 % less; the appendix states the flow
  itself (at $0.087 per gallon), so it is used.
- **Natural gas** (SRC-1's appendix, PDF p. 41): 2 459 386 cal/s, 35.1341 million Btu/h priced at
  $2.95 per million Btu, 10.30 MW, read as the higher heating value (ASSUMED: US gas is sold per
  million Btu HHV); at methane's 890.59 MJ/kmol HHV (SRC-3 formation enthalpies) 41.62 kmol/h as
  methane (ASSUMED), 667.75 kg/h (S32), 9.28 MW lower heating value (Q9). Read as a lower heating
  value it would be 46.2 kmol/h, 11 % more. Table 8's $0.038 per gallon at $2.95 per 1000 ft3 gives
  48.60 kmol/h, 17 % more than the appendix: the two disagree inside SRC-1 (the appendix's own cost
  is $0.033 per gallon), and the appendix states the rate itself, so it is used.
- **Power** (SRC-1 p. 24): 2090 kW by SRC-1's shares, 8 % grain handling (Q3, Z101), 7 %
  fermentation (Q4, R301), 53 % solids separation, evaporation and drying (Q5, S501), the
  remaining 32 % (Q6) put on C401 for the rest of the plant. The appendix states 2042 kW, 2.3 %
  less; p. 24's figure is kept because the area shares are given on it.
- **Cooling water** at 298/308 K (ASSUMED), 13 981 kW in all (1.554 kWh per kg of ethanol): the
  fermentors' heat Q7 (1903 kW, D-005); the product condenser and cooler Q8 (2436 kW, by hand:
  8959 kg/h of ethanol condensed at its boiling point, 849.6 kJ/kg, and cooled to 308.15 K,
  117.9 kJ/kg, SRC-3, plus its 40 kg/h of water; the sieve vapour's superheat is not counted); and
  Q11 (9642 kW), the rest of SRC-1's cooling-tower water: 1 040 224 kg/h (appendix, PDF p. 41) over
  the ASSUMED 10 K range is 12 078 kW, less Q8. Q11 stands for the evaporator's final condenser,
  the column and sieve-regenerate condensers and the mash and beer coolers (SRC-1 p. 24:
  distillation and syrup concentration use the most cooling water); it is drawn on the evaporator
  E501, the largest user, because the flowsheet does not split it. SRC-1 cools the fermentors with
  well water (270 390 kg/h at 60 F, which Q7 warms by 6.1 K); here the fermentors' heat goes to the
  same cooling water. The mash's cooling from 60 to 32 C before the fermentors (S8, about 3 MW) is
  part of SRC-1's heat recovery against the beer and of its cooling water, not a separate stream.
- The rectifier's overhead is condensed in the evaporator (SRC-1 p. 7): the energy stream Q10
  from C402 to E501 shows the heat transfer without a duty (not quantified, L-4).
- Heat recovery between the mash, the beer and the stillage (SRC-1 p. 7) is not modelled: the
  temperatures are given at the points SRC-1 states, without exchangers between them (L-4).

The steam, natural gas and cooling water are SRC-1's stated rates; what is ASSUMED is how they
are read (150 psi as gauge, the gas's Btu as HHV, the cooling water's 10 K range): read the other
way, the steam heat is 0.7 % higher, the gas 11 % higher, and a 5.6 K range would cut the
cooling-tower heat to 6.7 MW.

## D-010 Recycles and convergence (2026-11-19)

Decision: four recycles converged by cheme at their tears (`tears:`, Wegstein, tolerance
0.001 kg/h absolute, 1e-6 relative): the backset S25, the evaporator condensate S27, the
stripper bottoms S20 and the sieve regenerate S18, with the two design specifications (D-006)
solved together. Every component has an exit: the water and the volatiles through the dryer
and the vent, the solids through the DDGS, the ethanol through the product.

## D-011 Hazards and emissions (2026-11-19)

Reasoned at the concept stage, for the P&ID and HAZOP stage:
- **Ethanol**: a flammable liquid (flash point near ambient temperature, wide flammable range in
  air); the distillation, sieve, product condenser and storage areas are hazardous areas, the
  storage with inerted or floating-roof tanks; the 12 days' storage (SRC-1) is outside the
  boundary but sets the site's inventory.
- **CO2 in the fermentation area**: the fermentors and the beer well release about 8.7 t/h of
  CO2; confined spaces (fermentor entry, the cellar, pits) are an asphyxiation hazard; the vent
  is elevated and the fermentors are entered only after ventilation and gas testing.
- **Grain dust**: the receiving, cleaning and hammer-mill area is a combustible-dust explosion
  hazard (dust collection, explosion venting or suppression, ignition-source control).
- **The dryer**: a fire hazard (DDGS fires in the dryer and in the cooling and storage of hot
  DDGS); the exhaust carries VOC and particulates, which a real plant treats in a thermal
  oxidiser (not modelled; an emission exclusion of the LCA).
- **Natural gas burner**: the usual burner management (purge, flame failure trip).
- **No exothermic batch**: the fermentation is continuous and releases about 1.9 MW, removed by
  external coolers; a cooling failure warms the beer slowly (the yeast slows and dies above
  about 40 C), not a runaway; core's reactor-hazard screening applies to batch and semi-batch
  reactors and is not used.
- **Contamination**: bacterial infection of the fermentors lowers the yield (lactic and acetic
  acid); cleaning-in-place with caustic, not in the flowsheet.

Emissions not estimated (`lca/lca.yaml` `emission_exclusions`): the dryer's other VOC,
particulates, CO and NOx; the fermentation off-gas's trace volatiles (acetaldehyde); the mash
tanks' and the ethanol storage's vents.

## D-012 Preliminary gate-to-gate LCI (2026-11-19)

Decision: `lca/lca.yaml`, functional unit 1 kg of anhydrous ethanol (S22), cradle-to-gate
boundary key with the purchased inputs open. Linked (`lca/mappings.yaml`): the natural gas by
mass (the shared unit proxy, as `kraft-pulp-1`), the MP steam as heat delivered (kWh), the power
to the shared electricity entry; the cooling water links the library's cooling tower by its
registry slug; the scrubber's make-up water links the shared `water` entry, which is deionised
water: a conservative proxy for the process water a scrubber needs, until the shared vocabulary
has a process-water entry.

The purchased chemicals are consumables with SRC-1's amounts (appendix operating-cost sheet, PDF
p. 41, per hour on the same 8959 kg/h of pure ethanol, times 7920 h): caustic for cleaning-in-place
147 kg/h, alpha-amylase 20, glucoamylase 29, sulfuric acid 58, lime 35, urea 58 and yeast
6 kg/h, together 353 kg/h, 39 g per kg of ethanol. The caustic links chlor-alkali-1's 50 wt-%
caustic soda, the acid sulfuric-acid-1's 98.5 wt% acid, the lime lime-1's quicklime and the urea
urea-1's prilled urea, each kg for kg (ASSUMED: SRC-1 states neither the strengths nor quick or
hydrated lime). They end in the DDGS or, the caustic, are neutralised inside the zero-discharge
plant; they are not in the flowsheet's balance (L-3), so no disposal is written.

Gaps of the Atlas build (`build_lci.py --strict`, `lci/gaps.json`): the corn (no library producer;
the dominant burden, with its field N2O and land use), the two enzymes and the yeast (no library
producer or shared entry), the trash's landfill, and the ethanol and acetic acid emitted to air,
which have no biosphere3 flow identity in the shared vocabulary.

The vent's mash template lists the lumped solids, glucose and glycerol at 0 kg; the shared
`lci/mappings.yaml` records them as declared zeros under `pass_through` (as chlor-alkali-1's), and
the burner's methane (0 kg at complete combustion) is mapped as fossil methane to air.

Carbon: the corn's carbon is biogenic (`carbon_accounting`, the corn, the ethanol, the DDGS and
the trash biogenic), the fermentation CO2 (CO2B, 0.959 kg per kg of ethanol) a biogenic
emission, the dryer's CO2 from natural gas (0.204 kg per kg) fossil. Ethanol and acetic acid in
the exhaust and the vent are biogenic emissions without a GWP factor in the screening method.

Allocation between ethanol and DDGS by the library hierarchy (docs/system-model.md): no
physical relationship (DDGS is a feed, not a fuel), so the WBCSD rule: SRC-1's DDG price and its
20 % share of the income give ethanol a price per kg about 3.9 times the DDGS's, below 5, so mass
allocation: 50.5 % ethanol, 49.5 % DDGS. For comparison (not used): economic at SRC-1's income
split 0.80 / 0.20; the EU's energy allocation for biofuels would need the DDGS's heating value.

The screening result (lca/results.md) counts only what the open profile characterises: the
fossil CO2 of the dryer (0.103 kg CO2-eq per kg after allocation); the steam, the power, the
chemicals and the corn are gaps there, so it is far below a cradle-to-gate footprint.

## D-013 DWSIM model of the rectifier: scope, status, and what it is not (2026-12-16)

Decision: `process/simulation.yaml` runs a DWSIM model of **one unit only, the rectifier and
stripper C402**. It is run with `cheme process simulate --check` and never `--fill`: it fills no plant
value and no sourced number was changed. Everything upstream of the rectifier is **not simulated and
not checked**: milling, cooking, saccharification, fermentation, the CO2 scrubber, the stillage,
evaporator and dryer section, and the beer column (D-016). The molecular sieve is out (D-017). The
`steam` KPI (1.70 kWh per kg of ethanol, 27 681 kg/h of steam) includes cooking (Q1, Q1B) and the
evaporator, which are NOT checked, wherever it appears.

**Status of the file, stated plainly.** This is **not** an ADR 0110 labelled cross-check, and the entry
does not claim ADR 0110 compliance. ADR 0110's cross-check is `process/simulation.<label>.yaml` with a
generated run record. `cheme process crosscheck` does not exist in the pinned core 1.17.0 (checked
with `cheme process --help`, which lists build, streams, reactors, simulate and others, no
crosscheck), so that mechanism was unavailable, and core cannot consume the labelled form yet. The
committed file is plain `process/simulation.yaml`, which **is the plant's simulation selection** and
the slot `cheme process simulate --fill` would use to overwrite plant values: **`--fill` must never be
run against it** (a YAML comment is all that stops it). Consequences: (1) there is no
`process/simulation-run.json`, which every other simulated plant in the library commits, so the
6 465.24 kW and 15 083.1 kW of D-015 are hand-copied from `--check` into this file, the design basis
and the equipment list, with no fingerprinted record: re-run `cheme process simulate --check` to
reproduce them; (2) `cheme maturity` now derives C-402 as `equilibrium-stage, predictive, sourced`
(it was `stream-values, specified, sourced`), for a column whose stage count, feed stages and reflux
are admittedly ASSUMED tuning variables: **that line claims more than the entry supports** and is
read as "a simulation selection exists", not as a predictive column design. `--check` reports 6
infos (`cheme.process-sim-run-missing`, and S19 temperature and pressure, S20 temperature and
pressure and Q10's duty "simulated, not filled") and one warning (S19 composition, x(H2O) 0.1971
simulated against 0.1982 calculated, 0.0011 mole fraction).

Two additions to `process/flowsheet.yaml`, both new values and no change to a sourced one: the
temperature and pressure of S16 and S18 (`assumed`, D-015). The source states neither, and DWSIM
needs a feed state; adding a value where the design has none is not a change to a design value, but
the one chosen for S16 is the optimistic end of a one-sided sensitivity (D-015). The beer column's
step C401 is excluded (D-016), so the flowsheet was not restructured. An independent estimate that
shares no code with DWSIM is `scripts/separation_train_check.py` (`cheme run
scripts/separation_train_check.py`); the flowsheet does not cite it (ADR 0027 does not apply).

Maintenance: DWSIM is not this plant's primary simulator (the values come from `cheme process
propagate`); there is no Aspen model. ADR 0113's default stands for a plant with no simulator, and
this file only checks.

## D-014 Property model and the azeotrope (2026-12-16)

Decision: NRTL with an ideal-gas vapour (`property_package: NRTL`; the route's benchmarked range
claims ethanol and water). The entry itself recorded no model (`property_method` is a placeholder,
L-1). Interaction parameters are DWSIM's own; none is copied into this repository, and the independent
script reads thermo's ChemSep set at run time.

Azeotrope check, at 101.325 kPa: DWSIM's NRTL puts it at about 0.875 mol fraction of ethanol
(bracketed by flashes at the boiling point: the vapour is richer in ethanol at 0.86, 0.8632 against
0.8589, and poorer by 0.88, within 0.001; the value is read from that bracket, not a fit); thermo's
ChemSep NRTL gives 0.876 (94.7 wt%, 351.33 K); the reference is about 0.894 (95.6 wt%), which is
**ASSUMED from general knowledge: no source was read for it and it has no SRC-n** (see the note under
the source register). **Both models put the azeotrope about 0.02 mol fraction below that reference.** Judgement: the run reproduces the azeotrope
qualitatively and misses it by 0.02 mol fraction. That is usable for the rectifier, whose product
(0.80 mol, 91 wt%) lies below it, but a lower azeotrope puts the product closer to the pinch, so
the reflux and reboiler duty it gives are on the high side of the truth (a lower azeotrope does raise
the reflux and duty; and it barely moves with pressure, 0.8758 at 101.3 kPa and 0.8727 at 220 kPa in
the independent model, so the 2 bar operation does not rescue it); and it is useless for the
step beyond the azeotrope, which is not simulated (D-017). This is a property-data difference
(I-002), not a finding about the published design.

## D-015 The rectifier run and its tuning variables (2026-12-16)

Decision: `distillation_column` C402, total condenser, two feeds (S16 vapour, S18 liquid), bottoms
fixed at the flowsheet's S20 flow (10 794.5 kg/h). The source gives no stage count, feed stage,
pressure or reflux, so these are ASSUMED and are the tuning variables: **20 stages (condenser
included), feeds S18 on stage 6 and S16 on stage 14, reflux ratio 3.5, condenser 200 kPa(a), reboiler
220 kPa(a)**. S16 enters as vapour at 388 K and 210 kPa (0.77 K above its dew point, 387.23 K, from
thermo NRTL) and S18 as a liquid at 313.15 K and 210 kPa (flowsheet additions, ASSUMED). DWSIM's
own run gives, for the committed 20 stages: reboiler 6 465.24 kW, condenser 15 083.1 kW, top
x(ETOH) 0.8029 against the flowsheet's 0.8018, bottoms ethanol 2.2e-6 against 3.0e-4, bottom stream
396.434 K (pure-water saturation at 220 kPa is about 396.4 K).

**Stage count: DWSIM needs 16, the committed model keeps 20.** At the committed reflux of 3.5, 16 stages
with the feeds on 11 and 5 converge and meet the split to the tool's tolerance (no deviation finding;
S19 x(ETOH) 0.8009, S20 ethanol 4.9e-4 against 3.0e-4; reboiler 6 394.14 kW, condenser 15 057.8 kW);
15 stages (feeds 10 and 5) just miss (S19 0.7980, a deviation finding; reboiler 6 522.72 kW). So the
requirement at reflux 3.5 is 16 total stages, a total condenser, 14 trays and a reboiler, **15
equilibrium stages against the independent McCabe-Thiele 12** (D-018 row 5). 20 is kept for a stated
reason, not by default: the 16-stage solution (and an 18-stage one, feeds 13 and 6) carries stream
temperatures that disagree with the thermo check and with the 20-stage run (top 371.9 K against
370.0 K, bottom 391.9 K against 396.4 K, 4.5 K below the saturation temperature of a bottoms that is
99.95 mol% water), and 17 and 19 stages do not converge (mass-balance tolerance on ethanol). I have
no explanation for that, so the reproducible, internally consistent point is the 20-stage one, and
the four idle stages are disclosed rather than hidden: the **bottoms are fixed by flow, with a flow
spec there is no feedback to stop over-refining**, which is why the 20-stage bottoms come out at 2e-6
and nothing told the author the extra stages were idle (D-018 row 7).

Tuning history (every attempt): 40 stages, feeds 30 and 28, reflux 3.5, bottoms specified as
0.0003 mole fraction ethanol: **did not converge** ("Solver reached the maximum number of iterations
without converging"); 20 stages, feeds 14 and 6, reflux 3.5, bottoms by flow: converged (the numbers
above); **16 stages, feeds 11 and 5, and the reflux cut to 3.15 in the same step**: converged,
reboiler 5 353 kW, but the bottoms held 0.0014 mole fraction ethanol (the flowsheet's 0.0003). That
trial changed two variables at once, so it did **not** show that 16 stages fail; the 16-stage run at
the committed reflux of 3.5 (above) does meet the split. The same 20 stages and reflux 3.5 with the
bottoms given as 0.0003 mole fraction of ethanol: **did not converge** (the same message). So a flow
spec was used for the bottoms. The product purities and the bottoms loss of the 20-stage run **follow
from the tuning variables and are NOT a check**. 3.5 is SRC-2's reflux for a different, more dilute
rectifier (p. 46) and is used as a starting value only. DWSIM gave no minimum reflux for a rigorous
column. On the 20 stages, reflux 2.6 misses the split marginally (S19 0.8004 against 0.8018, a
deviation finding).

**Circularity of the S16 feed state (material, one-sided).** DWSIM needs a feed state and the
flowsheet had none, so S16's 388 K and 210 kPa were added as ASSUMED. The feed state comes from the
same NRTL family as the run: the dew point 387.23 K is the independent thermo model's. The chosen
value is the one that minimises the answer, and the sensitivity is not symmetric. Upward it is
harmless: 393 K moves the reboiler by -0.81 % (6 412.97 kW) and 398 K by -1.62 % (6 360.56 kW), the
condenser by 0.00 % at both (it is pinned by (R+1)·D·lambda, D being fixed by the bottoms flow).
Downward it is not: at 385 K the feed carries liquid and the reboiler jumps to **8 812.13 kW, +36.3 %**
(383 K: 10 241.8 kW, +58 %) and from 382 K down (also at 380 K and at the bubble point) the column does
**not converge**. The duty is in effect a step function of whether the feed is wholly vapour, and 388 K
is perched 0.77 K from the step, on the low-duty side. 6 465 kW is therefore the **optimistic end** of the
band, not a central value; the reboiler of C-402 is 6.5 MW only if S16 reaches the rectifier as vapour
at or above its dew point.

**Condenser basis.** The committed run has `condenser: total`: the distillate is a saturated liquid at
370 K. But S19 is the "Rectifier overhead **vapour**" going to the vapour-phase molecular sieve, and
SRC-1 has the overhead condensed in the evaporator for the reflux. In the arrangement this entry
describes only the reflux is condensed and the product leaves as vapour. **15 083.1 kW therefore
includes the condensation of the product (D·lambda) and is not the cooling duty of that arrangement;**
one part in R+1 = 4.5 of it, about 3 350 kW on DWSIM's own enthalpies (3 555 kW is thermo's D·lambda,
22.2 % of its 15 998 kW), condenses product that is not condensed there. The condenser duty of the
described arrangement is R/(R+1) of the figure: about **11 730 kW** (DWSIM basis; 12 443 kW by the
thermo balance), and anything sized from 15 083 kW, the cooling water and Q10 included, is about 22 %
(3.4 MW) high. The reboiler is unaffected (the enthalpy moves to the distillate). `condenser: partial`
with a vapour distillate was tried and cannot be run: core 1.17.0 needs three outlet ports (vapour,
distillate, bottoms) for a partial condenser ("outlets must name each connected outlet port once as
vapor and distillate and bottoms"), C402 has two, and the flowsheet was not restructured. S19 carries
no formal `phase` key, so the flowsheet does not pin the phase; the inconsistency is with this
entry's prose and with `process.yaml` ("vapour-phase molecular sieves").

## D-016 The beer column is not in the committed model (2026-12-16)

Decision: C401 is `exclude`d. The binding reason is the solid phase: its feed S15 carries 7 wt% of
lumped solids (STARCH, NFS, NFD: 0.96 mol%, the six minor components together 1.15 mol%), and core
refuses a solid component in a simulation (`cheme.process-sim-solid`: "component NFS/STARCH is a
solid: the simulation has no solid phase"). There is no way in core 1.17.0 to leave a component out of
a step (the `exclude` key lists steps, there is no component-exclusion key; an earlier draft cited an
ADR 0114 `EXCLUDE_LIMIT` / `exclude_components` that the pinned core does not have). Including C401
would also demand an ASSUMED temperature and pressure on S15 (`cheme.process-sim-feed-incomplete`) and
a choice of which port is the distillate (`cheme.process-sim-spec`): two further assumed values. A
secondary reason: the step carries two energy streams, Q2 (steam) and Q6 (power), and Q6 has no
column role: it is "power to the rest of the plant" parked on C401, a bookkeeping artefact and not a
property of the column, which I-005 proposes to fix. The rigorous column (`distillation_column`,
`condenser: none`, feed on stage 1) represents a beer column, which a shortcut column does not.

Not reproducible from this entry, not published as a check: a scratch copy with the solids replaced
by water by mass, the feed at 363 K (ASSUMED) and 205 kPa, 12 stages, condenser none, bottoms 2.2e-4
mole fraction ethanol, converged: **reboiler 12 600 kW**, overhead 18 546 kg/h at 0.268 mol fraction
(the flowsheet's S16: 19 794 kg/h at 0.245). The same products by enthalpy balance alone (the
script, thermo NRTL, no column model): 11 850 kW with the feed at 363 K, 9 317 kW with the feed at
its bubble point (386.8 K), 18 410 kW with the feed at 305 K (205 kPa). The 12 600 kW is the single
largest input to the sizing recommendation (D-018 row 1) and no committed file reproduces it; its
basis (solids as water by mass, 363 K, 205 kPa, 12 stages, bottoms 2.2e-4) is therefore repeated in
the C-401 equipment note. The beer-column enthalpy balance is the solid leg: 9 386 kW by an
independent re-computation against the entry's 9 317 kW (+0.7 %). The two sources agree within 6 %
(different overhead). The feed temperature, pressure and the stage count are not in the source.

## D-017 Dehydration is excluded (2026-12-16)

Decision: the vapour-phase molecular sieve D401 and its regenerate are `exclude`d: DWSIM has no
adsorption unit, and a specified split would test nothing. The ethanol-water azeotrope is therefore
the hard limit of the simulated train: it can reach about 0.80 mol (91 wt%), and the 99.55 wt% product
is not simulated. The regenerate S18 (flowsheet value) is a feed of the model. E402 (product cooler)
is excluded with it.

## D-018 Differences and their ADR 0113 classification (2026-12-16)

Critical units: C-401 and C-402 (their steam is the plant's steam demand and the LCI's heat). The
plant is **not final** while these are open.

| # | quantity | published or first value | other value(s) | class | open question |
|---|---|---|---|---|---|
| 1 | column steam against Q2 (C-401 and C-402) | Q2 11 502 kW (ASSUMED 75 % of 15 336 kW, shared with the evaporator and the sieve superheater, D-009) | beer column alone: 9 317 kW (feed at bubble point) to 11 850 kW (363 K) by enthalpy balance, 12 600 kW DWSIM (derived feed, D-016); rectifier reboiler 6 465 kW DWSIM at reflux 3.5 (the ASSUMED reflux), 7 224 kW by enthalpy balance. Floor 9 317 + 6 465 = **15 782 kW, which already exceeds the plant's entire MP steam, 27 681 kg/h at 1 994.5 kJ/kg = 15 336 kW** (by 446 kW, 2.9 %), leaving nothing for liquefaction, cooking, the evaporator or the sieve superheater; sizing figure 12 600 + 7 224 = 19 824 kW (129 % of the plant total) | model choice (the entry's hand balance has no energy model of the columns, and models no heat integration, L-1, L-4) | I-001 |
| 2 | rectifier reboiler at reflux 3.5 | 7 224 kW (enthalpy balance, thermo) | 6 465 kW (DWSIM), -10 %; optimistic end of the S16 feed-state band (row 8) | property data (enthalpies and heats of vaporisation of two NRTL implementations) | I-002 |
| 3 | rectifier condenser at reflux 3.5 | 15 998 kW (thermo) | 15 083 kW (DWSIM), -6 %; Q10 itself has no published value | property data | I-002 |
| 4 | azeotrope at 101.325 kPa | about 0.894 mol: **ASSUMED from general knowledge, no source read** | 0.875 (DWSIM), 0.876 (thermo) | property data | I-002 |
| 5 | stages for the split at reflux 3.5 | 12 theoretical, independent McCabe-Thiele stepping at reflux 3.5 itself (constant molar overflow, thermo NRTL) | DWSIM needs 16 total (condenser, 14 trays, reboiler = 15 equilibrium stages), the committed model has 20 (D-015): 25 % above the McCabe-Thiele 12 | model choice: constant molar overflow on a wide-boiling, strongly non-ideal binary, and non-optimal feed placement. Not a tool artefact (DWSIM's azeotrope 0.875 against thermo's 0.876 and its 396.434 K bottom against pure-water saturation at 220 kPa of about 396.4 K agree with the VLE it was handed) and not a Murphree efficiency (the translator sets none; DWSIM runs at its equilibrium default) | I-003 |
| 6 | steam KPI of cooking and evaporation | Q1, Q1B 3 834 kW, evaporator part of Q2 | not simulated | not checked (no unit in the route) | I-004 |
| 7 | ethanol in the stripper bottoms S20 | 3.0e-4 mole fraction (flowsheet, calculated) | 2.2e-6 (DWSIM, 20 stages), 100 times lower; 4.9e-4 with 16 stages. **No yield consequence:** S20 runs `C402.btm -> M201.strip`, back to the slurry tank, so the ethanol is recycled, not lost | model choice: the bottoms are fixed by flow, so with a flow spec nothing stops over-refining; the four idle stages went unnoticed (D-015) | I-003 |
| 8 | feed state of S16 (388 K, ASSUMED) | the reboiler is 6 465 kW with S16 a wholly vapour feed | 8 812 kW (+36.3 %) at 385 K, the same feed 3 K lower; no convergence from 382 K down; -0.8 % at 393 K, -1.6 % at 398 K | assumption, circular (the feed state is from the same NRTL family as the run) and one-sided: 388 K is 0.77 K above the dew point of 387.23 K | I-001 |
| 9 | condenser basis of 15 083 kW | `condenser: total`, a liquid distillate | the arrangement the entry describes (vapour product to the sieve, only the reflux condensed) needs R/(R+1) of it, about 11 730 kW (DWSIM basis), 12 443 kW (thermo): the published figure is about 22 % (3.4 MW) high | convention (liquid against vapour distillate) | I-002 |

One difference of the convention class was found (row 9). Equipment is sized against the more
demanding value, both named in design-basis.yaml and in the equipment-list notes of C-401 and C-402
(12 600 + 7 224 = 19 824 kW, ADR 0113); no sourced value was replaced.

The floor is stated at the ASSUMED reflux of 3.5. At the minimum reflux of the independent estimate
(D-019, 1.76) the same enthalpy balance gives the rectifier a reboiler of 1 029 kW, so the sum would
then be 10.3 MW: the finding that the two columns alone exceed the plant's steam holds for any
reflux above about 3.2 (thermo) to 3.4 (DWSIM), not at every reflux. The only reconciliation that
remains below the plant total is the heat integration this entry does not model (I-001).

## D-019 Minimum reflux and the assumed reflux (2026-12-16)

The entry assumes **no reflux** for either column (D-007), so no assumed reflux is below a minimum.
**Withdrawn: the "minimum reflux of 2.42" of the first draft, and the 3.4 MW reboiler and the 12.7 MW
floor that followed from it.** It came from a bisection on a feasibility test that is not monotone: the
section under the saturated-vapour feed S16 had a negative vapour flow below a reflux of about 1.43
(V = -137 kmol/h at R 1.0) and the stage stepping ran straight through it, and it switched
operating lines where the liquid reached the feed composition, which is right only for a feed at its
bubble point. The feasible/infeasible answer flipped repeatedly with R (R 1.43 and 2.42 failed, R 2.0
and 2.45 passed) and the bisection returned an arbitrary flip point that depended on the number of
iterations. It is not published as an independent McCabe-Thiele minimum.

Re-derived (`scripts/separation_train_check.py`): constant molar overflow, two feeds (S18 above S16,
S16 a saturated vapour at 210 kPa, S18 at 313 K, q 1.137), thermo NRTL equilibrium curve. A reflux is
feasible when the vapour flow is positive in every section and the stage stepping, switching at the
operating-line intersection, reaches the S20 composition within 400 stages with the liquid
composition falling at every stage. The test is monotone on the scan grid R 0.05 to 30 (the script
checks and prints it), and the minimum is **about 1.76** (1.7573 on grids from 441 to 8801
points, the same with 400 or 20 000 stages): above the 1.43 vapour-flow bound, so a pinch of the
stepping sets it. It is a binary constant-molar-overflow estimate of the infinite-stage limit; DWSIM's
own minimum was not obtained (a rigorous column does not report one). The stage count at a given
reflux is the reproducible output: 12 stages at the committed 3.5 (D-018 row 5), on every grid. At
the committed 3.5, 1.99 times the CMO minimum, the independent estimate takes 12 stages and DWSIM
16; the minimum is not used to size anything.

SRC-2's 3.5 is for a different, more dilute column and is used as a starting value only (D-015).
A beer column has no reflux here.

## D-020 Independent checks of DWSIM (2026-12-16)

DWSIM's result was not taken as fact. The azeotrope was measured from its flashes (D-014) and
agrees with an independent model within 0.001. The rectifier duty at reflux 3.5 was reproduced by an
enthalpy balance to 10 % (reboiler) and 6 % (condenser), the residual being the two enthalpy
models. The beer-column enthalpy balance was recomputed independently to +0.7 % (9 386 kW against
the entry's 9 317 kW), the solid leg of D-018 row 1. The stage count was not reproduced: DWSIM needs
25 % more equilibrium stages than McCabe-Thiele (D-018 row 5), which constant molar overflow and
feed placement explain; the feed stages were guessed. What this does NOT establish: that any
published number is right; the beer column in DWSIM (scratch only); anything about cooking,
evaporation, the sieve, the 99.55 wt% product, solids, or the actual column hardware; that the
rectifier purities are a check (they follow from the assumed stages and reflux); **that the S16 feed
state is right (the 6 465 kW rests on an assumed vapour feed 0.77 K above its dew point, the
optimistic end of a one-sided band: +36 % at 3 K below, no convergence below 382 K, D-015)**; and the
cooling duty of the arrangement the entry describes (the 15 083 kW includes the product's
condensation, D-015).

## Method and dependency table

| step | status | basis |
|---|---|---|
| mass, component, element balances | done in cheme | cheme validate / process streams / propagate |
| starch hydrolysis, fermentation, combustion | done in cheme (conversion reactors), conversions calibrated or ASSUMED | D-005, D-008 |
| separators (degasser, scrubber, columns, sieves, decanter, evaporator) | done in cheme (`recovery:`), shares ASSUMED for SRC-1's compositions | D-006 to D-008 |
| dryer to 9 wt% moisture | done in cheme (dryer model) | D-008 |
| four recycles, two design specifications | done in cheme (tears, specs) | D-006, D-010 |
| steam, natural gas, power, cooling water | SRC-1's stated rates, split ASSUMED | D-009 |
| fermentation heat Q7, product condenser Q8, other cooling water Q11 | by hand (heats of reaction, latent and sensible heat, SRC-1's cooling water) | D-005, D-009 |
| burner heat Q9 | given as the LHV, reproduced by cheme's conversion duty | D-008, D-009 |
| LCI inventory | done; gaps: corn, enzymes, yeast, trash, ethanol and acetic acid to air | D-012 |

## Core features used (core 1.12.0)

- `reactor: conversion` with the reactions' `conversion` for the hydrolysis, the fermentation
  with its by-products and the burner.
- `recovery:` (ADR 0070) for the degasser, the scrubber, both columns, the sieves, the decanter and
  the evaporator; `split:` for the grain cleaning.
- `dryer:` (ADR 0057) with `residual_moisture` for the DDGS dryer, used here for a continuous
  dryer (its time and vessel terms are not used).
- `tears:` with Wegstein `convergence` (ADR 0060) for four recycles, and `specs:` (ADR 0070)
  varying a feed (the scrubber water, for a component fraction) and a splitter outlet (the
  backset, for a mass ratio).
- `lca.yaml` with `carbon_accounting` (biogenic content of the corn and the products), mass
  allocation, `emission_exclusions`.

## Core limits hit (each a candidate core issue)

- L-1: no property package covers corn mash, stillage, syrup or ethanol-water, and the lumped
  components have no heat capacities: no rigorous VLE for the columns, no enthalpies, so the
  conversion steps cannot write their duties (`cheme.process-duty`: missing liquid heat
  capacities) and the fermentation's and burner's heats are given by hand. The ethanol-water
  azeotrope is therefore a stated composition (91 wt%), not a calculated one.
- L-2: a lumped component has one nominal formula: the corn's protein (nitrogen) and oil cannot
  be represented together with an elemental balance unless each gets its own lumped component.
- L-3: no biomass (yeast cell) growth model with a nitrogen source: yeast growth, urea and the
  enzymes are not in the balance (their purchased amounts are LCI consumables, D-012).
- L-4: propagate's pass-through classes include no size-reduction class (`Grinding`,
  `Crushing`): the hammer mill is drawn as `TransportingMaterial`; a heat transfer between two
  steps (the rectifier's overhead into the evaporator) carries no duty unless given; heat
  recovery between process streams is not modelled.

## Open inputs

- The strengths of SRC-1's caustic and sulfuric acid and the kind of its lime (quick or hydrated),
  the cleaning-in-place water, and an open source of enzyme and yeast production for the LCI.
- A modern basis: corn oil extraction, higher-solids fermentation, a larger plant; sugarcane as
  a second entry.
- A rigorous ethanol-water distillation (reflux, stages, the beer column's pressure) and the
  heat integration of SRC-1 (evaporator heated by the rectifier).
- I-001 (D-018 row 1, critical, open): reconcile Q2 with the columns: the beer column's feed
  temperature and the heat recovery of SRC-1 (stillage against the beer), and the evaporator's and
  sieve superheater's share. Until then the columns' steam is not final; size against 19 824 kW (12 600 + 7 224 kW, the more
  demanding figures, ADR 0113). The columns alone need at least 15 782 kW (9 317 + 6 465 kW at the
  assumed reflux 3.5), more than the plant's entire MP steam of 15 336 kW (27 681 kg/h): the only
  reconciliation is heat integration, which is not modelled (L-4).
- I-002 (rows 2 to 4, open): ethanol-water interaction parameters fitted to measured VLE and
  enthalpy data, so the azeotrope agrees with a cited measured value (the 0.894 used as reference is
  ASSUMED from general knowledge, no source read) and the heats agree; then rerun. Also the condenser
  basis (D-018 row 9): a flowsheet with a vapour-distillate port so `condenser: partial` can run.
- I-003 (row 5, open): a rectifier design with stages and feed stages from a source, or from a
  tray-by-tray optimisation; the committed 20 stages are a tuning variable (DWSIM needs 16; the bottoms at 2e-6 against 3e-4 are
  the idle stages, D-018 row 7).
- I-004 (row 6, open): cooking and evaporation duties have no simulation; a hand check of SRC-1's
  steam split is needed.
- I-005: a solids-free feed to the beer column in the flowsheet (a liquor stream beside the solids)
  so a rigorous beer column can run from the committed files, with one energy stream per column.
- The corn's background (maize grain production), a process-water entry and biosphere identities
  for ethanol and acetic acid to air in the shared LCI vocabulary.
