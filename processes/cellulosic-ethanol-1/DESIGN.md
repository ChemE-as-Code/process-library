# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Fuel ethanol from corn stover (lignocellulosic ethanol), issue
ChemE-as-Code/process-library#1477, the library's entry for the open `lignocellulosic` variant
of the coverage item `bioethanol` (rank 32; the `corn-dry-mill` variant is `bioethanol-1`).
Concept stage: design basis, balanced BFD and PFD with three converged recycles, equipment list
and a preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-24): library `main` with the core pin b20bbcc (cheme-as-code 1.17).
Neighbours: `bioethanol-1` is corn dry-mill ethanol under the same registry slug `ethanol`;
`ethanol-1` is synthetic ethanol by ethylene hydration; `kraft-pulp-1` is the pattern for
lumped biomass components and for keeping biogenic and fossil CO2 apart; `biogas-1` and
`wwtp-adm1` are the library's anaerobic-digestion entries. Nothing in those folders is changed
by this work.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Humbird, D.; Davis, R.; Tao, L.; Kinchin, C.; Hsu, D.; Aden, A.; Schoen, P.; Lukas, J.; Olthof, B.; Worley, M.; Sexton, D.; Dudgeon, D. (2011) Process Design and Economics for Biochemical Conversion of Lignocellulosic Biomass to Ethanol: Dilute-Acid Pretreatment and Enzymatic Hydrolysis of Corn Stover. NREL/TP-5100-47764, May 2011, https://docs.nrel.gov/docs/fy11osti/47764.pdf | Section 3.1.2 and Table 30: 2205 dry US ton/day of stover delivered in bales at 20 wt% moisture, 104 167 kg/h as received; Table 4: the design feedstock composition (dry wt%) glucan 35.05, xylan 19.53, lignin 15.76, ash 4.93, acetate 1.81, protein 3.10, extractives 14.65, arabinan 2.38, galactan 1.43, mannan 0.60, sucrose 0.77; Section 3.2.2 and Table 5: dilute-acid pretreatment at 158 C and 5.5 atm with 22.1 mg H2SO4 per g dry biomass at 30 wt% solids, flash to atmospheric pressure, whole-slurry ammonia conditioning to pH 5 at 75 C; Table 6: the pretreatment conversions (glucan to glucose 9.9 %, xylan to xylose 90 %, xylan to furfural 5 %, acetate to acetic acid 100 %, lignin solubilised 5 %); Section 3.3.2 and Table 8: enzymatic hydrolysis at 48 C, 20 wt% total solids, 3.5 days, 20 mg protein per g cellulose; Table 9: glucan to glucose 90 %, to cellobiose 1.2 %, to oligomers 4.0 %; Section 3.4.2 and Tables 12 to 14: co-fermentation with recombinant Zymomonas mobilis at 32 C and 1 atm for 36 h, glucose to ethanol 95 %, to cell mass 2 %, to glycerol 0.4 %, to succinic acid 0.6 %, xylose to ethanol 85 %, to cell mass 1.9 %, to xylitol 4.6 %, to glycerol 0.3 %, to succinic acid 0.9 %, and 3 % of the sugar lost to lactic acid by contamination; Section 3.4.4, Table 18, Table 19 and Appendix C: cellulase made on site from purchased glucose syrup, 20 mg protein per g cellulose, 0.24 kg of enzyme per kg of glucose, bioreactors at 28 C, 2418 kg/h of glucose, 5340 kW; Section 3.5.2: beer column with solids-tolerant trays (32 trays, 48 % efficiency, 2 atm overhead) and a 40 wt% ethanol vapour side draw, rectifier (45 trays, 76 % efficiency, molar reflux 3.5) to 92.5 wt% with an air-cooled condenser, vapour-phase molecular sieves removing 95 % of the water to at least 99.5 wt% with the regenerate back to the rectifier, vent scrubber recovering 99 % of the vented ethanol, pressure filters leaving a cake at 35 wt% moisture; Section 3.6.2: anaerobic digestion (91 % of the organic load destroyed, 86 % of it to biogas at about 51 mol% methane), aerobic digestion of 96 % of the rest, reverse osmosis and a brine concentrator to about 50 wt% solids, caustic for nitrogen removal; Section 3.8.2: grate combustor and boiler, 80 % boiler efficiency (feed heating value to steam heat), 234 784 kg/h of steam at 454 C and 900 psig, flue-gas desulfurisation with lime, baghouse, multistage turbine extracting 12 % at 175 psig (13 atm, 268 C) and 35 % at 125 psig (9.5 atm) with the rest condensed at 0.1 atm, generator efficiency 85 %; Section 3.9.2: cooling water supplied at 28 C with a 9 C rise, fresh water at 13 C; Table 34: 79.0 gal per dry US ton, 61.0 million gal/a, 8410 h/a; Table 38: the cooling duties by user; Appendix C: the power by area (A100 859, A200 5680, A300 2636, A400 5340, A500 2124, A600 7368, A700 11, A800 1368, A900 3141 kW), 41 324 kW generated, 28 527 kW used, 12 797 kW exported; Appendix E: the stream table (the streams named in process/flowsheet.yaml) and the heat streams QRD501 33.022, QRD502 5.654 and QH503 2.565 Gcal/h, QBOILER 144.629 Gcal/h | read (PDF text, appendices included); US government report, facts only, nothing copied | D-001 to D-015 |
| SRC-2 | processes/bioethanol-1, kraft-pulp-1, biogas-1, wwtp-adm1 (this library) | the corn dry-mill entry under the same registry slug, the lumped-biomass pattern, the digestion entries | library, internal | D-001, D-004, D-010, D-015 |
| SRC-3 | The `chemicals` 1.5.2 package (core's environment) | standard enthalpy of formation of methane (g) -74.534 kJ/mol by `ATCT_G` and of water (g) -241.822 and CO2 (g) -393.474 kJ/mol by `ATCT_G` (the Active Thermochemical Tables as packaged; not read here), giving the methane combustion enthalpy -802.584 kJ/mol used in process/reactions.yaml; the latent heat of water at 25 C, 2.442 MJ/kg; IAPWS-95 water properties (`chemicals.iapws`) for the steam of scripts/boiler_balance.py | open-source package queried 2026-12-24; single values, facts only, with their method; the underlying works not read here; not open data (library ADR 0037) | reactions, materials, D-012 |
| SRC-4 | IUPAC 2021 abridged standard atomic weights, as the library's chemicals/chemicals.yaml applies them | molar masses of the lumped formulas | public standard, facts only | materials |
| SRC-5 | Channiwala, S. A.; Parikh, P. P. (2002) A unified correlation for estimating HHV of solid, liquid and gaseous fuels. Fuel 81(8):1051-1063, doi:10.1016/S0016-2361(01)00131-4 | the correlation HHV/(MJ/kg) = 0.3491 C + 1.1783 H + 0.1005 S - 0.1034 O - 0.0151 N - 0.0211 A with the elements in mass % of the dry fuel, and its stated average absolute error of 1.45 % over 225 fuels | the equation and its error only, from the paper's abstract and its widely republished form; restated, not copied; the full text was not read in this work, so the use is ASSUMED to be within its stated range | D-012, scripts/boiler_balance.py |

| SRC-6 | OIML (1973) International Recommendation R 22, Alcoholometry, with the International Alcoholometric Tables (English translation, 1975), International Organisation of Legal Metrology, https://www.oiml.org/en/files/pdf_r/r022-e75.pdf | p. 5, last line, with the erratum on p. 1: density of pure ethanol at 20 C (68 F) 789.24 kg/m3. SRC-1 Section 2.3.3 uses the same property rounded, 0.789 kg/L | free download, read; one value, a fact restated, no table copied | D-016, process/design-basis.yaml, benchmarks/bioethanol.yaml |

Searched and not read in this work: the 2002 NREL design (NREL/TP-510-32438) that SRC-1
supersedes; Davis et al. (2013) NREL/TP-5100-60223 (the later dilute-acid design); any licensed
process database. No value of this entry comes from a source not in the register.

## D-001 Route and feedstock (2026-12-24)

Decision: fuel ethanol from **corn stover by dilute-acid pretreatment, enzymatic hydrolysis and
C5/C6 co-fermentation**, with the lignin residue and the digester biogas burnt for the plant's
steam and power, exactly the route SRC-1 designs. One route only; no alternative pretreatment is
modelled.

Reason: it is the `lignocellulosic` variant the coverage item leaves open, and SRC-1 is an open
US government report that states the whole flowsheet on one basis - feed composition,
conversions per reaction, temperatures, residence times, separator performance, utility
consumption per area and a complete stream table. That is enough for a balanced Tier 2
flowsheet without inventing a process. It is also the design that most published cellulosic
ethanol work refers to, so the entry is comparable with the literature.

Rejected:
- **Steam explosion / autohydrolysis, AFEX, ionic-liquid or alkaline pretreatment**: no single
  open source read here states a whole plant on one basis for them. Candidates for later
  entries; the flowsheet's Area 200 is the only part that would change.
- **Simultaneous saccharification and co-fermentation (SSCF) in one vessel**: SRC-1 separates
  the 3.5-day hydrolysis at 48 C from the 36-hour fermentation at 32 C, because the enzyme and
  the organism have different optimal temperatures; this entry follows that separation. The
  enzyme choice itself is D-008.
- **Gasification and catalytic synthesis of ethanol**: a thermochemical route, not the
  biochemical one the issue asks for.

Assumes: SRC-1's design-case conversions are achievable; they are its research targets for 2012,
not plant data, so every yield in this entry is a design figure, not a measurement (L-8).

## D-002 Capacity, feedstock composition and operating time (2026-12-24)

Decision: the plant is SRC-1's, at 1:1 scale: **104 167 kg/h of stover as received** (2205 dry
US ton/day at 20 wt% moisture) over **8410 h/a**, with the dry composition of SRC-1 Table 4.
Every flow in process/flowsheet.yaml is a year average on that basis.

Reason: scaling SRC-1 would make its stated stream values, utilities and area powers unusable as
a check. Taking its basis unchanged lets every model result be compared with the figure SRC-1
states for the same stream.

Assumes: ambient 25 C and 101.325 kPa for the solid and air feeds (ASSUMED; SRC-1 states no
ambient design condition).

## D-003 Product and battery limits (2026-12-24)

Decision: the product is **anhydrous ethanol of at least 99.5 wt%, undenatured**, to atmospheric
storage at 38 C. Denaturing, storage beyond the tank and the gasoline blending are outside the
boundary. The other outlets are the scrubbed fermentation CO2, the cellulase and lagoon vents,
the flue gas, the boiler ash, the concentrated brine and the surplus electricity.

Reason: the library's `ethanol` registry slug is anhydrous ethanol; `bioethanol-1` delivers the
same product, so the two entries are comparable and a consumer (for example `bio-ethylene-1`)
can link to either.

Model result: 21 999 kg/h at 99.52 wt% ethanol (stream S28), 185 kt/a of product, 184 kt/a of
pure ethanol.

## D-004 Lumped components (2026-12-24)

Decision: corn stover is a **nonconventional solid**, represented by 24 lumped model components
with nominal formulas so that the elements balance (process/materials.yaml): glucan as the
anhydroglucose unit C6H10O5, xylan **with arabinan** as C5H8O4, lignin as a nominal C8H8O3 unit,
protein as C7H11N2O2, cell mass as C10H18O5N2, ash as a nominal CaO, extractives **with the
galactan, mannan and sucrose** as CH2O, furfural and HMF together as furfural, and the
fermentation by-products (glycerol, xylitol, succinic and lactic acid) together as lactic acid.

Reason: the library has no property package for biomass solids (L-1), and a lumped set with
whole-number formulas is what makes an element balance possible at all. Arabinan behaves like
xylan in SRC-1 (hydrolysed and fermented with the same conversions), and galactan, mannan and
sucrose together are 2.8 wt% of the dry feed and are not fermented by the organism, so lumping
them with the extractives changes no ethanol yield.

Assumes: the nominal lignin and protein formulas (SRC-1's model uses a C8H8O3-type lignin
compound and reports protein as CH1.57O0.31N0.29; the whole-number form here is ASSUMED, sulfur
left out), and ash as CaO (inert everywhere here).

## D-005 Reaction model and conversions (2026-12-24)

Decision: every reaction of process/reactions.yaml is written **element-balanced** with the
conversion SRC-1 states for it (Tables 6, 9, 12 and 14 and Appendix C), except where the lumping
of D-004 merges several of SRC-1's reactions into one:

- pretreatment: PT-GLC 0.099, PT-XYL 0.90, PT-FURF 0.05, PT-ACET 1.0, PT-LIGS 0.05;
- enzymatic hydrolysis: EH-GLC 0.912 (SRC-1's 90 % to glucose with the 1.2 % to cellobiose,
  which this model does not carry as its own component, hydrolysed with it);
- co-fermentation: the ethanol conversions are SRC-1's less the 3 % contamination loss it
  applies separately (glucose 0.9215, xylose 0.8245), the by-product conversions are its
  glycerol, xylitol, succinic and lactic acid together (glucose 0.0397, xylose 0.0863), the
  cell-mass conversions are its 2.0 % and 1.9 %;
- cellulase production: EZ-PROT, one growth reaction fitted to SRC-1's selectivity (31.3 % of
  the glucose carbon to protein, 4.1 % to cell mass, the rest to CO2), giving 0.231 kg of
  protein per kg of glucose against SRC-1's 0.24;
- wastewater: Buswell-type digestion of every dissolved organic at 0.86 and aerobic oxidation of
  the remainder at 0.96 (D-010);
- combustion: complete, conversion 1.0.

One departure deserves its name. Z. mobilis cell mass (CH1.8O0.5N0.2) is **more reduced than
glucose**, so a reaction making cell mass from sugar and ammonia alone cannot balance the
elements without oxygen, which an anaerobic fermentor does not have. The cell-mass reactions
here therefore co-produce ethanol and CO2 (`6 GLC + 4 NH3 -> 2 ZYMO + 5 ETOH + 6 CO2 + 9 H2O`
and the xylose equivalent), which is what actually happens in the vessel. The consequence is
about 1 % more ethanol than SRC-1 reports, and it is the main reason the model's yield is above
SRC-1's (D-016).

Assumes: the nitrogen the growth reactions take comes from the conditioning ammonia; SRC-1 feeds
it as corn steep liquor and diammonium phosphate, which are not components here (L-3).

## D-006 Pretreatment, flash and conditioning (2026-12-24)

Decision: pretreatment at **158 C and 5.5 atm** with 1981 kg/h of 93 wt% sulfuric acid
(22.1 mg per g of dry biomass), the slurry flashed to atmospheric pressure with the vapour
condensed to wastewater, then **whole-slurry ammonia conditioning to pH 5** at 75 C, the acid
neutralised to ammonium sulfate and the acetic acid to ammonium acetate.

Reason: SRC-1 Section 3.2.2; whole-slurry conditioning is what distinguishes this design from
the 2002 one it supersedes, and it needs no solid-liquid separation before hydrolysis.

The ammonia is **1120 kg/h, ASSUMED**: the stoichiometric need of the two neutralisations is
about 1040 kg/h and the growth reactions take the rest as free nitrogen (D-005). SRC-1 states
1051 kg/h for conditioning and feeds the nutrient nitrogen separately.

No pH calculation is made: the pH 5 is SRC-1's specification, and the model only carries the
salts it implies. The `aqueous-speciation` skill would need pK data for a slurry of this
composition that no source read here provides (L-1).

## D-007 Separators as component recoveries (2026-12-24)

Decision: every separator (the two flashes, the degasser, the vent scrubber, the two columns,
the molecular sieve, the pressure filter, the biogas take-off, the lagoon off-gas, the reverse
osmosis and the baghouse) is a **component separator with ASSUMED recoveries, chosen so that the
model reproduces the stream SRC-1 states at that point**. Each recovery carries its reason in
process/flowsheet.yaml.

Reason: core has no property package that covers an ethanol-water-solids slurry (L-1), so no
column, adsorber or filter here is a rigorous calculation. Fitting the recovery to the source's
own stream makes the balance reproduce the design it claims to follow, and says so.

Consequence: **the 99.52 wt% product purity is a specified split, not a calculated purity**
(D-013), and no separator of this entry may be read as a sizing basis.

## D-008 The enzyme is made on site (2026-12-24)

Decision: the cellulase is **produced on site** in the plant's own aerated bioreactors from
purchased glucose syrup (Area 400), as a block with one lumped growth reaction; it is not bought
as a formulated enzyme.

Reason, and what was rejected. Buying the enzyme would be simpler to model - one feed stream of
"cellulase" - but it has two problems this entry cannot solve. First, there is no sound LCI
background for a formulated cellulase product: the library's registry has no enzyme flow and the
openly available enzyme datasets are not usable under this library's licences, so a purchased
enzyme would be a pure gap carrying a quarter of the plant's hydrolysis performance. Second,
SRC-1's own design makes it on site and states the inputs completely (glucose, ammonia, air,
power, cooling), so making it on site **converts that gap into modelled, element-balanced
process steps** whose only outside input is glucose syrup - a feed the registry does know. The
on-site route also costs the plant 5340 kW (a fifth of its power) and 2418 kg/h of glucose,
which would otherwise be invisible in the inventory; hiding them behind a purchased-enzyme gap
would understate the process.

Assumes: SRC-1's glucose syrup is bought, not taken from the plant's own hydrolysate (SRC-1 says
so, and this model keeps it a separate feed). The enzyme is treated as protein only: no
formulation, preservatives or stabilisers (L-3).

## D-009 Cellulase production model (2026-12-24)

Decision: one aerobic growth reaction, `GLC + 0.586 NH3 + 3.7945 O2 -> 0.268 PROT + 0.025 ZYMO +
3.874 CO2 + 5.18 H2O`, conversion 1.0, fitted to the carbon selectivity SRC-1's Appendix C
states (31.3 % of the glucose carbon to protein, 4.1 % to cell mass, 67.6 % to CO2). Air
32 583 kg/h and glucose syrup 2845 kg/h at 85 wt% are SRC-1's stream values; the ammonia,
134 kg/h, is the stoichiometric nitrogen (ASSUMED; SRC-1 states 109 kg/h and feeds nitrogen in
other nutrients as well).

Check: the fitted reaction gives 0.231 kg of protein per kg of glucose against SRC-1's stated
0.24 kg/kg, a 4 % difference that follows from the whole-number protein formula of D-004.

## D-010 Wastewater treatment (2026-12-24)

Decision: a **two-step block model**: anaerobic digestion converting 86 % of every dissolved
organic to methane and CO2 by its Buswell stoichiometry, then aerobic oxidation of 96 % of what
is left, then reverse osmosis with a brine concentrator that rejects every salt, every remaining
organic and the suspended solids to a brine of about 50 wt% solids and returns the water to the
process.

Reason: SRC-1 Section 3.6.2 states exactly these three steps with those percentages. A
mechanistic digestion model (as `wwtp-adm1` has) would add nothing at this stage and would need
data this entry has no source for.

Simplifications, each a limitation below: no cell mass or sludge is produced (SRC-1's digesters
make some, and burn it), no nitrification and no caustic, so the ammonium and sulfate leave with
the brine rather than as sodium nitrate, and the water the lagoons evaporate is not modelled.

## D-011 Distillation and dehydration duties (2026-12-24)

Decision: the three steam duties are **SRC-1's stated heat streams**: beer column reboiler
38 398 kW, rectifier reboiler 6575 kW, molecular-sieve superheater 2983 kW (33.022, 5.654 and
2.565 Gcal/h). They are given values on the energy streams, not calculated here.

Reason: without a property package for the ethanol-water-solids system (L-1) an enthalpy balance
of these columns would rest on more assumptions than the source's own figures. The duties are
cited, and the boiler check (D-012) tests whether the plant's fuel can supply them.

## D-012 Combustor, boiler and power: the steam cycle is solved on the modelled fuel (2026-12-24)

Decision: the combustor burns the filter cake and the digester biogas with about 20 % excess air
(300 000 kg/h, ASSUMED; SRC-1 feeds 318 399 kg/h to a fuel that also carries its wastewater
sludge and sulfur). The power each area takes is SRC-1's stated figure (28 527 kW in all, with
its area shares), and so are the cooling duties per user of SRC-1 Table 38 except the condensing
turbine's. **Everything the boiler and the turbine deliver is calculated here, not restated**:
`scripts/boiler_balance.py` is a balance script under the library's ADR 0027 contract and gives
the flowsheet three duties - Q21 the heat into the steam, Q20 the condenser's cooling duty and
Q9 the net electricity.

How it closes (every assumption is marked in the script's docstring):

1. the fuel S49 of the flowsheet, 56 092 kg/h with 23.5 wt% moisture, gives 26.11 MJ/kg of dry
   fuel by the Channiwala-Parikh correlation (SRC-5), 206.5 MW as higher and 182.6 MW as lower
   heating value;
2. a flue-gas balance over combustor and boiler takes off the latent heat of the water that
   leaves as vapour (23.8 MW), the sensible heat of the flue gas S52 to an ASSUMED 180 C stack
   (16.6 MW, ideal-gas heat capacities of the TRC data in `chemicals`) and ASSUMED 2 % of the
   higher heating value for radiation, unburnt carbon and blowdown (4.1 MW): **161.9 MW into the
   steam**, which is 78.4 % of the higher and 88.6 % of the lower heating value. SRC-1 states
   80 % without saying which basis, and its own QBOILER is 168.2 MW, 3.8 % above this;
3. feed water is saturated liquid at the 9.5 atm header, the deaerator at SRC-1's low-pressure
   level. This is not a free choice: SRC-1's own pair of figures (234 784 kg/h of steam for
   144.629 Gcal/h) implies 2.579 MJ/kg and so feed water near 172 C, which is that deaerator.
   The boiler therefore raises **228 252 kg/h** at 454 C and 900 psig, 2.8 % under SRC-1's;
4. the two extractions are sized by what the plant actually takes, not by SRC-1's design
   fractions: 28 022 kg/h at 13 atm for the pretreatment injection S5 (**12.3 %** of the steam,
   where SRC-1 designs for 12 %) and at 9.5 atm 79 826 kg/h for the three reboilers Q10 to Q12
   plus 31 525 kg/h for the deaerator (**48.8 %**, where SRC-1 designs for 35 %; its 35 % may
   not include the deaerator, which the report does not break out);
5. the remaining 88 879 kg/h expand to an ASSUMED 0.1 atm condenser. At an ASSUMED isentropic
   efficiency of 0.80 per stage and SRC-1's 85 % generator the turbogenerator makes
   **32 950 kW**; the areas take 28 527 kW, so **4423 kW are exported** and the condenser
   rejects 52 812 kW to cooling water.

The script fails (exit 1, and the library's balance-script job with it) if the steam ever stops
covering the extractions, if the generation ever falls below the plant's own demand, or if the
flowsheet's Q9, Q20 or Q21 drift from it. The plant is therefore self-sufficient in steam and
power **by construction**, and the surplus is a result, not a claim.

Difference from SRC-1 (L-7, I-1): the export is about a third of SRC-1's 12 797 kW and the
generation 20 % under its 41 324 kW. Two causes are known and one is open. SRC-1 burns the
sludge its wastewater plant makes (9758 kg/h), which this model does not produce because every
digested organic is oxidised (D-010), and its brine solids leave here unburnt; and the heating
value is a correlation over lumped pseudo-components, not SRC-1's component heats of combustion.
The open one is the turbine: SRC-1 states no isentropic efficiency, and the 0.80 per stage
assumed here is the largest lever on the surplus - at 0.85 the generation would be about 2 MW
higher. The LCA allocates on the 4423 kW (lca/README.md), so the co-product's share follows the
model and not the source.

## D-013 Distillation train and the product purity (2026-12-24)

Decision: the beer column takes the ethanol out as a 40 wt% vapour side draw, the rectifier
raises it to 92.5 wt% and vapour-phase molecular sieves to 99.5 wt%, with the regenerate
(about 70 wt% ethanol) returned to the rectifier and the rectifier bottoms (0.05 wt% ethanol)
returned to pretreatment as dilution water. The recoveries that produce these numbers are
ASSUMED (D-007).

Not checked: no VLE calculation stands behind the 92.5 wt% or the azeotrope it approaches, and
no adsorption model behind the sieve. The purity is a specified split (L-1).

## D-014 Water balance and the cooling tower (2026-12-24)

Decision: the process water (357 439 kg/h - the sum of the five users SRC-1 states) is
distributed by the process-water tank; one design specification sets the share of the treated
water that leaves to the cooling tower so that the users get exactly that flow, and the three
recycles (rectifier bottoms, sieve regenerate, treated water) are converged at tears.

Consequence worth stating plainly: **in this model the wastewater plant returns more water than
the process needs** (stream S45, 358 733 kg/h, against S47, 357 439), so no fresh water enters
the battery limit and the surplus of 1294 kg/h (S46) leaves to the cooling tower. That is not a claim that the plant consumes no water:
the cooling tower is a utility outside the material balance (D-015), and SRC-1's consumptive
water, 5.4 gal per gal of ethanol with about 90 % of it cooling-tower evaporation, is **not**
reproduced here (L-6). The water inventory of the LCA is a gap, and says so.

## D-015 LCA scope, allocation and the electricity co-product (2026-12-24)

Decision: a gate-to-gate LCI per kg of anhydrous ethanol, with the stover, the sulfuric acid,
the ammonia and the glucose syrup as inputs, the exported electricity as a **co-product
allocated by energy** (docs/system-model.md), and the biogenic and fossil carbon dioxide kept
apart - all the carbon dioxide this plant emits is biogenic, since it burns no fossil fuel.

Reason: the library's system model puts exported electricity under physical (energy) allocation
unless the price ratio forces otherwise, and an avoided-burden credit only in the substitution
variant. The stover has no sound background in the registry, so it stays a recorded gap rather
than a doubtful link (ADR 0026).

The fermentation nutrients the flowsheet omits, corn steep liquor and diammonium phosphate, are
recorded as gaps too, as consumables with SRC-1's amounts (L-3), so the inventory shows them
instead of leaving them out silently. They stay unlinked although the library has shared
background entries for both: the model already takes the growth nitrogen as extra ammonia
(D-005, D-006), and a link beside it would count part of that nitrogen twice. The plant is
SRC-1's at 1:1 scale (D-002), so its hourly rates apply unchanged.

## D-016 Ethanol yield against the source (2026-12-24)

Decision: the entry's yield is **calculated from the flowsheet**, not taken from SRC-1, and
compared with it.

The model makes 21 893 kg/h of pure ethanol from 83 333 kg/h of dry stover: **262.7 kg per dry
tonne**, or **79.8 gal per dry US ton** at 68 F (pure ethanol 0.78924 kg/L at 20 C, SRC-6), 61.6 million gal/a over
8410 h. SRC-1 Table 34 states **79.0 gal per dry US ton** and 61.0 million gal/a. The model is
**1.0 % above the source**, far inside the 10 % the issue allows without explanation, and the
difference is accounted for: the cell-mass reactions of D-005 must co-produce ethanol to balance
the elements, which adds about 1 % to the ethanol, while the sugar oligomers that D-004 does not
carry would have taken a little away.

## Limitations

- **L-1 No property package.** No phase equilibrium, enthalpy or density is calculated anywhere
  in this entry: the columns, the sieve, the filter and the flashes are specified recoveries
  (D-007), the duties are the source's (D-011). `cheme process props` and `cheme process
  simulate` are not run; process/materials.yaml records the property method as a placeholder.
- **L-2 Lumped chemistry.** No soluble sugar oligomers (SRC-1 makes 4 % of the glucan into them;
  here the unconverted glucan and xylan stay solid and are burnt), no HMF from glucan, no sucrose
  reaction, and galactan, mannan and sucrose lumped with the extractives (D-004).
- **L-3 Nutrients and formulation.** Corn steep liquor, diammonium phosphate and the enzyme
  formulation are not in the flowsheet; the nitrogen the organisms take comes from the
  conditioning ammonia (D-005, D-008). The LCI records the two nutrients as **gaps with the
  amounts SRC-1 Table 30 states** (`consumables:` in lca/lca.yaml, D-015): 1322 kg/h of corn steep
  liquor (1158 to the fermentation, 164 to the cellulase production) and 142 kg/h of diammonium
  phosphate. SRC-1's sorbitol (44 kg/h), host nutrients (67 kg/h) and sulfur dioxide (16 kg/h) are
  in neither the flowsheet nor the inventory.
- **L-4 Wastewater.** No digester cell mass or sludge, no nitrification and no caustic, no
  lagoon evaporation, no hydrogen sulfide in the biogas (D-010).
- **L-5 Flue gas.** No flue-gas desulfurisation, no lime, no gypsum, and no SO2, NOx, CO or
  particulate emissions; SRC-1 states that its ammonia conditioning makes the combustor feed
  sulfur-rich enough to need FGD, so this model understates the plant's air emissions and its
  lime consumption.
- **L-6 Water.** The cooling tower, its evaporation and its make-up are outside the material
  balance, so the entry shows no fresh-water intake and does not reproduce SRC-1's consumptive
  water (D-014).
- **L-7 Less power than the source.** The entry's own steam cycle generates 32 950 kW and
  exports 4423 kW, against SRC-1's 41 324 and 12 797 kW: this model's fuel is smaller (no
  wastewater sludge, D-010) and its turbine efficiency is ASSUMED. The plant's own demand and
  its process steam are covered, and the balance script fails if they ever stop being
  (D-012, I-1).
- **L-8 Design, not plant data.** SRC-1's conversions are its 2012 research targets. Nothing in
  this entry is a measurement, and no part of it has been reviewed.
- **L-9 Two steps exchange no utility heat.** The conditioning tank T-203 and the digesters
  R-601 carry reactions but no energy stream: in this model the dilution water cools the
  conditioned slurry and the lagoons dissipate the digesters' heat. `cheme assess lca` reports
  both as `boundary-utility-unassigned` warnings; their heat is in no inventory, which is a
  (small) hole in the utility accounting.

## Open items

- **I-1 (medium) How large the exported surplus really is.** The flowsheet now declares what the
  modelled fuel supports, 4423 kW, so nothing in the entry is unsupported; but the number rests
  on three assumptions the source does not give: the turbine's isentropic efficiency (0.80 per
  stage; 0.85 would add about 2 MW), the 180 C stack temperature (30 K less adds about 0.6 MW)
  and the 2 % boiler losses. To close it: a turbine efficiency and a stack temperature with a
  source, component heats of combustion instead of the heating-value correlation, and a decision
  on the fuel this model does not burn (the wastewater brine solids, and the sludge SRC-1 makes
  but this model does not, D-010). The LCA's allocation between the ethanol and the electricity
  moves with it.
- **I-2 (medium) No air emissions from the combustor.** L-5: the entry should carry at least the
  SO2 that SRC-1's conditioning route makes unavoidable, and the lime of the FGD, before the LCI
  is used for anything but ethanol carbon.
